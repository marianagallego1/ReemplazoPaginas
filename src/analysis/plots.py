import pandas as pd
import matplotlib.pyplot as plt
import os


#-------> GRÁFICA DE COMPARACIÓN DE ALGORITMOS
def plot_algorithm_comparison(
    csv_path,
    workload_type,
    frames
):

    df = pd.read_csv(csv_path)

    summary = (
        df.groupby(
            [
                "workload_type",
                "frames",
                "algorithm"
            ]
        )["page_faults"]
        .mean()
        .reset_index()
    )

    filtered = summary[
        (summary["workload_type"] == workload_type)
        &
        (summary["frames"] == frames)
    ]

    plt.figure(figsize=(8, 5))

    plt.bar(
        filtered["algorithm"],
        filtered["page_faults"]
    )

    plt.title(
        f"{workload_type} - {frames} Frames"
    )

    plt.xlabel("Algorithm")

    plt.ylabel("Average Page Faults")

    plt.tight_layout()

    os.makedirs(
        "results/plots",
        exist_ok=True
    )

    filename = (
        f"results/plots/"
        f"{workload_type.lower()}_"
        f"{frames}_frames_bar.png"
    )

    plt.savefig(filename)

    print(
        f"Plot saved: {filename}"
    )

    plt.close()


#-------> GRÁFICA DE FRAMES VS FAULTS
def plot_frames_vs_faults(
    csv_path,
    workload_type
):

    df = pd.read_csv(csv_path)

    summary = (
        df.groupby(
            [
                "workload_type",
                "frames",
                "algorithm"
            ]
        )["page_faults"]
        .mean()
        .reset_index()
    )

    filtered = summary[
        summary["workload_type"] == workload_type
    ]

    plt.figure(figsize=(8, 5))

    algorithms = filtered["algorithm"].unique()

    for algorithm in algorithms:

        data = filtered[
            filtered["algorithm"] == algorithm
        ]

        plt.plot(
            data["frames"],
            data["page_faults"],
            marker="o",
            label=algorithm
        )

    plt.title(
        f"{workload_type} Workload"
    )

    plt.xlabel("Frames")

    plt.ylabel("Average Page Faults")

    plt.legend()

    plt.tight_layout()

    os.makedirs(
        "results/plots",
        exist_ok=True
    )

    filename = (
        f"results/plots/"
        f"{workload_type.lower()}_line_plot.png"
    )

    plt.savefig(filename)

    print(
        f"Plot saved: {filename}"
    )

    plt.close()


#-------> GRÁFICA DE BOXPLOT
def plot_boxplot(
    csv_path,
    workload_type,
    frames
):

    df = pd.read_csv(csv_path)

    filtered = df[
        (df["workload_type"] == workload_type)
        &
        (df["frames"] == frames)
    ]

    plt.figure(figsize=(8, 5))

    filtered.boxplot(
        column="page_faults",
        by="algorithm"
    )

    plt.title(
        f"{workload_type} - {frames} Frames"
    )

    plt.suptitle("")

    plt.xlabel("Algorithm")

    plt.ylabel("Page Faults")

    plt.tight_layout()

    os.makedirs(
        "results/plots",
        exist_ok=True
    )

    filename = (
        f"results/plots/"
        f"{workload_type.lower()}_"
        f"{frames}_frames_boxplot.png"
    )

    plt.savefig(filename)

    print(
        f"Plot saved: {filename}"
    )

    plt.close()


#-------> GENERACIÓN DE TODAS LAS GRÁFICAS
def generate_all_plots(
    csv_path,
    workload_types=None,
    bar_frames=10
):

    if workload_types is None:
        workload_types = [
            "Random",
            "Temporal",
            "Spatial",
            "Mixed"
        ]

    os.makedirs(
        "results/plots",
        exist_ok=True
    )

    for workload_type in workload_types:
        plot_frames_vs_faults(
            csv_path,
            workload_type
        )

        plot_algorithm_comparison(
            csv_path,
            workload_type,
            bar_frames
        )

        plot_boxplot(
            csv_path,
            workload_type,
            bar_frames
        )

    print(
        "\nAll plots saved to results/plots/"
    )