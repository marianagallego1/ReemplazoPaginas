from algorithms.fifo import fifo
from algorithms.lru import lru
from algorithms.clock import clock
from algorithms.opt import opt

from utils.results_exporter import export_results_to_csv
from generators.workload_generator import (
    generate_random_sequence,
    generate_temporal_locality_sequence,
    generate_spatial_locality_sequence,
    generate_mixed_sequence
)
from experiments.experiment_runner import run_all_experiments
from analysis.statistical_analysis import create_summary_table
from analysis.plots import generate_all_plots


RESULTS_CSV = "data/output/results.csv"
SUMMARY_CSV = "data/output/summary.csv"


#-------> EJECUCIÓN DEL PROYECTO
def run_project():

    algorithms = [
        fifo,
        lru,
        clock,
        opt
    ]

    workload_generators = {
        "Random": generate_random_sequence,
        "Temporal": generate_temporal_locality_sequence,
        "Spatial": generate_spatial_locality_sequence,
        "Mixed": generate_mixed_sequence,
    }

    frame_sizes = [3, 5, 7, 10]

    results = run_all_experiments(
        algorithms=algorithms,
        workload_generators=workload_generators,
        frame_sizes=frame_sizes,
        repetitions=30,
        sequence_length=100,
        max_page=20
    )

    export_results_to_csv(
        results,
        RESULTS_CSV
    )

    summary = create_summary_table(RESULTS_CSV)

    summary.to_csv(
        SUMMARY_CSV,
        index=False
    )

    print(f"Summary saved to {SUMMARY_CSV}")

    generate_all_plots(
        RESULTS_CSV,
        workload_types=list(workload_generators.keys()),
        bar_frames=10
    )


def main():

    print("Running experiments...")

    run_project()

    print("\nProject completed successfully.")


if __name__ == "__main__":
    main()
