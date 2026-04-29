"""
savinodelbene_project1_analytics.py
Shipment Volume & On-Time Delivery Analysis
Employer: Savino Del Bene Canada
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"

def main():
    rng = np.random.default_rng(1278)
    months = np.arange(1, 25); xlabels = [f"M{i}" for i in range(1, 25)]
    base_vol = 365; slope = 2.9
    volume = base_vol + slope * (months - 1) + rng.normal(0, 13, 24)
    volume = np.clip(volume, base_vol-25, base_vol+120).astype(int)
    base_otd = 94.2
    otd = base_otd + rng.normal(0, 0.57, 24)
    otd = np.clip(otd, base_otd-3.0, base_otd+3.0)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
    fig.patch.set_facecolor(LGREY); ax1.set_facecolor("white"); ax2.set_facecolor("white")
    ax1.bar(months, volume, color=TEAL, alpha=0.80, label="Shipment Volume")
    trend_line = base_vol + slope * (months - 1)
    ax1.plot(months, trend_line, color=NAVY, linewidth=1.5, linestyle="--", label="Trend")
    ax1.set_title("Shipment Volume Growth -- Savino Del Bene Canada", fontsize=10, color=NAVY, fontweight="bold")
    ax1.set_xlabel("Month", fontsize=8); ax1.set_ylabel("Shipments", fontsize=8)
    ax1.set_xticks(months[::2]); ax1.set_xticklabels(xlabels[::2], fontsize=7); ax1.legend(fontsize=7)
    pv = np.argmax(volume)
    ax1.annotate(f"Peak M{pv+1}: {volume[pv]}", xy=(months[pv], volume[pv]),
        xytext=(months[pv]-4, volume[pv]+12), fontsize=7, color=RED, arrowprops=dict(arrowstyle="-", color=RED))
    ax2.plot(months, otd, color=AMBER, linewidth=2, marker="o", markersize=3, label="OTD Rate (%)")
    ax2.axhline(base_otd, color=SLATE, linestyle="--", linewidth=1, label=f"Base {base_otd}%")
    ax2.set_title("On-Time Delivery Rate -- 24 Months", fontsize=10, color=NAVY, fontweight="bold")
    ax2.set_xlabel("Month", fontsize=8); ax2.set_ylabel("OTD Rate (%)", fontsize=8)
    ax2.set_xticks(months[::2]); ax2.set_xticklabels(xlabels[::2], fontsize=7); ax2.legend(fontsize=7)
    op = np.argmax(otd); od = np.argmin(otd)
    ax2.annotate(f"Peak M{op+1}: {otd[op]:.2f}%", xy=(months[op], otd[op]),
        xytext=(months[op]+1, otd[op]+0.3), fontsize=7, color=TEAL, arrowprops=dict(arrowstyle="-", color=TEAL))
    ax2.annotate(f"Dip M{od+1}: {otd[od]:.2f}%", xy=(months[od], otd[od]),
        xytext=(months[od]+1, otd[od]-0.4), fontsize=7, color=RED, arrowprops=dict(arrowstyle="-", color=RED))
    fig.tight_layout(pad=1.5)
    fig.savefig("savinodelbene_project1_chart.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    print("Saved: savinodelbene_project1_chart.png")

if __name__ == "__main__":
    main()
