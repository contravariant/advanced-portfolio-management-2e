#!/usr/bin/env python3
"""turns.py - run a book chapter through n turns of writer and critic agents,
with git (and GitHub) as the record of every turn.

    python3 turns.py doctor                 check git, GitHub, agents, config
    python3 turns.py new ch06 [--plan NAME] scaffold a chapter folder
    python3 turns.py status ch06            where the chapter stands
    python3 turns.py next ch06              run the next turn, or open your gate
    python3 turns.py run ch06               run turns until your gate or a problem
    python3 turns.py done ch06 [-m NOTE]    close your own gate (decide / read)
    python3 turns.py task ch06 [N]          print the task turn N would receive
    python3 turns.py undo ch06              revert the last turn (history kept)

One turn = one agent, one role, one commit. The script writes the task to a file,
sends the agent a one-line prompt pointing at it, waits for the agent's
done-file, checks with git that only the files that role may write were
touched, then commits, tags and pushes. Agents never run git themselves.

Standard library only. Python 3.8 or later.
"""
import argparse
import configparser
import fnmatch
import hashlib
import os
import re
import shlex
import shutil
import subprocess
import sys
import time
from pathlib import Path

SEVERITIES = ("error", "gap", "clarity", "idea")
# critic roles whose job is to read the record; --blind is ignored for them
RECORD_ROLES = ("digest", "verify", "adjudicate")
ITEM_RE = re.compile(
    r"^#{2,4}\s*(\d+\.\d+)\s*[·|:—–-]+\s*(error|gap|clarity|idea)\b"
    r"\s*[·|:—–-]*\s*(.*)$", re.I | re.M)
KEEP_RE = re.compile(r"%\s*keep\s*$", re.I)
DECISION_RE = re.compile(r"^- (\d+\.\d+) .*?=>[ \t]*(.*)$", re.M)
# A ruling made by the deputy in the author's place:  => [grok] accept? - the reason
BY_RE = re.compile(r"^\[([A-Za-z0-9_-]+)\]\s*(accept|reject|modify)\b\s*(\??)\s*(.*)$", re.I)
STANDING = "### Decided in your place"
# LaTeX prints no footnote in these, so a \deputy footnote there would not be seen
NO_FOOTNOTE = ("table", "table*", "figure", "figure*", "tabular", "tabular*", "tabularx", "longtable",
               "equation", "equation*", "align", "align*", "gather", "gather*", "multline", "multline*",
               "tikzpicture", "verbatim", "comment")

DEFAULTS = {
    "remote": "origin",
    "branch": "turns/{chapter}",
    "push": "yes",
    "pull_request": "yes",
    "timeout_min": "45",
    "chapters_dir": "chapters",
    "draft": "{dir}/draft.tex",
    "writer_files": "{dir}/draft.tex, {dir}/changelog.md, {dir}/figures/*",
    "agent_email": "{agent}@agents.local",
    "book": "",            # root .tex of an existing book; tasks then list its files to read
    "shared_files": "",    # files outside the repository that no agent may change
    "default_plan": "standard",
}
INC_RE = re.compile(r"\\(?:include|input)\s*\{([^}]+)\}")
BIB_RE = re.compile(r"\\(?:bibliography|addbibresource)\s*\{([^}]+)\}")
DIRECTIVE_RE = re.compile(r"^(edit|read)\s*:\s*(.*)$", re.I)


# --------------------------------------------------------------------------
# small helpers
# --------------------------------------------------------------------------
def _c(msg):
    """Show the command as it must be typed from the repository root."""
    return msg.replace("python3 turns.py", CMD)


def say(msg=""):
    print(_c(msg), flush=True)


def die(msg, code=1):
    print("\n" + _c(msg).rstrip() + "\n", file=sys.stderr, flush=True)
    sys.exit(code)


def sh(args, check=True, capture=True, stdin=None, cwd=None):
    r = subprocess.run(
        args, cwd=str(cwd or ROOT), text=True, input=stdin,
        stdout=subprocess.PIPE if capture else None,
        stderr=subprocess.PIPE if capture else None)
    if check and r.returncode != 0:
        die("command failed: %s\n%s" % (" ".join(args), (r.stderr or r.stdout or "").strip()))
    return r


def git(*args, **kw):
    return sh(["git"] + list(args), **kw)


def find_root():
    """The repository that holds this script. The kit (turns.ini, roles/, plans/,
    templates/) sits next to the script: at the repo root, or in a subfolder."""
    r = subprocess.run(["git", "-C", str(KIT), "rev-parse", "--show-toplevel"], text=True,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if r.returncode != 0:
        die("%s is not inside a git repository. Put the kit in your book repo (git init first)." % KIT)
    root = Path(r.stdout.strip()).resolve()
    if not (KIT / "turns.ini").exists():
        die("No turns.ini next to %s.\nCopy the whole kit, not only the script." % Path(__file__).name)
    return root


KIT = Path(__file__).resolve().parent
ROOT = Path(".")
CMD = "python3 turns.py"


def sha1_of(path):
    try:
        return hashlib.sha1(Path(path).read_bytes()).hexdigest()
    except OSError:
        return "missing"


def strip_tex_comment(line):
    out, i = [], 0
    while i < len(line):
        ch = line[i]
        if ch == "\\" and i + 1 < len(line):
            out.append(line[i:i + 2]); i += 2; continue
        if ch == "%":
            break
        out.append(ch); i += 1
    return "".join(out)


def book_files(root_rel):
    """Follow \\include and \\input from the book's root file.
    Returns (files inside the repo in reading order, files outside it, missing files)."""
    base = os.path.dirname(root_rel)
    order, outside, missing, seen = [], [], [], set()

    def add_outside(rel):
        if rel not in outside:
            outside.append(rel)

    def visit(rel):
        if rel in seen:
            return
        seen.add(rel)
        path = ROOT / rel
        if not path.is_file():
            missing.append(rel)
            return
        order.append(rel)
        if not rel.endswith(".tex"):
            return
        for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
            line = strip_tex_comment(raw)
            for m in BIB_RE.finditer(line):
                for name in m.group(1).split(","):
                    name = name.strip()
                    if name and not os.path.splitext(name)[1]:
                        name += ".bib"
                    child = os.path.normpath(os.path.join(base, name)).replace(os.sep, "/")
                    if child.startswith(".."):
                        add_outside(child)
                    elif (ROOT / child).is_file() and child not in order:
                        order.append(child); seen.add(child)
            for m in INC_RE.finditer(line):
                name = m.group(1).strip()
                if not os.path.splitext(name)[1]:
                    name += ".tex"
                child = os.path.normpath(os.path.join(base, name)).replace(os.sep, "/")
                if child.startswith(".."):
                    add_outside(child)
                else:
                    visit(child)
            if "\\end{document}" in line:
                break

    visit(root_rel)
    return order, outside, missing


# --------------------------------------------------------------------------
# configuration: turns.ini, plan.txt, roles/*.md
# --------------------------------------------------------------------------
class Cfg:
    def __init__(self):
        cp = configparser.ConfigParser(interpolation=None)
        cp.read(KIT / "turns.ini", encoding="utf-8")
        self.r = dict(DEFAULTS)
        if cp.has_section("turns"):
            self.r.update({k: v.strip() for k, v in cp.items("turns")})
        self.agents = {}
        for sec in cp.sections():
            if sec.startswith("agent:"):
                name = sec.split(":", 1)[1].strip()
                d = {k: v.strip() for k, v in cp.items(sec)}
                d.setdefault("label", name)
                d.setdefault("send", "auto")
                d.setdefault("wait", "file")
                self.agents[name] = d
        self.agents["you"] = {"label": "you", "send": "", "wait": "gate"}

    def flag(self, key):
        return self.r.get(key, "").lower() in ("1", "yes", "true", "on")

    def timeout_s(self):
        return int(float(self.r["timeout_min"]) * 60)


class Paths:
    def __init__(self, cfg, ch):
        self.ch = ch
        self.dir = "%s/%s" % (cfg.r["chapters_dir"].strip("/"), ch)
        fmt = lambda s: s.replace("{dir}", self.dir).replace("{chapter}", ch)
        self.brief = self.dir + "/brief.md"
        self.plan = self.dir + "/plan.txt"
        self.decisions = self.dir + "/decisions.md"
        self.changelog = self.dir + "/changelog.md"
        self.notes = self.dir + "/notes"
        self.turns = self.dir + "/turns"
        self.book = cfg.r["book"].strip()
        self.shared = [x.strip() for x in cfg.r["shared_files"].split(",") if x.strip()]
        self.extra_writer = [fmt(x.strip()) for x in cfg.r["writer_files"].split(",") if x.strip()]
        # What writers may modify. A plan line "edit: a.tex, b.tex" replaces the default.
        self.targets = [fmt(cfg.r["draft"])]
        self.has_edit = False
        self.read_spec = []
        self.branch = fmt(cfg.r["branch"]) if cfg.r["branch"] else ""

    def apply(self, directives):
        if directives.get("edit"):
            self.targets, self.has_edit = directives["edit"], True
        self.read_spec = directives.get("read", [])

    @property
    def draft(self):
        return self.targets[0]

    @property
    def writer_files(self):
        out = []
        for x in self.targets + [self.changelog] + self.extra_writer:
            if x not in out:
                out.append(x)
        if self.has_edit:   # the default draft.tex is not a lane once the plan names the files
            out = [x for x in out if x != self.dir + "/draft.tex" or x in self.targets]
        return out

    def is_target(self, path):
        return any(fnmatch.fnmatchcase(path, pat) for pat in self.targets)

    def target_files(self):
        """Target files that exist now, wildcards expanded."""
        out = []
        for pat in self.targets:
            hits = sorted(str(x.relative_to(ROOT)).replace(os.sep, "/") for x in ROOT.glob(pat) if x.is_file()) \
                if any(c in pat for c in "*?[") else ([pat] if (ROOT / pat).is_file() else [])
            out += [h for h in hits if h not in out]
        return out

    def targets_text(self):
        return "`, `".join(self.targets)

    def reading(self):
        """(files of the book to read, files outside the repo, missing, whole_book?) or None."""
        if not self.book and not self.read_spec:
            return None
        bk, outside, missing = book_files(self.book) if self.book else ([], [], [])
        spec = self.read_spec or ["book"]
        files = []
        for item in spec:
            if item.lower() == "book":
                files += [f for f in bk if f not in files]
            elif item.startswith("!"):
                files = [f for f in files if not fnmatch.fnmatchcase(f, item[1:])]
            else:
                hits = sorted(str(x.relative_to(ROOT)).replace(os.sep, "/") for x in ROOT.glob(item) if x.is_file()) \
                    if any(c in item for c in "*?[") else [item]
                files += [h for h in hits if h not in files]
        whole = [x.lower() for x in spec] == ["book"]
        for x in self.shared:
            if x not in outside:
                outside.append(x)
        return files, outside, missing, whole

    def guarded(self):
        """Files outside the repository that git cannot see: shared macros, bibliography."""
        r = self.reading()
        out = list(r[1]) if r else []
        for x in self.shared:
            if x not in out:
                out.append(x)
        return out

    def stem(self, t):
        return "t%02d-%s-%s" % (t.n, t.role, t.agent)

    def task(self, t):
        return "%s/%s.task.md" % (self.turns, self.stem(t))

    def done(self, t):
        return "%s/%s.done.md" % (self.turns, self.stem(t))

    def note(self, t):
        return "%s/%s.md" % (self.notes, self.stem(t))


class Turn:
    def __init__(self, n, agent, role, focus="", blind=False):
        self.n, self.agent, self.role, self.focus, self.blind = n, agent, role, focus, blind


class Role:
    def __init__(self, name):
        path = KIT / "roles" / (name + ".md")
        if not path.exists():
            die("Unknown role '%s': no file roles/%s.md" % (name, name))
        text = path.read_text(encoding="utf-8")
        self.name, self.kind, self.summary, self.body = name, "", "", text
        m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", text, re.S)
        if m:
            for line in m.group(1).splitlines():
                k, _, v = line.partition(":")
                if k.strip() == "kind":
                    self.kind = v.strip().lower()
                elif k.strip() == "summary":
                    self.summary = v.strip()
            self.body = m.group(2).strip()
        if self.kind not in ("writer", "critic", "author", "deputy"):
            die("roles/%s.md needs front matter 'kind: writer | critic | author | deputy'." % name)


_roles = {}


def role_of(name):
    if name not in _roles:
        _roles[name] = Role(name)
    return _roles[name]


def load_plan(p):
    path = ROOT / p.plan
    if not path.exists():
        cur = git("rev-parse", "--abbrev-ref", "HEAD", check=False).stdout.strip()
        if p.branch and cur != p.branch and git(
                "show-ref", "--verify", "--quiet", "refs/heads/" + p.branch, check=False).returncode == 0:
            die("You are on '%s'; this chapter's turns live on '%s'.\nRun:  git switch %s" % (cur, p.branch, p.branch))
        die("No plan at %s. Create the chapter first:  python3 turns.py new %s" % (p.plan, p.ch))
    plan, directives = [], {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip() if raw.lstrip().startswith("#") else raw.strip()
        if not line:
            continue
        d = DIRECTIVE_RE.match(line)
        if d:
            vals = [x.strip() for x in d.group(2).split(",") if x.strip()]
            directives.setdefault(d.group(1).lower(), []).extend(vals)
            continue
        head, _, focus = line.partition("|")
        parts = head.split()
        blind = "--blind" in parts
        parts = [x for x in parts if x != "--blind"]
        if len(parts) != 2:
            die("%s: cannot read the line %r\nEach turn is:  agent  role  [--blind]  [| focus for this turn]\n"
                "Other lines:   edit: <files writers may modify>     read: book | <files> | !<files to skip>" % (p.plan, raw))
        plan.append(Turn(len(plan) + 1, parts[0], parts[1], focus.strip(), blind))
    if not plan:
        die("%s has no turns." % p.plan)
    p.apply(directives)
    return plan


def lint(cfg, p, plan):
    errs, warns = [], []
    for pat in p.targets:
        if os.path.isabs(pat) or pat.startswith("..") or "/../" in pat:
            errs.append("edit: %s is outside the repository - writers can only be given files inside it" % pat)
    if p.book and not p.has_edit:
        errs.append("%s has no 'edit:' line - name the .tex files this unit may modify, "
                    "e.g.  edit: chapter_x.tex, chapter_y.tex" % p.plan)
    if p.book and not (ROOT / p.book).is_file():
        errs.append("turns.ini says book = %s, but there is no such file" % p.book)
    elif p.book and p.has_edit and not errs:
        bk = book_files(p.book)[0]
        stray = [x for x in p.targets if x.endswith(".tex") and not any(fnmatch.fnmatchcase(b, x) for b in bk)]
        for x in stray:
            warns.append("%s is not included by %s - add its \\include there yourself, or the book will not show it" % (x, p.book))
    last_writer, critics_since, decided_since, writers = None, 0, False, 0
    deputies, carried_out = 0, True
    for t in plan:
        if t.agent not in cfg.agents:
            errs.append("turn %d: unknown agent '%s' (turns.ini knows: %s)" % (
                t.n, t.agent, ", ".join(sorted(cfg.agents))))
            continue
        if not (KIT / "roles" / (t.role + ".md")).exists():
            errs.append("turn %d: unknown role '%s' (no roles/%s.md)" % (t.n, t.role, t.role))
            continue
        k = role_of(t.role).kind
        if (k == "author") != (t.agent == "you"):
            errs.append("turn %d: '%s' is %s role, but the agent is '%s'" % (
                t.n, t.role, "an author-only" if k == "author" else "an agent", t.agent))
            continue
        if t.blind and (k != "critic" or t.role in RECORD_ROLES):
            warns.append("turn %d: --blind is ignored for %s - it applies to critics that review "
                         "the draft itself" % (t.n, t.role))
        if k == "writer":
            writers += 1
            if t.role not in ("draft", "tighten") and critics_since == 0 and last_writer is not None:
                warns.append("turn %d: %s follows a writer turn with no critic in between" % (t.n, t.role))
            if t.role == "revise" and critics_since and not decided_since:
                warns.append("turn %d: revise with no 'you decide' gate before it - "
                             "the writer will choose which critiques to take" % t.n)
            last_writer, critics_since, decided_since = t, 0, False
            carried_out = True
        elif k == "critic":
            critics_since += 1
            if last_writer is not None and t.agent == last_writer.agent and t.role != "digest":
                warns.append("turn %d: %s critiques text it wrote itself in turn %d - "
                             "use a different model family" % (t.n, t.agent, last_writer.n))
        elif k == "deputy":
            if critics_since == 0 and not decided_since:
                warns.append("turn %d: a deputy with no critic notes to rule on" % t.n)
            if last_writer is not None and t.agent == last_writer.agent:
                warns.append("turn %d: %s rules on criticism of its own text (turn %d) - "
                             "use a different agent as deputy" % (t.n, t.agent, last_writer.n))
            decided_since, carried_out, deputies = True, False, deputies + 1
        elif t.role == "decide":
            decided_since = True
            if critics_since == 0 and not deputies:
                warns.append("turn %d: decide gate with no critic notes to decide on" % t.n)
    if plan and role_of(plan[-1].role).kind != "author" and not errs:
        warns.append("the plan does not end with you ('you read') - the last word should be yours")
    if not carried_out:
        warns.append("no writer turn follows the last deputy turn, so its rulings are not carried out")
    if deputies and p.book and (ROOT / p.book).is_file() and \
            "\\deputy" not in (ROOT / p.book).read_text(encoding="utf-8", errors="replace"):
        errs.append("the plan has a deputy, but %s does not define its footnote. Add before \\begin{document}:\n"
                    "    \\newcommand{\\deputy}[3]{\\footnote{\\textcolor{red}{\\textbf{[#1: #2]} #3}}}" % p.book)
    if writers > 3:
        warns.append("%d writer turns: each rewrite costs voice; check 'status' for errors per round "
                     "and stop when critics stop finding any" % writers)
    first = plan[0]
    if not errs and first.role != "draft" and not p.target_files():
        warns.append("turn 1 is not 'draft' and %s does not exist yet" % ", ".join(p.targets))
    return errs, warns


# --------------------------------------------------------------------------
# git state: the commit history is the script's memory
# --------------------------------------------------------------------------
class Rec:
    def __init__(self, n, sha, role, agent):
        self.n, self.sha, self.role, self.agent = n, sha, role, agent


def history(ch):
    r = git("log", "--reverse", "--format=%H%x1f%B%x1e", check=False)
    recs = []
    if r.returncode != 0:
        return recs
    for chunk in r.stdout.split("\x1e"):
        sha, _, body = chunk.strip("\n").partition("\x1f")
        if not sha:
            continue
        tr = dict(re.findall(r"^Book-([A-Za-z]+): (.+)$", body, re.M))
        if tr.get("Chapter") != ch:
            continue
        if "Undo" in tr:
            recs = [x for x in recs if x.n < int(tr["Undo"])]
        elif "Turn" in tr:
            recs.append(Rec(int(tr["Turn"]), sha, tr.get("Role", ""), tr.get("Agent", "")))
    return recs


def changed_paths():
    out = git("status", "--porcelain=v1", "-z", "--untracked-files=all").stdout
    paths, toks, i = [], out.split("\0"), 0
    while i < len(toks):
        tok = toks[i]
        i += 1
        if len(tok) < 4:
            continue
        paths.append(tok[3:])
        if tok[0] in "RC" or tok[1] in "RC":
            if i < len(toks):
                paths.append(toks[i])
            i += 1
    return sorted(set(paths))


def head():
    r = git("rev-parse", "HEAD", check=False)
    return r.stdout.strip() if r.returncode == 0 else ""


def version_tags(ch):
    out = git("tag", "--list", ch + "-v*").stdout.split()
    nums = sorted(int(m.group(1)) for m in (re.match(re.escape(ch) + r"-v(\d+)$", t) for t in out) if m)
    return nums


def tag_version(ch, why):
    nums = version_tags(ch)
    n = (nums[-1] + 1) if nums else 1
    name = "%s-v%d" % (ch, n)
    git("tag", "-a", name, "-m", "%s draft v%d - %s" % (ch, n, why))
    return name


def review_hint(p):
    """[(label, command)] showing the author what the writer turns changed."""
    nums = version_tags(p.ch)
    if len(nums) < 2:
        return []
    files = " ".join(shlex.quote(x) for x in (p.target_files() or p.targets))
    tag = lambda n: "%s-v%d" % (p.ch, n)
    out = [("Every change since %s (%s)" % (tag(nums[0]), "your text" if nums[0] == 0 else "the first draft"),
            "git diff --word-diff %s -- %s" % (tag(nums[0]), files))]
    if len(nums) > 2:
        out.append(("The last writer turn alone",
                    "git diff --word-diff %s %s -- %s" % (tag(nums[-2]), tag(nums[-1]), files)))
    out.append(("Take changes back one at a time (y takes that one back)",
                "git restore -p --source=%s -- %s" % (tag(nums[0]), files)))
    return out


def tag_v0(ch):
    name = ch + "-v0"
    git("tag", "-a", name, "-m", "%s draft v0 - the text as the author handed it over" % ch)
    return name


def push(cfg, p):
    if not cfg.flag("push"):
        return False
    remote = cfg.r["remote"]
    if git("remote", "get-url", remote, check=False).returncode != 0:
        say("  (no git remote '%s' yet - this turn is committed locally only; see the guide, 'GitHub in the loop')" % remote)
        return False
    branch = git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    r = git("push", "-u", remote, branch, "--follow-tags", check=False)
    if r.returncode != 0:
        say("  ! push failed - the commit is safe locally and will go up with the next push:\n    " +
            (r.stderr or "").strip().replace("\n", "\n    "))
        return False
    say("  pushed to %s/%s" % (remote, branch))
    return True


def ensure_pr(cfg, p):
    if not (cfg.flag("pull_request") and p.branch and shutil.which("gh")):
        return
    if sh(["gh", "pr", "view", p.branch, "--json", "url", "-q", ".url"], check=False).returncode == 0:
        return
    body = ("Turn-by-turn work on `%s`. One commit per turn; each commit message carries the agent's handoff.\n\n"
            "Draft versions are tagged `%s-v1`, `%s-v2`, ...; compare any two under "
            "*Files changed* or with `git diff %s-v1 %s-v2`.\n\n"
            "Merging this pull request is the author accepting the chapter." % (p.ch, p.ch, p.ch, p.ch, p.ch))
    r = sh(["gh", "pr", "create", "--draft", "--head", p.branch,
            "--title", "%s - turns" % p.ch, "--body", body], check=False)
    if r.returncode == 0:
        say("  opened draft pull request: " + r.stdout.strip().splitlines()[-1])
    else:
        say("  (no pull request opened: %s)" % ((r.stderr or "").strip().splitlines() or ["gh failed"])[-1])


def ensure_branch(p):
    if not p.branch:
        return
    cur = git("rev-parse", "--abbrev-ref", "HEAD", check=False).stdout.strip()
    if cur == p.branch:
        return
    if git("show-ref", "--verify", "--quiet", "refs/heads/" + p.branch, check=False).returncode == 0:
        die("You are on '%s'; this chapter's turns live on '%s'.\nRun:  git switch %s" % (cur, p.branch, p.branch))
    git("switch", "-c", p.branch)
    say("created branch %s (from %s)" % (p.branch, cur))


def commit(subject, body, trailers, paths=None, author=None):
    if paths is None:
        git("add", "-A")
    else:
        git("add", "-A", "--", *paths)
    body = "\n".join(("> " + l) if l.startswith("Book-") else l for l in body.strip().splitlines())
    msg = subject + "\n\n" + (body + "\n\n" if body else "") + \
        "\n".join("Book-%s: %s" % kv for kv in trailers) + "\n"
    args = ["commit", "--allow-empty", "--cleanup=verbatim", "-F", "-"]
    if author:
        args += ["--author", author]
    git(*args, stdin=msg)
    return head()


# --------------------------------------------------------------------------
# notes, items, decisions
# --------------------------------------------------------------------------
def items_in(path):
    f = ROOT / path
    if not f.exists():
        return []
    return [(m.group(1), m.group(2).lower(), m.group(3).strip())
            for m in ITEM_RE.finditer(f.read_text(encoding="utf-8", errors="replace"))]


def window(plan, n, stop_at_decide=False):
    """Critic turns before turn n, back to the last writer turn (or decide gate)."""
    out = []
    for t in reversed(plan[:n - 1]):
        k = role_of(t.role).kind
        if k == "writer" or (stop_at_decide and t.role == "decide"):
            break
        if k == "critic":
            out.append(t)
    return list(reversed(out))


def gate_since_writer(plan, n):
    """The turn whose decisions section governs turn n. A deputy completes the author's section;
    where the author had no turn, the section is the deputy's own."""
    alone = None
    for t in reversed(plan[:n - 1]):
        if role_of(t.role).kind == "writer":
            break
        if t.role == "decide":
            return t
        if role_of(t.role).kind == "deputy":
            alone = t
    return alone


def scaffold_items(p, plan, n):
    turns = window(plan, n, stop_at_decide=True)
    digests = [i for i, t in enumerate(turns) if t.role == "digest"]
    if digests:
        turns = turns[digests[-1]:]
    return [(t, it) for t in turns for it in items_in(p.note(t))]


def write_scaffold(p, plan, t):
    path = ROOT / p.decisions
    text = path.read_text(encoding="utf-8") if path.exists() else "# Decisions - %s\n" % p.ch
    marker = "<!-- turns: turn %d -->" % t.n
    if marker in text:
        return 0
    rows = scaffold_items(p, plan, t.n)
    lines = ["", "## Turn %d - your decisions" % t.n, marker,
             "<!-- After each '=>' write: accept | reject | modify: <what to do instead>.",
             "     Items you leave blank are not implemented. -->"]
    for src, (iid, sev, title) in rows:
        lines.append("- %s (%s, %s) %s =>" % (iid, sev, src.agent, title.replace("=>", "->")))
    standing = standing_rows(p, text) if t.role == "decide" else []
    if standing:
        lines += ["", STANDING, "",
                  "<!-- The deputy took these %d decisions in your place. They are in the text, each with a red" % len(standing),
                  "     footnote. Write accept | reject | modify: ... only where you disagree: your ruling replaces",
                  "     the deputy's. What you leave blank stands, and its footnote goes when you close this turn.",
                  "     The ones the deputy was unsure of, marked with ?, come first. -->"] + standing
    if not rows and not standing:
        lines.append("(No numbered items were found in this round's notes. Read the notes in %s/ "
                     "and write your decisions here as free text.)" % p.notes)
    path.write_text(text.rstrip("\n") + "\n" + "\n".join(lines) + "\n", encoding="utf-8")
    return len(rows)


def section_rows(p, n):
    """([(id, ruling)] on the critics' items, [(ids, ruling)] on the deputy's standing decisions) of turn n."""
    path = ROOT / p.decisions
    marker = "<!-- turns: turn %d -->" % n
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    if marker not in text:
        return [], []
    items, _, standing = text.split(marker, 1)[1].split("\n## ", 1)[0].partition("\n" + STANDING)
    rows = [(m.group(1), m.group(2).strip()) for m in DECISION_RE.finditer(items)]
    also = []
    for m in DECISION_RE.finditer(standing):
        w = re.match(r"- (\d+\.\d+)(?: \(with ([\d., ]+)\))?", m.group(0))
        also.append(([w.group(1)] + re.findall(r"\d+\.\d+", w.group(2) or ""), m.group(2).strip()))
    return rows, also


def deputy_rulings(p, n):
    """{item: 'accept' | 'accept?' | 'reject' | ...} for the rulings of the deputy in the section of turn n."""
    out = {}
    for iid, ruling in section_rows(p, n)[0]:
        m = BY_RE.match(ruling)
        if m:
            out[iid] = m.group(2).lower() + m.group(3)
    return out


def by_number(ids):
    return sorted(set(ids), key=lambda x: tuple(int(k) for k in x.split(".")))


# --------------------------------------------------------------------------
# the deputy's footnotes: \deputy{items}{ruling}{what was decided and why}
# The footnotes in the text are the record of what the author has not seen yet.
# --------------------------------------------------------------------------
class Note:
    pass


def group_end(s, i):
    """s[i] is '{': the position after its matching '}', or -1."""
    depth = 0
    while i < len(s):
        if s[i] == "\\":
            i += 2
            continue
        depth += {"{": 1, "}": -1}.get(s[i], 0)
        i += 1
        if depth == 0:
            return i
    return -1


def swallowed_by(s, pos):
    """What would keep LaTeX from printing a footnote at this place: an environment, a heading, a formula."""
    stack, head_ = [], s[:pos]
    for m in re.finditer(r"\\(begin|end)\s*\{([A-Za-z]+\*?)\}", head_):
        if m.group(1) == "begin":
            stack.append(m.group(2))
        elif m.group(2) in stack:
            while stack.pop() != m.group(2):
                pass
    for env in stack:
        if env in NO_FOOTNOTE:
            return env
    for m in re.finditer(r"\\(chapter|section|subsection|subsubsection|paragraph|caption)\*?\s*(?:\[[^\]]*\])?\s*\{", head_):
        if group_end(s, m.end() - 1) > pos:
            return m.group(1)
    if len(re.findall(r"(?<!\\)\$\$", head_)) % 2:
        return "displayed formula"
    marks = re.findall(r"(?<!\\)\\([\[\]])", head_)
    return "displayed formula" if marks and marks[-1] == "[" else ""


def notes_in(raw, f=""):
    """The deputy footnotes of one file, in order. Commented-out ones do not count."""
    s = "\n".join(k + " " * (len(l) - len(k)) for l in raw.split("\n") for k in [strip_tex_comment(l)])
    out = []
    for m in re.finditer(r"\\deputy\s*(?=\{)", s):
        i, args = m.end(), []
        while len(args) < 3 and i < len(s) and s[i] == "{":
            j = group_end(s, i)
            if j < 0:
                break
            args.append(raw[i + 1:j - 1])
            i = j
            while len(args) < 3 and i < len(s) and s[i] in " \t\r\n":
                i += 1
        x = Note()
        x.file, x.start, x.end, x.line = f, m.start(), i, raw.count("\n", 0, m.start()) + 1
        x.ids = by_number(re.findall(r"\d+\.\d+", args[0])) if args else []
        x.ruling = args[1].strip() if len(args) > 1 else ""
        x.text = " ".join(args[2].split()) if len(args) > 2 else ""
        x.whole = len(args) == 3 and bool(x.ids) and bool(x.text)
        x.hidden = swallowed_by(s, x.start)
        out.append(x)
    return out


def footnotes(p, rev=""):
    """All of them in the unit's .tex files: as they are now, or as they were in a commit."""
    out = []
    for f in p.target_files():
        if f.endswith(".tex"):
            if rev:
                r = git("show", "%s:%s" % (rev, f), check=False)
                out += notes_in(r.stdout, f) if r.returncode == 0 else []
            else:
                out += notes_in((ROOT / f).read_bytes().decode("utf-8"), f)
    return out


def drop_footnotes(p, keep=()):
    """Take the footnotes out of the text, except those about an item in keep. Returns how many went."""
    gone = 0
    for f in sorted(set(x.file for x in footnotes(p))):
        raw = (ROOT / f).read_bytes().decode("utf-8")
        for x in reversed(notes_in(raw, f)):
            if set(x.ids) & set(keep):
                continue
            a, b = x.start, x.end
            ls = raw.rfind("\n", 0, a) + 1
            le = raw.find("\n", b)
            le = len(raw) if le < 0 else le
            before, after = raw[ls:a], raw[b:le]
            if not before.strip() and not after.strip(" \t\r%"):
                prev = raw[:ls - 1].rstrip(" \t\r") if ls else ""
                if prev.endswith("%") and not prev.endswith("\\%") and "%" not in after:
                    a, b = len(prev) - 1, le              # the line break after the footnote was the space
                else:
                    a, b = ls, min(le + 1, len(raw))      # no blank line left behind: it would end the paragraph
            elif (not before or before[-1] in " \t") and after[:1] in (" ", "\t"):
                b += 1
            raw = raw[:a] + raw[b:]
            gone += 1
        (ROOT / f).write_bytes(raw.encode("utf-8"))
    return gone


def standing_rows(p, decisions):
    """One line per footnote for the author's next decide turn; the uncertain ones first."""
    title = {}
    for m in re.finditer(r"(?m)^- (\d+\.\d+) (.*?) ?=>", decisions):
        title.setdefault(m.group(1), m.group(2))
    rows = []
    for x in footnotes(p):
        if x.ids:
            also = " (with %s)" % ", ".join(x.ids[1:]) if x.ids[1:] else ""
            rows.append(("?" not in x.ruling, "- %s%s %s [%s] %s =>" % (
                x.ids[0], also, title.get(x.ids[0], ""), x.ruling, x.text.replace("=>", "->"))))
    return [r for _, r in sorted(rows, key=lambda r: r[0])]


def deputy_problems(p, plan, t):
    """What is missing from a deputy's turn, or from the writer turn that carries its rulings out."""
    kind, gate, out = role_of(t.role).kind, gate_since_writer(plan, t.n), []
    if kind == "deputy":
        n = gate.n if gate else t.n
        old = git("show", "HEAD:" + p.decisions, check=False).stdout.split("\n")
        new = (ROOT / p.decisions).read_text(encoding="utf-8").split("\n")
        for a, b in zip(old, new):
            if a != b and not (DECISION_RE.match(a) and a.rstrip().endswith("=>") and b.startswith(a.rstrip())):
                out.append("`%s`: you may only complete lines that end in `=>`. This one was changed: %s" % (p.decisions, a[:90]))
        if len(old) != len(new):
            out.append("`%s`: lines were added or removed. Write each ruling on the line of its item." % p.decisions)
        rows = section_rows(p, n)[0]
        blank = [i for i, r in rows if not r]
        # what the author wrote before this turn is his, however he wrote it; the rest must have the deputy's form
        his = set(m.group(1) for m in DECISION_RE.finditer("\n".join(old)) if m.group(2).strip())
        odd = [i for i, r in rows if r and i not in his and not (
            BY_RE.match(r) and BY_RE.match(r).group(1).lower() == t.agent.lower() and BY_RE.match(r).group(4).strip(" :-"))]
        if blank:
            out.append("no ruling yet on: " + ", ".join(by_number(blank)))
        if odd:
            out.append("write these as `=> [%s] accept - reason`, `reject - reason` or `modify: what to do - reason`: %s" % (
                t.agent, ", ".join(by_number(odd))))
    elif kind == "writer":
        now = footnotes(p)
        ruled = deputy_rulings(p, gate.n) if gate else {}
        over = set(i for ids, r in (section_rows(p, gate.n)[1] if gate else []) if r for i in ids)
        shown = set(i for x in now for i in x.ids)
        must = (set(i for x in footnotes(p, "HEAD") for i in x.ids) | set(ruled)) - over
        if must - shown:
            out.append("no \\deputy footnote in the text for: " + ", ".join(by_number(must - shown)))
        if over & shown:
            out.append("the author has overruled these; carry out his ruling and delete the \\deputy footnote: " +
                       ", ".join(by_number(over & shown)))
        if shown - must - over:
            out.append("a \\deputy footnote for an item that the deputy did not rule on: " + ", ".join(by_number(shown - must - over)))
        text = (ROOT / p.decisions).read_text(encoding="utf-8") if now else ""
        everything = {}         # every ruling the deputy ever made in this unit
        for m in DECISION_RE.finditer(text):
            b = BY_RE.match(m.group(2))
            if b:
                everything[m.group(1)] = b.group(2).lower() + b.group(3)
        for x in now:
            where = "%s line %d (%s)" % (x.file, x.line, ", ".join(x.ids) or "no item number")
            if not x.whole:
                out.append("%s: write \\deputy{items}{ruling}{what was decided and why}" % where)
            elif not any(everything.get(i) == x.ruling.lower().rstrip(" :") for i in x.ids):
                out.append("%s: the footnote says `%s`, the ruling is `%s`" % (where, x.ruling, everything.get(x.ids[0], "missing")))
            elif x.hidden:
                out.append("%s: LaTeX prints no footnote inside a %s. Move it to the sentence that introduces it" % (where, x.hidden))
    return out


def send_back(cfg, p, t, todo):
    """The agent's turn is incomplete: say what is missing, and wait for it again."""
    label = cfg.agents[t.agent]["label"]
    say("  <- sent back to %s: %s" % (label, "; ".join(todo[:3]) + (" ..." if len(todo) > 3 else "")))
    task = ROOT / p.task(t)
    task.write_text(task.read_text(encoding="utf-8") + "\n## Sent back by turns.py\n\nYour turn is not finished yet:\n\n" +
                    "".join("- %s\n" % x for x in todo) +
                    "\nFix only this. Then write `%s` again.\n" % p.done(t), encoding="utf-8")
    (ROOT / p.done(t)).unlink()
    dispatch(cfg, p, t, "Read the last section of %s, \"Sent back by turns.py\", and do what it says." % p.task(t))
    wait_for(cfg, p, t)


def decisions_tally(p, t):
    path = ROOT / p.decisions
    if not path.exists():
        return {}, 0
    text = path.read_text(encoding="utf-8")
    marker = "<!-- turns: turn %d -->" % t.n
    if marker not in text:
        return {}, 0
    section = text.split(marker, 1)[1].split("\n## ", 1)[0].partition("\n" + STANDING)[0]
    tally, blank = {}, 0
    for m in DECISION_RE.finditer(section):
        w = re.match(r"[A-Za-z]+", m.group(2).strip())
        word = w.group(0).lower() if w else ("other" if m.group(2).strip() else "")
        if not word:
            blank += 1
        else:
            tally[word] = tally.get(word, 0) + 1
    return tally, blank


# --------------------------------------------------------------------------
# composing a task
# --------------------------------------------------------------------------
def fill(text, p, t, plan):
    rep = {"{chapter}": p.ch, "{dir}": p.dir, "{draft}": p.targets_text(), "{brief}": p.brief,
           "{decisions}": p.decisions, "{changelog}": p.changelog, "{notes}": p.notes,
           "{note}": p.note(t), "{note_stem}": "%s/%s" % (p.notes, p.stem(t)),
           "{turn}": str(t.n), "{turns}": str(len(plan)), "{agent}": t.agent, "{role}": t.role,
           "{section}": "## Turn %d - your decisions" % (gate_since_writer(plan, t.n) or t).n}
    for k, v in rep.items():
        text = text.replace(k, v)
    return _c(text)


def allowed_for(p, t, role):
    pats = [p.task(t), p.done(t)]
    if role.kind == "writer":
        pats += p.writer_files
    elif role.kind == "critic":
        pats += ["%s/t%02d-*" % (p.notes, t.n)]
    elif role.kind == "deputy":
        pats += [p.decisions]
    return pats


def compose(cfg, p, plan, t, recs, base=""):
    role = role_of(t.role)
    N = len(plan)
    label = cfg.agents[t.agent]["label"]
    L = ["# Task - %s - turn %d of %d - %s - %s" % (p.ch, t.n, N, t.role, label), ""]
    if role.kind == "author":
        L += [fill(role.body, p, t, plan), ""]
        return "\n".join(L)
    nums = version_tags(p.ch)
    ver = (" (current version: `%s-v%d`)" % (p.ch, nums[-1])) if nums else ""
    L += ["You are taking one turn in a sequence of turns on a book chapter. Other agents take the",
          "turns before and after yours. Nothing from chat carries over between turns: the files",
          "below are the whole memory of the project. Work from them, not from recollection.", "",
          "## Read first, in this order", "",
          "1. `AGENTS.md` - the book's rules. They bind you.",
          "2. `%s` - what this piece of work must achieve." % p.brief]
    k = 3
    have = p.target_files()
    if have or t.role != "draft":
        if len(p.targets) == 1:
            L.append("%d. `%s` - the text this unit works on%s." % (k, p.draft, ver)); k += 1
        else:
            L.append("%d. The text this unit works on%s:" % (k, ver)); k += 1
            L += ["   - `%s`%s" % (x, "" if (any(c in x for c in "*?[") or x in have) else " (does not exist yet)")
                  for x in p.targets]
    rd = p.reading()
    if rd:
        files, outside, missing, whole = rd
        files = [f for f in files if not p.is_target(f)]
        if files:
            if whole:
                L.append("%d. The rest of the book, in reading order. Read all of it before you write anything:" % k)
                L.append("   terms, notation and results in your text must agree with it. All of it is read-only.")
            else:
                L.append("%d. These parts of the book, read-only. The author has limited the reading for this unit;" % k)
                L.append("   the rest of the book is in the repository if you need to check something.")
            k += 1
            L += ["   - `%s`" % f for f in files]
        if outside:
            L.append("   Outside the repository, also read-only: " + ", ".join("`%s`" % x for x in outside) + ".")
        if p.book:
            L.append("   Other `.tex` files in the repository are not part of the book: older versions, drafts,")
            L.append("   copies. Do not treat them as current, and do not edit them.")
    win = window(plan, t.n)
    gate = gate_since_writer(plan, t.n)
    if role.kind == "writer" and t.role != "draft" and win:
        if gate:
            L.append("%d. `%s`, section `## Turn %d - your decisions` - the author's rulings. They govern this turn." % (
                k, p.decisions, gate.n)); k += 1
            if deputy_rulings(p, gate.n):
                L.append("   A ruling that begins with an agent's name in brackets was made in his place. It governs too,")
                L.append("   and it needs its `\\deputy` footnote in the text: see your role below.")
        else:
            L.append("%d. There is no author decision for this round: the judgment is yours, within your role's limits." % k); k += 1
    if role.kind == "deputy":
        L.append("%d. `%s`, section `## Turn %d - your decisions` - the list you have to complete." % (
            k, p.decisions, (gate or t).n)); k += 1
    blind = t.blind and role.kind == "critic" and t.role not in RECORD_ROLES
    if blind:
        L += ["%d. Independent review: form your own view from the files above. Until you have finished," % k,
              "   do **not** open `%s/`, `%s`, or any file under `%s/` other than this task:" % (p.notes, p.changelog, p.turns),
              "   they hold other agents' findings and the writer's own account of the draft."]
        k += 1
    elif win:
        L.append("%d. The critics' notes on this version:" % k); k += 1
        L += ["   - `%s` (%s, turn %d)" % (p.note(w), w.role, w.n) for w in win]
        if role.kind == "critic" and t.role not in ("digest", "verify"):
            L.append("   Do not repeat a point already made there; add to it only if you have new evidence.")
    if not blind and (ROOT / p.changelog).exists() and t.role != "draft":
        L.append("%d. `%s` - what earlier writer turns changed and why." % (k, p.changelog)); k += 1
    prev = [x for x in plan[:t.n - 1] if x.agent != "you"]
    if prev and not blind:
        L.append("%d. `%s` - the handoff from the previous agent turn." % (k, p.done(prev[-1]))); k += 1
    if t.role == "verify":
        writers = [x for x in plan[:t.n - 1] if role_of(x.role).kind == "writer"]
        if writers:
            w = writers[-1]
            asked, ruled = window(plan, w.n), gate_since_writer(plan, w.n)
            if asked or ruled:
                L.append("%d. What the revision in turn %d was asked to do:" % (k, w.n)); k += 1
                if ruled:
                    L.append("   - `%s`, section `## Turn %d - your decisions` (the author's rulings)" % (p.decisions, ruled.n))
                L += ["   - `%s` (%s, turn %d)" % (p.note(x), x.role, x.n) for x in asked]
        if len(nums) >= 2:
            L += ["", "What the last revision changed:", "",
                  "    git diff %s-v%d %s-v%d -- %s" % (p.ch, nums[-2], p.ch, nums[-1],
                                                      " ".join(shlex.quote(x) for x in p.targets))]
    L += ["", "## Your role: %s" % t.role, "", fill(role.body, p, t, plan), ""]
    if t.focus:
        L += ["## Focus for this turn, from the author", "", t.focus, ""]
    if role.kind == "critic":
        L += ["## Format of your notes", "",
              "Write `%s`. One heading per item, numbered with this turn's number:" % p.note(t), "",
              "    ### %d.1 · error · §2 eq. (4) - sign of the cross term" % t.n,
              "    ### %d.2 · gap · §3 - the bound is asserted, not derived" % t.n, "",
              "Severity is exactly one of `error` (wrong), `gap` (missing or unsupported), `clarity`",
              "(right but hard to follow), `idea` (optional addition). Under each heading: what you",
              "found, the evidence (derivation, recomputation, counter-example, quoted passage), and",
              "the concrete change you propose. End the file with a line `VERDICT: ready` or",
              "`VERDICT: fix-first`, followed by at most three sentences of justification.", ""]
    L += ["## Files you may write", ""]
    if role.kind == "writer":
        L += ["- `%s`" % x for x in p.writer_files]
    elif role.kind == "deputy":
        L += ["- `%s`: only the lines of that section that end in `=>`, and only what comes after the `=>`" % p.decisions]
    else:
        L += ["- `%s` (required)" % p.note(t),
              "- other files beginning `%s/t%02d-` - scripts or data you want kept as evidence" % (p.notes, t.n)]
    L += ["- `%s` (required, last - see below)" % p.done(t), ""]
    if role.kind == "writer":
        L += ["Lines in these files that end with `% keep` are the author's own words. Leave each of",
              "them exactly as it is, character for character.", ""]
    L += ["Everything else in the repository is read-only for you in this turn, and so is everything",
          "outside it. Do not run `git add`, `git commit`, `git push`, `git stash`, `git checkout` or any",
          "other command that changes git state; read-only git commands (`log`, `diff`, `show`, `blame`)",
          "are fine. The author's script, `turns.py`, commits your turn after checking it. Build only",
          "with the command in AGENTS.md.", "",
          "## Ending your turn", "",
          "Your final action is to write `%s`: three to eight lines of plain Markdown saying" % p.done(t),
          "what you did, what the next turn needs to know, and any question for the author.",
          "`turns.py` is waiting for that file. Write it last, and only when the work is complete.", ""]
    if base:
        L.append("<!-- turns: base=%s -->" % base)
        for x in p.guarded():
            L.append("<!-- turns: guard %s %s -->" % (sha1_of(ROOT / x), x))
    return "\n".join(L)


# --------------------------------------------------------------------------
# sending a task to an agent
# --------------------------------------------------------------------------
def resolve_send(cfg, agent):
    spec = cfg.agents[agent]["send"]
    if spec == "auto":
        if shutil.which("herdr"):
            return ["herdr", "agent", "prompt", agent, "{prompt}"]
        if shutil.which("hc"):
            return ["hc", "send", agent, "{prompt}"]
        return None
    if spec in ("manual", ""):
        return None
    return shlex.split(spec)


def dispatch(cfg, p, t, prompt=""):
    prompt = prompt or "Read %s and do exactly what it says." % p.task(t)
    argv = resolve_send(cfg, t.agent)
    label = cfg.agents[t.agent]["label"]
    if argv is None:
        say("\n  Paste this into the %s pane (started in %s):\n\n      %s\n" % (label, ROOT, prompt))
        return True
    rep = {"{prompt}": prompt, "{task}": p.task(t), "{root}": str(ROOT),
           "{timeout_ms}": str(cfg.timeout_s() * 1000), "{timeout_s}": str(cfg.timeout_s())}
    out = []
    for a in argv:
        for k, v in rep.items():
            a = a.replace(k, v)
        out.append(a)
    if not shutil.which(out[0]):
        die("Cannot reach %s: '%s' is not on your PATH.\nEdit [agent:%s] send in turns.ini "
            "(or set it to 'manual')." % (label, out[0], t.agent))
    say("  -> %s: %s" % (label, " ".join(shlex.quote(x) for x in out[:4]) + (" ..." if len(out) > 4 else "")))
    quick = cfg.agents[t.agent]["wait"] != "exit"     # herdr and hc only hand the prompt over
    for k in range(13):
        r = subprocess.run(out, cwd=str(ROOT), text=True, stdout=subprocess.PIPE if quick else None,
                           stderr=subprocess.STDOUT if quick else None)
        answer = (r.stdout or "").strip()
        if r.returncode == 0 or k == 12 or not re.search(r"busy|working", answer, re.I):
            break
        if k == 0:
            say("     (%s is still busy; trying again for two minutes)" % label)
        time.sleep(10)
    if answer:
        say(answer)
    if r.returncode != 0:
        say("\n  ! the send command exited with status %d." % r.returncode)
        say("    If %s did receive the prompt:   python3 turns.py next %s" % (label, p.ch))
        say("    If it did not (fix, then):      python3 turns.py next %s --resend" % p.ch)
        if out[0] == "herdr":
            say("    Is the agent named '%s' in Herdr?  herdr agent list ; herdr agent rename <pane_id> %s" % (t.agent, t.agent))
        sys.exit(1)
    return True


def wait_for(cfg, p, t):
    done = ROOT / p.done(t)
    label = cfg.agents[t.agent]["label"]
    if cfg.agents[t.agent]["wait"] == "exit":
        if not done.exists():
            die("%s finished without writing %s.\nRead its output above, then:  python3 turns.py next %s --resend" % (
                label, p.done(t), p.ch))
        return
    t0, last = time.time(), 0
    try:
        while not done.exists():
            el = time.time() - t0
            if el > cfg.timeout_s():
                die("Timed out after %s min waiting for %s.\nKeep waiting:  python3 turns.py next %s\n"
                    "Send again:   python3 turns.py next %s --resend" % (cfg.r["timeout_min"], p.done(t), p.ch, p.ch))
            if el - last >= 60:
                last = el
                say("  ... %d min - waiting for %s. If its pane shows a permission prompt, answer it there." % (el // 60, label))
            time.sleep(2)
    except KeyboardInterrupt:
        die("Stopped waiting. The turn is still open.\nResume:  python3 turns.py next %s" % p.ch, 130)
    time.sleep(1.5)


# --------------------------------------------------------------------------
# checking and committing a turn
# --------------------------------------------------------------------------
def check_turn(p, t, role):
    """Return (changed, problems). Problems are strings; any problem blocks the commit."""
    changed = changed_paths()
    allowed = allowed_for(p, t, role)
    probs = []
    task_text = (ROOT / p.task(t)).read_text(encoding="utf-8")
    m = re.search(r"<!-- turns: base=([0-9a-f]+) -->", task_text)
    if m and head() != m.group(1):
        log = git("log", "--oneline", m.group(1) + "..HEAD", check=False).stdout.strip()
        probs.append("git history moved during the turn (agents must not commit):\n      " +
                     log.replace("\n", "\n      ") +
                     "\n    Take the commit back but keep the work:  git reset --soft %s"
                     "\n    If the commits are yours, re-run with --accept-commits instead." % m.group(1)[:10])
    outside = [x for x in changed if not any(fnmatch.fnmatchcase(x, pat) for pat in allowed)]
    if outside:
        probs.append("it changed files outside its lane:\n      " + "\n      ".join(outside) +
                     "\n    Inspect:  git diff -- <file>        Discard:  git restore <file>"
                     "   (new files: git clean -n, then -f)")
    if role.kind == "critic" and p.note(t) not in changed:
        probs.append("it did not write its notes file %s" % p.note(t))
    for m in re.finditer(r"<!-- turns: guard ([0-9a-f]+|missing) (.+?) -->", task_text):
        if sha1_of(ROOT / m.group(2)) != m.group(1):
            probs.append("a file outside the repository changed during the turn: %s\n"
                         "    git does not track it, so it cannot be restored from here. Recover it from your own\n"
                         "    backup or its version history. If the change was yours, re-run with --accept-outside." % m.group(2))
    if role.kind == "writer":
        if not any(fnmatch.fnmatchcase(x, pat) for x in changed for pat in p.writer_files):
            probs.append("it changed none of the files it was given: %s" % ", ".join(p.writer_files))
        for f in [x for x in changed if p.is_target(x)]:
            old = git("show", "HEAD:" + f, check=False)
            if old.returncode != 0:
                continue
            now = set(l.rstrip() for l in (ROOT / f).read_text(encoding="utf-8", errors="replace").splitlines()) \
                if (ROOT / f).is_file() else set()
            lost = [l.rstrip() for l in old.stdout.splitlines() if KEEP_RE.search(l) and l.rstrip() not in now]
            if lost:
                probs.append("it altered %d protected line(s) marked '%% keep' in %s:\n      " % (len(lost), f) +
                             "\n      ".join(x.strip()[:100] for x in lost[:5]))
    return changed, probs


def finish_agent_turn(cfg, p, plan, t, accept_commits=False, accept_outside=False):
    role = role_of(t.role)
    changed, probs = check_turn(p, t, role)
    probs += deputy_problems(p, plan, t)
    if accept_commits:
        probs = [x for x in probs if not x.startswith("git history moved")]
    if accept_outside:
        probs = [x for x in probs if not x.startswith("a file outside the repository")]
    label = cfg.agents[t.agent]["label"]
    if probs:
        say("\n  x turn %d (%s, %s) is NOT committed:" % (t.n, t.role, label))
        for x in probs:
            say("  - " + x)
        say("\n  Fix or discard, then:   python3 turns.py next %s     (re-checks, then commits)" % p.ch)
        say("  Abandon the turn:       git stash push -u -m 'abandoned t%02d'   then   python3 turns.py next %s" % (t.n, p.ch))
        sys.exit(2)
    handoff = (ROOT / p.done(t)).read_text(encoding="utf-8", errors="replace").strip()
    author = "%s <%s>" % (label, cfg.r["agent_email"].replace("{agent}", t.agent))
    allowed = allowed_for(p, t, role)
    mine = [x for x in changed if any(fnmatch.fnmatchcase(x, pat) for pat in allowed)]
    sha = commit("%s t%02d/%02d · %s · %s" % (p.ch, t.n, len(plan), t.role, t.agent), handoff,
                 [("Chapter", p.ch), ("Turn", t.n), ("Role", t.role), ("Agent", t.agent)],
                 paths=mine, author=author)
    extra = ""
    if role.kind == "writer":
        extra = ("  tagged " + tag_version(p.ch, "turn %d, %s by %s" % (t.n, t.role, t.agent))) \
            if any(p.is_target(x) for x in changed) else "  (text unchanged - no new version)"
    elif role.kind == "critic":
        c = tally(items_in(p.note(t)))
        extra = "  items: " + (fmt_tally(c) or "none")
    elif role.kind == "deputy":
        extra = "  in your place: " + fmt_rulings(deputy_rulings(p, (gate_since_writer(plan, t.n) or t).n))
    say("  ok turn %d committed %s%s" % (t.n, sha[:7], extra))
    if role.kind == "writer" and footnotes(p):
        say("  %d decisions made in your place now show as red footnotes in the text" % len(footnotes(p)))
    if push(cfg, p):
        ensure_pr(cfg, p)


def fmt_rulings(r):
    """{item: 'accept?'} -> '31 accept  22 reject  14 modify  (9 marked ?)'"""
    c = {w: sum(1 for x in r.values() if x.rstrip("?") == w) for w in ("accept", "reject", "modify")}
    unsure = sum(1 for x in r.values() if x.endswith("?"))
    return "  ".join("%d %s" % (n, w) for w, n in c.items() if n) + ("  (%d marked ?)" % unsure if unsure else "")


def tally(items):
    c = {}
    for _, sev, _ in items:
        c[sev] = c.get(sev, 0) + 1
    return c


def fmt_tally(c):
    return "  ".join("%d %s" % (c[s], s) for s in SEVERITIES if c.get(s))


def precheck(cfg, p):
    """Everything that can stop a unit from starting, checked before a branch is made."""
    if not head():
        die("This repository has no commits yet. Make the first one, then run again:\n"
            "  git add -A && git commit -m 'book scaffold'")
    brief, tpl = ROOT / p.brief, KIT / "templates" / "brief.md"
    if not brief.exists() or (tpl.exists() and brief.read_text(encoding="utf-8").strip() == tpl.read_text(encoding="utf-8").strip()):
        die("%s is still the empty template.\nThe brief is the one step that cannot be delegated: "
            "write it, then run again." % p.brief)
    outside = [x for x in changed_paths() if not x.startswith(p.dir + "/")]
    if outside:
        die("Uncommitted changes outside %s/ (%d paths):\n  %s%s\n"
            "The script needs a clean tree to tell an agent's changes from yours. Save a checkpoint first:\n"
            "  git add -A && git commit -m 'checkpoint before turns'\n"
            "or add what should never be committed to .gitignore." % (
                p.dir, len(outside), "\n  ".join(outside[:15]), "\n  ..." if len(outside) > 15 else ""))


def start(cfg, p):
    precheck(cfg, p)
    commit("%s t00 · brief and plan · you" % p.ch, "",
           [("Chapter", p.ch), ("Turn", 0), ("Role", "brief"), ("Agent", "you")])
    say("  ok brief and plan committed %s" % head()[:7])
    if p.target_files() and not version_tags(p.ch):
        say("  existing text tagged " + tag_v0(p.ch))
    if push(cfg, p):
        ensure_pr(cfg, p)


# --------------------------------------------------------------------------
# commands
# --------------------------------------------------------------------------
def setup(ch):
    cfg = Cfg()
    p = Paths(cfg, ch)
    plan = load_plan(p)
    return cfg, p, plan


def position(p, plan):
    recs = history(p.ch)
    done_n = recs[-1].n if recs else -1
    return recs, done_n


def cmd_next(a):
    cfg, p, plan = setup(a.chapter)
    errs, warns = lint(cfg, p, plan)
    if errs:
        die("The plan has errors:\n  " + "\n  ".join(errs))
    cur = git("rev-parse", "--abbrev-ref", "HEAD", check=False).stdout.strip()
    if p.branch and cur != p.branch and git(
            "show-ref", "--verify", "--quiet", "refs/heads/" + p.branch, check=False).returncode != 0:
        precheck(cfg, p)    # first start: fail here, on your own branch, before one is created
    ensure_branch(p)
    recs, done_n = position(p, plan)
    if done_n < 0:
        start(cfg, p)
        done_n = 0
    n = done_n + 1
    if n > len(plan):
        say("%s: all %d turns are done. Read the pull request, then merge it when the chapter is yours:" % (p.ch, len(plan)))
        say("  gh pr view %s --web\n  gh pr ready %s && gh pr merge %s --merge" % (p.branch or "", p.branch or "", p.branch or ""))
        return "complete"
    t = plan[n - 1]
    role = role_of(t.role)
    task = ROOT / p.task(t)
    say("\n%s turn %d/%d: %s · %s" % (p.ch, n, len(plan), t.role, cfg.agents[t.agent]["label"]))
    if role.kind == "author":
        hint = [] if t.role == "decide" else review_hint(p)
        if not task.exists():
            dirty = changed_paths()
            if dirty:
                die("Working tree is not clean:\n  %s\nCommit or stash, then run again." % "\n  ".join(dirty))
            task.parent.mkdir(parents=True, exist_ok=True)
            text = compose(cfg, p, plan, t, recs)
            if hint:
                text += "\n## What the agents changed\n\n" + "".join(
                    "%s:\n\n    %s\n\n" % h for h in hint)
            task.write_text(text, encoding="utf-8")
            if t.role == "decide":
                k = write_scaffold(p, plan, t)
                say("  listed %d item(s) for you in %s" % (k, p.decisions))
                if footnotes(p):
                    say("  and, at the end of the list, the %d decisions made in your place" % len(footnotes(p)))
        say("  Your turn. Instructions: %s" % p.task(t))
        if t.role == "decide":
            say("  Edit %s, then:   python3 turns.py done %s" % (p.decisions, p.ch))
        else:
            for label, cmd in hint:
                say("  %s:\n    %s" % (label, cmd))
            say("  When you are finished:   python3 turns.py done %s" % p.ch)
        return "gate"
    fresh = not task.exists()
    if fresh:
        dirty = changed_paths()
        if dirty:
            die("Working tree is not clean:\n  %s\nCommit or stash, then run again." % "\n  ".join(dirty))
        task.parent.mkdir(parents=True, exist_ok=True)
        (ROOT / p.notes).mkdir(parents=True, exist_ok=True)
        if role.kind == "deputy":
            gate = gate_since_writer(plan, n)
            if not gate:                      # no turn of the author's before it: the script makes the list
                k = write_scaffold(p, plan, t)
                commit("%s · %d item(s) listed for %s to rule on" % (p.ch, k, t.agent), "", [], paths=[p.decisions])
            if not [i for i, r in section_rows(p, (gate or t).n)[0] if not r]:
                commit("%s t%02d/%02d · %s · %s" % (p.ch, n, len(plan), t.role, t.agent), "Nothing was left to rule on.",
                       [("Chapter", p.ch), ("Turn", n), ("Role", t.role), ("Agent", t.agent)])
                say("  nothing left to rule on; on to the next turn")
                return "ok"
        task.write_text(compose(cfg, p, plan, t, recs, base=head()), encoding="utf-8")
    done = ROOT / p.done(t)
    if not done.exists():
        if fresh or a.resend:
            dispatch(cfg, p, t)
        else:
            say("  already sent; waiting for %s  (send again with --resend)" % p.done(t))
        wait_for(cfg, p, t)
    for _ in range(2):
        todo = deputy_problems(p, plan, t)
        if not todo:
            break
        send_back(cfg, p, t, todo)
    finish_agent_turn(cfg, p, plan, t, accept_commits=a.accept_commits, accept_outside=a.accept_outside)
    return "ok"


def cmd_run(a):
    count = 0
    while True:
        res = cmd_next(a)
        a.resend = False
        count += 1
        if res in ("gate", "complete"):
            return
        if a.until and count >= a.until:
            return


def cmd_done(a):
    cfg, p, plan = setup(a.chapter)
    ensure_branch(p)
    recs, done_n = position(p, plan)
    n = done_n + 1
    if done_n < 0 or n > len(plan):
        die("No open gate for %s." % p.ch)
    t = plan[n - 1]
    role = role_of(t.role)
    if role.kind != "author" or not (ROOT / p.task(t)).exists():
        die("No open gate for %s: turn %d is %s · %s.\nRun:  python3 turns.py next %s" % (p.ch, n, t.role, t.agent, p.ch))
    body = a.message or ""
    over = []
    deputy_next = n < len(plan) and role_of(plan[n].role).kind == "deputy"
    if t.role == "decide":
        tl, blank = decisions_tally(p, t)
        over = [(ids, r) for ids, r in section_rows(p, t.n)[1] if r]
        if not tl and blank and not a.force and not deputy_next and not over:
            die("No decisions yet in %s (%d item(s) still end in '=>').\n"
                "Write accept / reject / modify after each, or use --force to close the gate anyway." % (p.decisions, blank))
        summary = ", ".join("%d %s" % (v, k) for k, v in sorted(tl.items()))
        if blank:
            summary += (", " if summary else "") + (
                "%d left to %s" % (blank, cfg.agents[plan[n].agent]["label"]) if deputy_next else "%d undecided (not implemented)" % blank)
        if summary:
            say("  decisions: " + summary)
            body = (body + "\n\n" if body else "") + "Decisions: " + summary
    if footnotes(p):    # the author has seen what was decided in his place: what he did not overrule is final
        gone = drop_footnotes(p, keep=[i for ids, _ in over for i in ids])
        line = "%d decision(s) made in your place stand; their footnotes are gone from the text" % gone
        if over:
            line += ". %d overruled" % len(over)
            if not any(role_of(x.role).kind == "writer" and x.role != "tighten" for x in plan[n:]):
                line += ", but no writer turn follows: add 'claude   revise' after this turn in %s" % p.plan
        say("  " + line)
        body = (body + "\n\n" if body else "") + line[0].upper() + line[1:]
    draft_changed = any(p.is_target(x) for x in changed_paths())
    sha = commit("%s t%02d/%02d · %s · you" % (p.ch, t.n, len(plan), t.role), body,
                 [("Chapter", p.ch), ("Turn", t.n), ("Role", t.role), ("Agent", "you")])
    extra = ("  tagged " + tag_version(p.ch, "turn %d, edited by the author" % t.n)) if draft_changed else ""
    say("  ok turn %d committed %s%s" % (t.n, sha[:7], extra))
    if push(cfg, p):
        ensure_pr(cfg, p)
    if n == len(plan):
        say("\n%s: all turns are done. Merge when the chapter is yours:" % p.ch)
        say("  gh pr ready %s && gh pr merge %s --merge" % (p.branch, p.branch))
    else:
        say("  Continue:   python3 turns.py run %s" % p.ch)


def cmd_status(a):
    cfg, p, plan = setup(a.chapter)
    errs, warns = lint(cfg, p, plan)
    recs, done_n = position(p, plan)
    by_n = {r.n: r for r in recs}
    tags = {}
    for line in git("tag", "--list", p.ch + "-v*", "--format=%(objectname) %(*objectname) %(refname:short)").stdout.splitlines():
        parts = line.split()
        if len(parts) == 3:
            tags[parts[1]] = parts[2]
        elif len(parts) == 2:
            tags[parts[0]] = parts[1]
    cur = git("rev-parse", "--abbrev-ref", "HEAD", check=False).stdout.strip()
    say("%s - %d turns - branch %s%s" % (p.ch, len(plan), cur, "" if (not p.branch or cur == p.branch) else "  (this chapter's branch: %s)" % p.branch))
    say("  edits: %s" % ", ".join(p.targets))
    rd = p.reading()
    if rd:
        files, outside, missing, whole = rd
        words = sum(len((ROOT / f).read_text(encoding="utf-8", errors="replace").split()) for f in files if (ROOT / f).is_file())
        say("  reads: %s - %d files, about %s words%s" % (
            "the whole book" if whole else "part of the book", len(files), "{:,}".format(round(words, -3)),
            ("; outside the repo: " + ", ".join(outside)) if outside else ""))
        for x in missing:
            warns.append("%s is included by the book but does not exist" % x)
    say("")
    say("  %-3s %-8s %-15s %-9s %s" % ("#", "agent", "role", "state", "result"))
    for t in plan:
        r = by_n.get(t.n)
        agent, rname = (r.agent, r.role) if r else (t.agent, t.role)
        kind = role_of(rname).kind if (KIT / "roles" / (rname + ".md")).exists() else ""
        if r:
            state, res = r.sha[:7], ""
            if kind == "critic":
                res = fmt_tally(tally(items_in("%s/t%02d-%s-%s.md" % (p.notes, t.n, rname, agent)))) or "no items"
            elif kind == "deputy":
                res = "in your place: " + (fmt_rulings(deputy_rulings(p, (gate_since_writer(plan, t.n) or t).n)) or "nothing to rule on")
            elif kind == "writer" or r.sha in tags:
                add = rem = 0
                for ln in git("show", "--numstat", "--format=", r.sha, "--", *p.targets, check=False).stdout.splitlines():
                    f = ln.split("\t")
                    if len(f) >= 3 and f[0].isdigit() and f[1].isdigit():
                        add, rem = add + int(f[0]), rem + int(f[1])
                res = (tags.get(r.sha, "") + ("   +%d / -%d lines" % (add, rem) if (add or rem) else "")).strip()
            if (r.agent, r.role) != (t.agent, t.role):
                res += "   (plan now says %s %s)" % (t.agent, t.role)
        elif t.n == done_n + 1 and done_n >= 0:
            open_ = (ROOT / p.task(t)).exists()
            state = "OPEN" if open_ else "next"
            res = ("waiting for you: python3 turns.py done %s" % p.ch) if (open_ and kind == "author") else \
                  ("in progress" if open_ else "")
        else:
            state, res = "-", ""
        say("  %-3d %-8s %-15s %-9s %s" % (t.n, agent, rname, state, res))
    say("")
    if done_n < 0:
        say("  Not started. Write %s, then:  python3 turns.py run %s" % (p.brief, p.ch))
    elif footnotes(p):
        say("  %d decisions made in your place show as red footnotes in the text" % len(footnotes(p)))
    if done_n >= len(plan):
        say("  Complete. Merge when the chapter is yours:  gh pr ready %s && gh pr merge %s --merge" % (p.branch, p.branch))
    for e in errs:
        say("  error: " + e)
    for w in warns:
        say("  note:  " + w)


def cmd_task(a):
    cfg, p, plan = setup(a.chapter)
    recs, done_n = position(p, plan)
    n = a.n or max(done_n, 0) + 1
    if not 1 <= n <= len(plan):
        die("Turn %d is outside the plan (1..%d)." % (n, len(plan)))
    say(compose(cfg, p, plan, plan[n - 1], recs))


def cmd_undo(a):
    cfg, p, plan = setup(a.chapter)
    ensure_branch(p)
    recs, done_n = position(p, plan)
    if done_n < 1:
        die("Nothing to undo for %s." % p.ch)
    if changed_paths():
        die("A turn is in progress or the tree is dirty. To abandon work in progress without losing it:\n"
            "  git stash push -u -m 'abandoned'\nthen run undo again if you still want it.")
    last = recs[-1]
    if last.sha != head():
        die("The last turn's commit (%s, turn %d) is not at HEAD; other commits came after it.\n"
            "Revert by hand:  git revert %s   and add the trailer lines\n"
            "  Book-Chapter: %s\n  Book-Undo: %d" % (last.sha[:7], last.n, last.sha[:7], p.ch, last.n))
    git("revert", "--no-commit", "HEAD")
    commit("%s undo t%02d · %s · %s" % (p.ch, last.n, last.role, last.agent), a.message or "",
           [("Chapter", p.ch), ("Undo", last.n)])
    say("  ok turn %d (%s, %s) reverted; history kept. Next turn is %d again." % (last.n, last.role, last.agent, last.n))
    push(cfg, p)


def cmd_new(a):
    cfg = Cfg()
    p = Paths(cfg, a.chapter)
    if not re.match(r"^[A-Za-z0-9][A-Za-z0-9._-]*$", a.chapter):
        die("Chapter folder names use letters, digits, dot, dash, underscore: e.g. ch06 or ch06-sizing.")
    d = ROOT / p.dir
    if (d / "plan.txt").exists():
        die("%s already has a plan. Edit %s directly." % (p.dir, p.plan))
    if a.chapter in ("roles", "plans", "templates"):
        die("'%s' is a folder of the kit; pick another name." % a.chapter)
    name = a.plan or cfg.r["default_plan"]
    src = KIT / "plans" / (name + ".txt")
    if not src.exists():
        die("No plan template plans/%s.txt. Available: %s" % (
            name, ", ".join(sorted(x.stem for x in (KIT / "plans").glob("*.txt")))))
    a.plan = name
    (d / "notes").mkdir(parents=True, exist_ok=True)
    (d / "turns").mkdir(parents=True, exist_ok=True)
    head_lines = []
    if a.edit:
        head_lines += ["# The files this unit may modify. Everything else is read-only.",
                       "edit: " + ", ".join(a.edit)]
    elif cfg.r["book"].strip():
        head_lines += ["# Name the files this unit may modify, then delete the leading '# ':",
                       "# edit: chapter_x.tex, chapter_y.tex"]
    if a.read:
        head_lines += ["# What agents are told to read: book (all of it), files, or !files to skip.",
                       "read: " + ", ".join(a.read)]
    elif cfg.r["book"].strip():
        head_lines += ["# Agents read the whole book by default. To narrow it, for example:",
                       "# read: book, !appendix_*.tex"]
    body = src.read_text(encoding="utf-8")
    (d / "plan.txt").write_text(("\n".join(head_lines) + "\n\n" if head_lines else "") + body, encoding="utf-8")
    tpl = KIT / "templates" / "brief.md"
    if not (d / "brief.md").exists():
        (d / "brief.md").write_text(tpl.read_text(encoding="utf-8") if tpl.exists() else "# Chapter brief\n", encoding="utf-8")
    if not (d / "decisions.md").exists():
        (d / "decisions.md").write_text("# Decisions - %s\n\nYours alone. turns.py lists each round's items here; you rule on them.\n" % a.chapter, encoding="utf-8")
    if not (d / "changelog.md").exists():
        (d / "changelog.md").write_text("# Changelog - %s\n\nWriter turns append here: what changed, item by item, and why.\n" % a.chapter, encoding="utf-8")
    say("created %s/ with the '%s' plan:" % (p.dir, a.plan))
    plan = load_plan(p)
    for t in plan:
        say("  %2d  %-8s %-15s %s" % (t.n, t.agent, t.role, ("| " + t.focus) if t.focus else ""))
    errs, warns = lint(cfg, p, plan)
    for x in errs:
        say("  error: " + x)
    for x in warns:
        say("  note:  " + x)
    say("\nNext: write %s (and edit %s if you want other turns), then\n  python3 turns.py run %s" % (p.brief, p.plan, a.chapter))


def cmd_doctor(a):
    cfg = Cfg()
    ok = lambda b, msg, fix="": say("  %s %s%s" % ("ok " if b else "x  ", msg, ("\n       -> " + fix) if (fix and not b) else ""))
    say("turns.py doctor - %s\n" % ROOT)
    ok(sys.version_info >= (3, 8), "python %d.%d" % sys.version_info[:2], "needs Python 3.8+")
    name = git("config", "user.name", check=False).stdout.strip()
    mail = git("config", "user.email", check=False).stdout.strip()
    ok(bool(name and mail), "git identity: %s <%s>" % (name or "?", mail or "?"),
       "git config --global user.name '...' ; git config --global user.email '...'")
    ok(bool(head()), "repository has commits", "git add -A && git commit -m 'book scaffold'")
    remote = cfg.r["remote"]
    url = git("remote", "get-url", remote, check=False).stdout.strip()
    ok(bool(url), "remote '%s': %s" % (remote, url or "none"),
       "gh repo create <name> --private --source=. --remote=%s --push" % remote)
    gh = shutil.which("gh")
    ok(bool(gh), "GitHub CLI (gh) installed", "brew install gh   (optional: only draft pull requests need it)")
    if gh:
        ok(sh(["gh", "auth", "status"], check=False).returncode == 0, "gh is signed in", "gh auth login")
    gi = (ROOT / ".gitignore").read_text(encoding="utf-8") if (ROOT / ".gitignore").exists() else ""
    ok("build/" in gi or "*.aux" in gi, ".gitignore covers LaTeX build output",
       "add the kit's .gitignore lines, or LaTeX output will trip the ownership check")
    ok((ROOT / "AGENTS.md").exists(), "AGENTS.md present", "copy the kit's AGENTS.md and fill in the bracketed parts")
    dirty = changed_paths()
    ok(not dirty, "working tree is clean" if not dirty else "working tree has %d uncommitted path(s)" % len(dirty),
       "turns need a clean tree: git add -A && git commit -m 'checkpoint before turns'")
    book = cfg.r["book"].strip()
    if book:
        if not (ROOT / book).is_file():
            ok(False, "book root %s" % book, "set book = <root .tex> in turns.ini")
        else:
            files, outside, missing = book_files(book)
            words = sum(len((ROOT / f).read_text(encoding="utf-8", errors="replace").split()) for f in files)
            ok(not missing, "book: %s includes %d files, about %s words" % (book, len(files), "{:,}".format(round(words, -3))),
               "included but not found: " + ", ".join(missing))
            for x in outside:
                ok((ROOT / x).is_file(), "outside the repo (read-only, guarded): %s" % x, "the book needs this file at that relative path")
    say("")
    for name, d in sorted(cfg.agents.items()):
        if name == "you":
            continue
        argv = resolve_send(cfg, name)
        if argv is None:
            how = "manual - you paste one line per turn" + ("  (send = auto found neither herdr nor hc on PATH)" if d["send"] == "auto" else "")
            ok(True, "%-7s %s" % (name, how))
        else:
            ok(bool(shutil.which(argv[0])), "%-7s via: %s" % (name, " ".join(argv)), "'%s' is not on PATH" % argv[0])
    say("")
    roles = sorted(x.stem for x in (KIT / "roles").glob("*.md"))
    kinds = {}
    for r in roles:
        kinds.setdefault(role_of(r).kind, []).append(r)
    for k in ("writer", "critic", "author", "deputy"):
        say("  %-7s roles: %s" % (k, ", ".join(kinds.get(k, [])) or "-"))
    say("\nHerdr agents must carry the roster names above. In Herdr:  herdr agent list ; herdr agent rename <pane_id> <name>")


def main():
    global ROOT, CMD
    ap = argparse.ArgumentParser(description="n turns of writer and critic agents on a book chapter, recorded in git.")
    sub = ap.add_subparsers(dest="cmd")
    s = sub.add_parser("doctor", help="check git, GitHub, agents, config"); s.set_defaults(fn=cmd_doctor)
    s = sub.add_parser("new", help="scaffold a chapter or other unit of work"); s.add_argument("chapter"); s.add_argument("--plan", default="")
    s.add_argument("--edit", nargs="+", default=[], metavar="FILE", help="the files this unit may modify")
    s.add_argument("--read", nargs="+", default=[], metavar="WHAT", help="book, files, or !files to skip")
    s.set_defaults(fn=cmd_new)
    s = sub.add_parser("status", help="where the chapter stands"); s.add_argument("chapter"); s.set_defaults(fn=cmd_status)
    for name, fn, hlp in (("next", cmd_next, "run the next turn, or open your gate"),
                          ("run", cmd_run, "run turns until your gate or a problem")):
        s = sub.add_parser(name, help=hlp)
        s.add_argument("chapter")
        s.add_argument("--resend", action="store_true", help="send the open turn's prompt again")
        s.add_argument("--accept-commits", action="store_true", help="commits made during the turn are yours; accept them")
        s.add_argument("--accept-outside", action="store_true", help="a change to a guarded file outside the repo is yours; accept it")
        if name == "run":
            s.add_argument("--until", type=int, default=0, metavar="K", help="stop after K turns")
        s.set_defaults(fn=fn)
    s = sub.add_parser("done", help="close your own gate"); s.add_argument("chapter"); s.add_argument("-m", "--message", default=""); s.add_argument("--force", action="store_true"); s.set_defaults(fn=cmd_done)
    s = sub.add_parser("task", help="print the task a turn would receive"); s.add_argument("chapter"); s.add_argument("n", nargs="?", type=int); s.set_defaults(fn=cmd_task)
    s = sub.add_parser("undo", help="revert the last turn, keeping history"); s.add_argument("chapter"); s.add_argument("-m", "--message", default=""); s.set_defaults(fn=cmd_undo)
    a = ap.parse_args()
    if not a.cmd:
        ap.print_help()
        return
    ROOT = find_root()
    here = os.path.relpath(str(Path(__file__).resolve()), str(ROOT)).replace(os.sep, "/")
    CMD = "python3 " + (shlex.quote(here) if not here.startswith("..") else shlex.quote(str(Path(__file__).resolve())))
    try:
        a.fn(a)
    except BrokenPipeError:
        sys.exit(0)


if __name__ == "__main__":
    main()
