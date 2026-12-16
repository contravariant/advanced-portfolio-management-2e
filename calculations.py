#!/usr/bin/env python3
"""Reproducible analytical calibrations and empirical moment reconciliations
for the synthesis survey in `syntesis_carbon.tex`.

Separates:
1. Reconciled summary-statistic calculations from reported Swordfish/corpus tables.
2. Exact analytical evaluations of the theoretical propositions.
"""

import json
import math
import os
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", "/tmp/mpl_cache_synthesis_carbon")
os.makedirs("/tmp/mpl_cache_synthesis_carbon", exist_ok=True)

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.size": 9.5,
    "axes.titlesize": 10.2,
    "axes.labelsize": 9.3,
    "legend.fontsize": 8.0,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def reconcile_swordfish():
    a, b, r = 0.435, 0.440, 0.016
    ab = a * b
    resid_scale = math.sqrt((1.0 - a**2) * (1.0 - b**2))
    delta = r - ab
    q = delta / resid_scale
    tau = r / ab
    se_tau_score = (1.0 / math.sqrt(8692)) / ab
    q_zero = -ab / resid_scale

    # Score-error moments consistency check (kpi-alpha-synthesis sec. 2.4)
    v_D, c_D = 0.834, -0.745
    a_from_moments = (1.0 + c_D) / math.sqrt(1.0 + v_D + 2.0 * c_D)

    # Two-variable standardized post-print regression y_hat = beta_o * o + beta_x * x
    slope_resid = delta / (1.0 - a**2)
    beta_x = slope_resid
    beta_o = b - a * slope_resid
    r2_o_only = b**2
    r2_gain = (delta**2) / (1.0 - a**2)
    r2_joint = r2_o_only + r2_gain
    corr_joint = math.sqrt(r2_joint)

    # KPI-level cells with rough s.e.(tau) from forecast-protocol-focus.tex Table 1
    cells = [
        ("Current Revenue", 0.473, 0.087, 0.005, 0.27),
        ("Current Diluted EPS", 0.309, 0.142, 0.011, 0.25),
        ("Current EBITDA", 0.433, 0.133, 0.011, 0.19),
        ("Next Revenue", 0.351, 0.113, -0.005, 0.28),
        ("Next Diluted EPS", 0.373, 0.166, 0.010, 0.18),
        ("Next EBITDA", 0.295, 0.161, 0.009, 0.24),
    ]
    kpi_rows = []
    for label, a_k, b_k, r_k, se_tau_reported in cells:
        prod_k = a_k * b_k
        delta_k = r_k - prod_k
        scale_k = math.sqrt((1.0 - a_k**2) * (1.0 - b_k**2))
        q_k = delta_k / scale_k
        tau_k = r_k / prod_k
        kpi_rows.append({
            "cell": label,
            "corr_FS": a_k,
            "corr_SY": b_k,
            "corr_FY": r_k,
            "product": round(prod_k, 4),
            "delta": round(delta_k, 4),
            "q_exact": round(q_k, 4),
            "tau": round(tau_k, 4),
            "se_tau_rough": se_tau_reported,
        })

    pooled_a, pooled_b, pooled_r = 0.38, 0.13, 0.008
    pooled_prod = pooled_a * pooled_b
    pooled_delta_exact = pooled_r - pooled_prod
    pooled_q_exact = pooled_delta_exact / math.sqrt((1.0 - pooled_a**2) * (1.0 - pooled_b**2))

    return {
        "score_level": {
            "a": a,
            "b": b,
            "r": r,
            "ab": round(ab, 4),
            "resid_scale": round(resid_scale, 4),
            "delta": round(delta, 4),
            "q": round(q, 4),
            "tau": round(tau, 4),
            "se_tau_rough": round(se_tau_score, 4),
            "q_zero_threshold": round(q_zero, 4),
            "a_from_vD_cD": round(a_from_moments, 4),
            "post_print_beta_o": round(beta_o, 4),
            "post_print_beta_x": round(beta_x, 4),
            "r2_o_only": round(r2_o_only, 4),
            "r2_gain": round(r2_gain, 4),
            "r2_joint": round(r2_joint, 4),
            "corr_joint": round(corr_joint, 4),
        },
        "pooled_kpi_check": {
            "a": pooled_a,
            "b": pooled_b,
            "r": pooled_r,
            "ab": round(pooled_prod, 4),
            "delta_from_printed_inputs": round(pooled_delta_exact, 4),
            "printed_delta_in_source": -0.037,
            "q_from_printed_inputs": round(pooled_q_exact, 4),
            "tau": round(pooled_r / pooled_prod, 4),
            "se_tau_rough": 0.22,
        },
        "kpi_cells": kpi_rows,
    }


def make_figure_whisper_and_drift():
    """Figure 1: Proposition 3.1 — Transfer Ratio & Flow-Contaminated Drift Controls."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0))

    omega = np.linspace(0.02, 0.95, 300)
    alpha_w = 1.0
    gammas = [0.04, 0.12, 0.25, 0.50]
    colors = ["#1b365d", "#2c6b9e", "#4895ef", "#d97706"]
    styles = ["-", "--", "-.", ":"]

    for g, col, ls in zip(gammas, colors, styles):
        tau_curve = g / (alpha_w * omega + g * (1.0 - omega))
        ax1.plot(omega, tau_curve, color=col, linestyle=ls, linewidth=1.9,
                 label=rf"$\gamma_N/\alpha_W = {g:.2f}$")

    ax1.axhline(
        0.0836,
        color="#991b1b",
        linestyle=":",
        linewidth=1.2,
        label=r"Swordfish score ($\tau = 0.084$)",
    )
    ax1.annotate(
        "Passive share rise\n(lower pre-print $\\omega$)",
        xy=(0.50, 0.12 / (0.50 + 0.12 * 0.50)),
        xytext=(0.65, 0.42),
        arrowprops=dict(arrowstyle="->", color="#334155", lw=1.1),
        fontsize=8.0,
        color="#334155",
    )
    ax1.set_xlabel(r"Priced whisper variance share $\omega = \sigma_W^2 / \sigma_S^2$")
    ax1.set_ylabel(r"Transfer ratio $\tau = \rho_{FY} / (\rho_{FS}\rho_{SY})$")
    ax1.set_title("(a) Transfer Ratio Across Priced-Whisper Regimes")
    ax1.set_ylim(0, 1.03)
    ax1.legend(loc="upper right", frameon=False)
    ax1.grid(alpha=0.22, linestyle="--")

    # Panel B: Exact Proposition 3.1 Part 1 with consistent valuation slope eta_N
    # Delta p_pre = eta_N * W + Z_flow, Y = eta_N * N - (1 - phi_u)*Z_flow + eps_Y, F = W.
    # kappa_flow = sigma_flow^2 / (eta_N^2 * sigma_W^2), rel = 1 / (1 + kappa_flow).
    kappa_flow = np.linspace(0.0, 6.0, 300)
    eta_N = 1.0
    sigma_W2 = 0.25
    sigma_N2 = 0.75
    sigma_eps2 = 2.765625  # Anderson baseline where b = 0.40, a = 0.50, q = -0.2520

    drift_samples = {}
    for phi_u, col, ls, lbl in [
        (1.00, "#1b365d", "-", r"Non-reverting at print ($\phi_u = 1.0$)"),
        (0.80, "#2c6b9e", "--", r"Persistent flow ($\phi_u = 0.8$)"),
        (0.50, "#d97706", "-.", r"Half-reverting at print ($\phi_u = 0.5$)"),
    ]:
        rel = 1.0 / (1.0 + kappa_flow)
        var_F_res = (1.0 - rel) * sigma_W2 + 1e-14
        var_S_res = sigma_N2 + var_F_res
        cov_FS_res = var_F_res
        cov_FY_res = (1.0 - phi_u) * eta_N * var_F_res
        cov_SY_res = eta_N * sigma_N2 + cov_FY_res
        var_Y_res = (eta_N**2) * sigma_N2 + sigma_eps2 + ((1.0 - phi_u) ** 2) * (eta_N**2) * var_F_res

        a_res = cov_FS_res / np.sqrt(var_F_res * var_S_res)
        b_res = cov_SY_res / np.sqrt(var_S_res * var_Y_res)
        r_res = cov_FY_res / np.sqrt(var_F_res * var_Y_res)
        q_res = (r_res - a_res * b_res) / np.sqrt(np.maximum(1e-14, (1.0 - a_res**2) * (1.0 - b_res**2)))
        q_res[0] = 0.0
        ax2.plot(kappa_flow, q_res, color=col, linestyle=ls, linewidth=1.9, label=lbl)
        # Store kappa_flow = 1 and 3 values
        idx1 = int(np.argmin(np.abs(kappa_flow - 1.0)))
        idx3 = int(np.argmin(np.abs(kappa_flow - 3.0)))
        drift_samples[f"phi_{phi_u:.1f}"] = {
            "q_at_ratio_1": round(float(q_res[idx1]), 4),
            "q_at_ratio_3": round(float(q_res[idx3]), 4),
        }

    ax2.axhline(-0.2520, color="#64748b", linestyle=":", linewidth=1.1,
                label="Uncontrolled baseline $q_\\perp = -0.252$")
    ax2.set_xlabel(r"Pre-print flow-to-whisper variance ratio $\sigma_{\mathrm{flow}}^2 / (\eta_N^2\sigma_W^2)$")
    ax2.set_ylabel(r"Drift-controlled partial correlation $q_{\perp \mid \Delta p_{\mathrm{pre}}}$")
    ax2.set_title("(b) Flow Contamination of Pre-Print Drift Controls")
    ax2.set_ylim(-0.28, 0.045)
    ax2.legend(
        loc="upper right",
        frameon=True,
        facecolor="white",
        edgecolor="none",
        framealpha=0.90,
    )
    ax2.grid(alpha=0.22, linestyle="--")

    fig.tight_layout()
    fig.savefig(FIG_DIR / "whisper_transfer_regimes.pdf", bbox_inches="tight")
    plt.close(fig)
    return drift_samples


def make_figure_horizon_and_realization():
    """Figure 2: Horizon Variance / Impact Attenuation & Exact Survival-Adjusted NPV."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0))

    # Panel A: Both curves defined over the exact same forward horizon / half-life n (quarters)
    quarters = np.arange(1, 21)
    sigma_v2 = 0.06**2          # 6% per quarter permanent fundamental sd
    lambda_sigma_u2 = 0.10**2   # 10% stationary flow-pressure sd
    phi_u = 0.75
    var_fund = quarters * sigma_v2
    var_flow = 2.0 * lambda_sigma_u2 * (1.0 - phi_u**quarters)
    fund_var_share = var_fund / (var_fund + var_flow)
    flow_var_share = var_flow / (var_fund + var_flow)

    # Garleanu-Pedersen aim-weight retention factor m(n) for signal with half-life n quarters
    # phi_k = ln(2) / n (per quarter), cost-to-risk time scale sqrt(Lambda_exec / (gamma * sigma^2)) = 4 quarters
    tau_cost = 4.0
    phi_n = np.log(2.0) / quarters
    gp_retention = 1.0 / (1.0 + phi_n * tau_cost)

    ax1.plot(quarters, fund_var_share, color="#1b365d", linewidth=2.0, marker="o", markersize=3.5,
             label=r"Fundamental share of $n$-qtr return variance")
    ax1.plot(quarters, flow_var_share, color="#64748b", linewidth=1.6, linestyle=":",
             label=r"Flow/positioning variance share ($\phi_u = 0.75$)")
    ax1.plot(quarters, gp_retention, color="#d97706", linewidth=2.0, linestyle="--", marker="s", markersize=3.3,
             label=r"Impact-adjusted aim retention $[1 + \phi_k/\tilde{a}]^{-1}$")
    ax1.set_xlabel("Holding horizon / signal half-life $n$ (quarters)")
    ax1.set_ylabel("Share / weight retention in $[0, 1]$")
    ax1.set_title("(a) Return Variance Share & Impact Retention by Horizon")
    ax1.set_ylim(0, 1.03)
    ax1.set_xlim(1, 20)
    ax1.legend(loc="center right", frameon=False)
    ax1.grid(alpha=0.22, linestyle="--")

    # Panel B: Exact discounted cumulative excess return Pi_surv (% of initial capital P_0)
    # under random funding-termination stopping time tau ~ Exp(nu) with proportional exit cost l_exit * P_tau:
    # Pi_surv = ((q + kappa_g) / (q + kappa_g + nu)) * Upsilon_0
    #           - l_exit * (nu / (nu + q)) * (1 + (kappa_g / (q + kappa_g + nu)) * Upsilon_0)
    kappa_g = np.linspace(0.0, 1.0, 400)
    delta0 = 0.20
    upsilon0 = delta0 / (1.0 - delta0)  # 0.25 (+25% upside to fair value)
    q_pay = 0.04
    l_exit = 0.05

    survival_summary = {}
    for nu, col, ls, lbl in [
        (0.05, "#1b365d", "-", r"Durable capital ($\nu = 0.05\text{ yr}^{-1}$, 20-yr mean)"),
        (0.20, "#2c6b9e", "--", r"Institutional fund ($\nu = 0.20\text{ yr}^{-1}$, 5-yr mean)"),
        (0.50, "#991b1b", "-.", r"Tight pod limit ($\nu = 0.50\text{ yr}^{-1}$, 2-yr mean)"),
    ]:
        gross_capture = ((q_pay + kappa_g) / (q_pay + kappa_g + nu)) * upsilon0
        disc_exit_loss = l_exit * (nu / (nu + q_pay)) * (
            1.0 + (kappa_g / (q_pay + kappa_g + nu)) * upsilon0
        )
        pi_surv = gross_capture - disc_exit_loss
        ax2.plot(kappa_g, 100.0 * pi_surv, color=col, linestyle=ls, linewidth=1.9, label=lbl)

        def pi_at(kg: float) -> float:
            gc = ((q_pay + kg) / (q_pay + kg + nu)) * upsilon0
            el = l_exit * (nu / (nu + q_pay)) * (1.0 + (kg / (q_pay + kg + nu)) * upsilon0)
            return gc - el

        # Exact closed-form root where Pi_surv = 0 (if pi_at(0) < 0 < pi_at(1))
        zero_cross = None
        if pi_at(0.0) < 0.0 < pi_at(1.0):
            denom = upsilon0 - l_exit * (nu / (nu + q_pay)) * (1.0 + upsilon0)
            zero_cross = round((l_exit * nu - q_pay * upsilon0) / denom, 3)
        survival_summary[f"nu_{nu:.2f}"] = {
            "pi_at_kappa_0_pct": round(100.0 * pi_at(0.0), 2),
            "pi_at_kappa_025_pct": round(100.0 * pi_at(0.25), 2),
            "pi_at_kappa_100_pct": round(100.0 * pi_at(1.0), 2),
            "zero_crossing_kappa_g": zero_cross,
        }

    ax2.axhline(0.0, color="#64748b", linestyle=":", linewidth=1.0)
    ax2.set_xlabel(r"Annualized discount-closure rate $\kappa_g$ ($\mathrm{yr}^{-1}$)")
    ax2.set_ylabel(r"Expected discounted excess return $\Pi_{\mathrm{surv}}$ (%)")
    ax2.set_title(r"(b) Lifetime Excess Return Under Funding Hazard ($\delta_0 = 20\%, q = 4\%$)")
    ax2.legend(loc="lower right", frameon=False)
    ax2.grid(alpha=0.22, linestyle="--")

    fig.tight_layout()
    fig.savefig(FIG_DIR / "horizon_realization_dynamics.pdf", bbox_inches="tight")
    plt.close(fig)

    return {
        "panel_a_shares": {
            "flow_share_q1": round(float(flow_var_share[0]), 4),
            "flow_share_q2": round(float(flow_var_share[1]), 4),
            "flow_share_q12": round(float(flow_var_share[11]), 4),
            "flow_share_q20": round(float(flow_var_share[19]), 4),
            "gp_retention_q1": round(float(gp_retention[0]), 4),
            "gp_retention_q20": round(float(gp_retention[19]), 4),
        },
        "panel_b_survival": survival_summary,
    }


def compute_additional_calibrations():
    p_true, p_mkt, acc = 0.65, 0.50, 0.75
    pay_hi, pay_lo = 120.0, 80.0
    v_analyst = p_true * pay_hi + (1.0 - p_true) * pay_lo
    p0 = p_mkt * pay_hi + (1.0 - p_mkt) * pay_lo
    p_after_pos = 0.75 * pay_hi + 0.25 * pay_lo
    p_after_neg = 0.25 * pay_hi + 0.75 * pay_lo
    prob_pos_analyst = p_true * acc + (1.0 - p_true) * (1.0 - acc)
    e_p1_analyst = prob_pos_analyst * p_after_pos + (1.0 - prob_pos_analyst) * p_after_neg

    chi = 2.97
    pt_68 = 1.0 / (1.0 + 0.68 * chi)
    pt_59 = 1.0 / (1.0 + 0.59 * chi)
    pt_45 = 1.0 / (1.0 + 0.45 * chi)

    w_pub_bayes = 1.0 / (1.0 + 2.0)
    w_pub_bc = 1.0 / (1.0 + 2.0 * (1.0 - 0.85))

    return {
        "permit_example": {
            "p0": p0,
            "v_analyst": v_analyst,
            "full_gap": round(v_analyst - p0, 2),
            "expected_3m_price": round(e_p1_analyst, 2),
            "captured_3m_gain": round(e_p1_analyst - p0, 2),
            "remaining_wedge": round(v_analyst - e_p1_analyst, 2),
        },
        "haddad_passthrough": {
            "chi": chi,
            "passthrough_active_68pct": round(pt_68, 4),
            "passthrough_active_59pct": round(pt_59, 4),
            "passthrough_active_45pct": round(pt_45, 4),
        },
        "morris_shin_weights": {
            "bayesian_public_weight": round(w_pub_bayes, 4),
            "beauty_contest_public_weight_r085": round(w_pub_bc, 4),
        },
    }


def main():
    drift_samples = make_figure_whisper_and_drift()
    horizon_summary = make_figure_horizon_and_realization()
    results = {
        "swordfish_reconciliation": reconcile_swordfish(),
        "drift_control_samples": drift_samples,
        "horizon_and_survival_samples": horizon_summary,
        "analytical_calibrations": compute_additional_calibrations(),
    }
    out_path = ROOT / "numerical_results.json"
    out_path.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
