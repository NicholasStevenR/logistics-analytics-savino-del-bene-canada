"""
savinodelbene_project2_analytics.py
Cargo Insurance & Claims Analysis
Employer: Savino Del Bene Canada
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"

def main():
    rng = np.random.default_rng(1279)
    months = np.arange(1, 25); xlabels = [f"M{i}" for i in range(1, 25)]
    base_cr = 2.6
    claim_rate = base_cr + rng.normal(0, 0.30, 24)
    claim_rate = np.clip(claim_rate, base_cr-1.0, base_cr+1.8)
    y1_loss = [0.61, 0.56, 0.43, 0.51]; y2_loss = [0.58, 0.53, 0.48, 0.56]
    modes = ["Air", "LCL", "FCL", "Road"]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
    fig.patch.set_facecolor(LGREY); ax1.set_facecolor("white"); ax2.set_facecolor("white")
    ax1.bar(months, claim_rate, color=RED, alpha=0.70, label="Claim Rate (%)")
    ax1.axhline(base_cr, color=SLATE, linestyle="--", linewidth=1, label=f"Base {base_cr}%")
    ax1.set_title("Cargo Claim Rate -- Savino Del Bene Canada", fontsize=10, color=NAVY, fontweight="bold")
    ax1.set_xlabel("Month", fontsize=8); ax1.set_ylabel("Claim Rate (%)", fontsize=8)
    ax1.set_xticks(months[::2]); ax1.set_xticklabels(xlabels[::2], fontsize=7); ax1.legend(fontsize=7)
    pi = np.argmax(claim_rate); ti = np.argmin(claim_rate)
    ax1.annotate(f"Peak M{pi+1}: {claim_rate[pi]:.2f}%", xy=(months[pi], claim_rate[pi]),
        xytext=(months[pi]-4, claim_rate[pi]+0.2), fontsize=7, color=NAVY, arrowprops=dict(arrowstyle="-", color=NAVY))
    ax1.annotate(f"Trough M{ti+1}: {claim_rate[ti]:.2f}%", xy=(months[ti], claim_rate[ti]),
        xytext=(months[ti]+1, claim_rate[ti]-0.28), fontsize=7, color=TEAL, arrowprops=dict(arrowstyle="-", color=TEAL))
    x = np.arange(len(modes)); w = 0.35
    b1 = ax2.bar(x - w/2, y1_loss, w, label="Year 1", color=TEAL, alpha=0.85)
    b2 = ax2.bar(x + w/2, y2_loss, w, label="Year 2", color=NAVY, alpha=0.85)
    ax2.set_title("Loss Ratio by Mode -- Year 1 vs Year 2", fontsize=10, color=NAVY, fontweight="bold")
    ax2.set_xlabel("Transport Mode", fontsize=8); ax2.set_ylabel("Loss Ratio", fontsize=8)
    ax2.set_xticks(x); ax2.set_xticklabels(modes, fontsize=8); ax2.legend(fontsize=7)
    for b in b1: ax2.text(b.get_x()+b.get_width()/2, b.get_height()+0.01, f"{b.get_height():.2f}", ha="center", fontsize=6, color=TEAL)
    for b in b2: ax2.text(b.get_x()+b.get_width()/2, b.get_height()+0.01, f"{b.get_height():.2f}", ha="center", fontsize=6, color=NAVY)
    fig.tight_layout(pad=1.5)
    fig.savefig("savinodelbene_project2_chart.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    print("Saved: savinodelbene_project2_chart.png")

if __name__ == "__main__":
    main()
