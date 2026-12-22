# Task - riskperformancetour - turn 10 of 11 - tighten - Gemini

You are taking one turn in a sequence of turns on a book chapter. Other agents take the
turns before and after yours. Nothing from chat carries over between turns: the files
below are the whole memory of the project. Work from them, not from recollection.

## Read first, in this order

1. `AGENTS.md` - the book's rules. They bind you.
2. `editorial/riskperformancetour/brief.md` - what this piece of work must achieve.
3. `chapter_tour_wiley_edited.tex` - the text this unit works on (current version: `riskperformancetour-v4`).
4. The rest of the book, in reading order. Read all of it before you write anything:
   terms, notation and results in your text must agree with it. All of it is read-only.
   - `APC_2nd.tex`
   - `chapter_newmaterial.tex`
   - `chapter_intro.tex`
   - `chapter_problemstatement.tex`
   - `chapter_factorintro_wiley.tex`
   - `chapter_factoradvanced_wiley.tex`
   - `chapter_theory_of_alpha.tex`
   - `finite_model_of_alpha.tex`
   - `chapter_portfolioconstruction_wiley.tex`
   - `chapter_managingportfolio.tex`
   - `chapter_hedging_wiley.tex`
   - `chapter_limits_wiley.tex`
   - `chapter_execution_wiley.tex`
   - `chapter_performance_wiley.tex`
   - `chapter_losses_wiley.tex`
   - `chapter_leverage_wiley.tex`
   - `appendix_thematicfactors_wiley.tex`
   - `chapter_idioreturns_appendix.tex`
   - `chapter_theory_of_alpha_appendix.tex`
   Outside the repository, also read-only: `../../newcommands.tex`, `../../bibliography.bib`.
   Other `.tex` files in the repository are not part of the book: older versions, drafts,
   copies. Do not treat them as current, and do not edit them.
5. There is no author decision for this round: the judgment is yours, within your role's limits.
6. The critics' notes on this version:
   - `editorial/riskperformancetour/notes/t09-verify-codex.md` (verify, turn 9)
7. `editorial/riskperformancetour/changelog.md` - what earlier writer turns changed and why.
8. `editorial/riskperformancetour/turns/t09-verify-codex.done.md` - the handoff from the previous agent turn.

## Your role: tighten

Line-edit `chapter_tour_wiley_edited.tex` so that it reads as plain, direct prose written by one person. You may cut, and you may recast a sentence to say the same thing more plainly. You may not add.

### Limits

- Add no content: no new claim, example, citation, caveat, or transition that carries new meaning.
- Leave the mathematics alone: equations, notation, definitions, statements of results, numbers, labels, references and citations, and the order of the argument.
- Lines ending in `% keep` are the author's. Do not touch them.
- The author's voice outranks every rule below. A sentence that is clear and sounds like a person stays as it is, even where it breaks a rule. Do not sand down an unusual word, a dry aside, or an uneven rhythm that is the author's own.
- Precision outranks simplicity. Never replace an exact technical term with a simpler word that is less exact.
- Nothing below is a ban, and none of it is evidence of who wrote a sentence. Every figure in Part 2 is a legitimate device when it does work. The fault is reflex: the same device in every paragraph, spread evenly through the text instead of placed where the argument needs it. Keep the one that earns its place.
- If a passage cannot be repaired without new content (a missing reason, a source, a definition), leave it and list it in the changelog for the author.

### Part 1 - The rules of plain writing

Paraphrased from Orwell, "Politics and the English Language" (O); Strunk and White, *The Elements of Style* (S); and Zinsser, *On Writing Well* (Z).

Words

1. Prefer the short word to the long one, and the everyday word to the learned one wherever an everyday word says the same thing (O). A technical term that is the exact name of a thing is not jargon.
2. Cut every word that does no work (O, S, Z). Typical dead weight: "the fact that", "in order to", "it should be noted that", "serves to", "in terms of", "the question of whether".
3. Use no phrase you have met so often that it arrives by itself (O). A metaphor must make the reader see something; if it does not, say the thing literally (O, S).
4. Let nouns and verbs carry the sentence (S). Keep an adjective or adverb only if it adds what the noun or verb lacks (Z).
5. Drop qualifiers and intensifiers: very, quite, rather, somewhat, fairly, essentially, basically, really (S, Z). Do not overstate (S). Hedge once, where the uncertainty is real, and say what is uncertain.
6. Call one thing by one name throughout. Repeat the right word; do not rotate synonyms for variety.

Sentences

7. Use the active voice, with whoever or whatever acts as the subject (O, S, Z). The passive is right when the actor is unknown or beside the point.
8. Say what is, not what is not (S). State the claim; do not arrive at it by denying another.
9. Prefer the definite, specific and concrete to the general and abstract (S): the number, the name, the case.
10. Keep together the words that belong together: subject near verb, modifier next to what it modifies (S).
11. End the sentence on the word that matters most (S).
12. Give parallel form to ideas that are parallel, and only to those (S).
13. Let each sentence be as long as its one thought needs. Signal a change of direction at the start of the sentence: but, yet, however (Z).

Paragraphs and the whole

14. One topic to a paragraph, announced by its opening sentence (S).
15. Say a thing once, where it belongs. Do not summarise what the reader has just read. When the point is made, stop (Z).
16. Trust the material and the reader (Z). Do not tell the reader that something is interesting, important or surprising; show the thing. Do not explain what is already plain (S).
17. If a sentence cannot be made plain, the thought behind it is not yet clear (O, Z). Do not paper over it: list it for the author.
18. Break any of these rules sooner than write something awkward, false or imprecise (O).

### Part 2 - Mannerisms to look for

Prose drafted or revised by language models carries recognisable habits. Most are classical figures of rhetoric used on reflex. For each: what it looks like, then what to do.

A. Contrast and reveal

- **Corrective antithesis** ("The answer is about a joint spectrum, not the condition number of one matrix"; "It is not X. It is Y."; "not only ... but also"). The most often cited habit of all. State the positive claim (rule 8). Keep the contrast only where a reader would in fact hold the rejected view.
- **Stacked negations before the point** ("Not a tuning problem. Not a data problem. A specification problem."). Give the point.
- **An invented misconception, then the reveal** ("Ridge regression is often introduced as a numerical repair for collinearity. That description is incomplete."). Explain the thing; drop the staged correction.
- **Answering an objection nobody raised** ("That is not an omission"; "The difference is not a contradiction"). Give the mathematical reason directly.
- **The self-answered question** ("The result? A smaller variance."), and exposition staged as a run of questions ("A nonlinear model raises an additional question: ..."; "Here the question changes"). State the result. A real question that the section then works on may stay.
- **The teased reveal** ("Here is the key point:"; "This is where it gets interesting"; a colon used as a drum roll). Delete the tease.
- **Theatrical scope disclaimers** ("Not a classification of every conceivable infinite-width construction"). State the scope without the flourish.

B. Symmetry and number

- **Threes on reflex**: three adjectives, three examples, three parallel clauses, whatever the number of things there actually is. Keep the items that are true and needed; two or four is fine.
- **Counted symmetry** in titles and sentences ("One spectral filter, two notations"; "Two ICs Answer Two Questions"). Name the subject.
- **Manufactured counts** ("Four facts stand out"; "adds two lessons"; "A transformer adds three things to a head"). State the facts; count only what the reader will need to refer back to by number.
- **Mirror sentences** ("Attention retrieves from the context, and the MLP retrieves from the training corpus"). The symmetry makes a claim sound more categorical than the text supports. Recast without the forced parallel (rule 12).
- **Repeated openings**: consecutive sentences that all begin the same way ("This shows ...", "This means ...", "This implies ..."). Merge or reorder.
- **Chains** ("Noise inflates the estimate, the estimate inflates the weight, the weight inflates the risk") whose links are not real implications. Keep a chain only if each step follows.
- **Sweeps** ("from portfolio construction to risk management"; "from theory to practice") that name two ends with no scale between them. Name the actual scope.
- **Slogans and punchy closers**: a paragraph that ends on a short quotable line ("Structure beats tuning." "The penalty matters." "The criteria disagree."), stacked fragments ("It works. Every time."), a one-sentence paragraph for effect. Fold the content into the paragraph, or cut it.

C. Staging and signposting

- **Announcing importance** ("This distinction matters even when two forecasts have similar IC"; "It is worth noting"; "Importantly", "Crucially", "Notably"). Delete; the calculation that follows makes the case (rule 16).
- **Headings and lead-ins that explain the explanation** ("What the bound says." "Why it holds." "Let us unpack ..."). Name the content, not the act of explaining.
- **Tour-guide transitions** ("Back to finance." "Forecast weights become portfolio weights." "With this in hand, we turn to ..."). Start the next thing.
- **Promises about other chapters** ("The next chapter measures ..."; "The next chapter identifies conditions ..."), on top of opening roadmaps and closing takeaways. Keep a forward reference only where the reader needs it now.
- **Grand compression** ("The argument in one sentence"; "The book's argument fits in one sentence"). Delete the claim; keep the sentence if it is good.
- **Recaps at every level**: a summary sentence closing each paragraph; "In summary", "Overall", "In short"; a box that repeats the paragraph before it; a conclusion that restates the introduction. Keep at most one (rule 15).
- **A list dressed as prose** ("The first ... The second ... The third ...") where the points are not a real enumeration, and bullet lists standing in for an argument. Leave the structure; cut the scaffolding words and list the passage for the author if it needs rewriting as an argument.
- **Results turned into morals** ("The short-window return examples add another discipline ..."; "more computation is not always better"). Keep the result; drop the sermon.

D. Diction

- **One metaphor worked to death** ("What the linear component buys"; "How much GLS buys"), and forced economic imagery ("the information purchased by smoothness"; "the zero atom prices hidden signal"). Say what the quantity is: a rate, a reduction in variance, a bound.
- **Mathematical objects with intentions** (ridge "decides"; an eigendirection "prefers infinite shrinkage"; an estimator that "wants", "struggles", "is happy to"). Describe the behaviour.
- **Consultancy vocabulary and invented labels** ("An Operational Playbook"; "Freeze the geometry"; "Spectrum-First Benign-Overfitting Audit"; any capitalised or hyphenated name coined for an ordinary procedure). Use the plain name.
- **Moralised precision** ("honest constants"; "honest validation"; "Use calibrated language"; "principled", "disciplined"). Name the statistical property meant.
- **Inflated significance** ("pivotal", "transformative", "groundbreaking", "a testament to", "plays a crucial role"). State the contribution and the evidence.
- **Stock vocabulary**: delve, intricate, underscore, showcase, leverage, streamline, landscape, tapestry, realm, nuanced, comprehensive, meticulous, foster, navigate, seamless, crucial; and "robust" outside its statistical sense. Use the plain word. Such lists date quickly: treat this one as a prompt, not a test.
- **"Serves as", "stands as", "acts as", "represents"** where "is" is meant. Write "is".
- **Mood adverbs**: quietly, deeply, fundamentally, remarkably, truly, simply. Delete (rule 5).
- **Synonym rotation** for one object (estimator, procedure, method, approach, scheme). Pick the right word and repeat it (rule 6).
- **Compression**: nouns stacked into a compound coined on the spot ("the shrinkage-intensity budget"), connectives dropped, words that belong together set far apart. Unpack into a clause (rule 10).

E. Padding and false depth

- **Participle tails** ("..., highlighting the importance of ..."; "underscoring its potential"; "reflecting", "ensuring"). End the sentence, or state the causal or mathematical link the text already supports.
- **Vague authority** ("experts agree"; "studies have shown"; "it is well known"). Do not supply a source yourself. If the brief or the chapter names one, use it; otherwise list the sentence for the author.
- **Formula paragraphs**: the generic opening ("In recent years ..."; "In today's rapidly evolving ..."), the "challenges and future prospects" close, "Despite these limitations, the method remains ...". Cut unless they state a concrete problem or result.
- **The repeated caveat** ("It does not bound the error of estimating the coefficients ..." and, shortly after, "It does not bound coefficient-estimation error"). Keep the better one.
- **Performed hedging and candour** ("the reality is more nuanced"; "it is complicated"; "admittedly"; "to be fair") that names no actual uncertainty, and a closing "both views have merit" that settles nothing. Cut, or keep the one hedge that says what is unknown.
- **One point, many wordings**: the same claim restated across consecutive sentences. Keep the best statement.
- **The needless analogy** ("Think of it as ..."; "Imagine ...") where the formula is already plain to this reader. An analogy that teaches stays.

F. Rhythm and layout

- **Uniformity**: every paragraph built to one template (claim, elaboration, short closer); sentences all of one length; a figure of speech in every paragraph. After your edit the prose should be less regular, not more.
- **Layout as emphasis**: bold run-in labels on every list item, lists where a paragraph would argue, boxes, title-case headings, arrows and other ornament, dashes used for punch. Dashes and lists are fine in themselves; the fault is the habit.

### How to work

1. Read the chapter through once before changing anything. Note the three or four mannerisms that recur most: they are this draft's signature, and most of the work is there.
2. Then edit paragraph by paragraph: Part 1 first, Part 2 as a check.
3. Do not trade one mannerism for another. When you remove a figure, the plain statement takes its place.
4. Where two rules pull apart, or a rule pulls against the author's voice, leave the sentence.
5. Compile with the build command in AGENTS.md.
6. Append a section `## Turn 10 - tighten` to `editorial/riskperformancetour/changelog.md`: the word count before and after; the number of changes under each heading A to F; the ten largest changes, each with its location and a few words of before and after, so the author can restore any of them; and the passages you left for the author, with the reason.

## Files you may write

- `chapter_tour_wiley_edited.tex`
- `editorial/riskperformancetour/changelog.md`
- `editorial/riskperformancetour/turns/t10-tighten-gemini.done.md` (required, last - see below)

Lines in these files that end with `% keep` are the author's own words. Leave each of
them exactly as it is, character for character.

Everything else in the repository is read-only for you in this turn, and so is everything
outside it. Do not run `git add`, `git commit`, `git push`, `git stash`, `git checkout` or any
other command that changes git state; read-only git commands (`log`, `diff`, `show`, `blame`)
are fine. The author's script, `turns.py`, commits your turn after checking it. Build only
with the command in AGENTS.md.

## Ending your turn

Your final action is to write `editorial/riskperformancetour/turns/t10-tighten-gemini.done.md`: three to eight lines of plain Markdown saying
what you did, what the next turn needs to know, and any question for the author.
`turns.py` is waiting for that file. Write it last, and only when the work is complete.

<!-- turns: base=c30794d83f9935ec3f3b8873d87d1d01e95ccc39 -->
<!-- turns: guard 96308393de617d442569548ac328e921b7d2152b ../../newcommands.tex -->
<!-- turns: guard fe1387c55feae447fb042d9853c159f1a56e223c ../../bibliography.bib -->