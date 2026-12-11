import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt


REPORT_DIR = Path("reports")
PLOT_DIR = REPORT_DIR / "plots"
CSV_FILE = REPORT_DIR / "nominal_data.csv"

PLOT_DIR.mkdir(parents=True, exist_ok=True)


def load_test_data():
    with CSV_FILE.open(newline="") as file:
        rows = list(csv.DictReader(file))

    if not rows:
        raise ValueError("No numerical test data found")

    return {
        key: [float(row[key]) for row in rows]
        for key in rows[0]
    }


def generate_ttc_plot(data):
    fig, ax = plt.subplots(figsize=(9, 5))

    ax.plot(
        data["time_s"],
        data["expected_ttc"],
        color="royalblue",
        linewidth=3,
        label="Expected TTC"
    )

    ax.plot(
        data["time_s"],
        data["actual_ttc"],
        color="darkorange",
        linestyle="--",
        marker="o",
        linewidth=2,
        label="Actual TTC"
    )

    ax.axhline(
        y=2.0,
        color="red",
        linestyle=":",
        label="Demo braking threshold"
    )

    ax.set_title(
        "AEB Nominal Test - Time to Collision"
    )
    ax.set_xlabel("Simulation Time (seconds)")
    ax.set_ylabel("Time to Collision (seconds)")
    ax.grid(alpha=0.3)
    ax.legend()

    fig.tight_layout()
    fig.savefig(
        PLOT_DIR / "ttc_response.png",
        dpi=150
    )
    plt.close(fig)


def generate_brake_plot(data):
    fig, ax = plt.subplots(figsize=(9, 5))

    ax.step(
        data["time_s"],
        data["expected_brake"],
        where="post",
        color="royalblue",
        linewidth=3,
        label="Expected request"
    )

    ax.step(
        data["time_s"],
        data["actual_brake"],
        where="post",
        color="darkorange",
        linestyle="--",
        marker="o",
        linewidth=2,
        label="Actual request"
    )

    ax.set_title(
        "AEB Nominal Test - Braking Request"
    )
    ax.set_xlabel("Simulation Time (seconds)")
    ax.set_ylabel("Controller Output")
    ax.set_yticks(
        [0, 1],
        ["Monitoring", "Brake requested"]
    )
    ax.set_ylim(-0.15, 1.15)
    ax.grid(alpha=0.3)
    ax.legend()

    fig.tight_layout()
    fig.savefig(
        PLOT_DIR / "brake_response.png",
        dpi=150
    )
    plt.close(fig)


def main():
    data = load_test_data()

    generate_ttc_plot(data)
    generate_brake_plot(data)

    print("Successfully generated TTC plot")
    print("Successfully generated braking plot")


if __name__ == "__main__":
    main()
