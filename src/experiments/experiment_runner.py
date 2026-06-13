from simulator.simulator import Simulator


#-------> EJECUCIÓN DE EXPERIMENTO
def run_experiment(
    algorithms,
    reference_string,
    frames,
    workload_type,
    repetition
):

    simulator = Simulator()

    results = []

    for algorithm in algorithms:

        result = simulator.run(
            algorithm,
            reference_string,
            frames
        )

        result["workload_type"] = workload_type
        result["repetition"] = repetition

        results.append(result)

    return results


#-------> EJECUCIÓN DE TODOS LOS EXPERIMENTOS
def run_all_experiments(
    algorithms,
    workload_generators,
    frame_sizes,
    repetitions,
    sequence_length,
    max_page
):

    all_results = []

    for workload_name, generator in workload_generators.items():

        for repetition in range(1, repetitions + 1):

            sequence = generator(
                sequence_length,
                max_page
            )

            for frames in frame_sizes:

                results = run_experiment(
                    algorithms,
                    sequence,
                    frames,
                    workload_name,
                    repetition
                )

                all_results.extend(results)

    return all_results