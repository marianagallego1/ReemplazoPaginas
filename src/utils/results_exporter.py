import os

import pandas as pd


#-------> EXPORTACIÓN DE RESULTADOS A ARCHIVO CSV
def export_results_to_csv(
    results,
    output_path
):

    output_dir = os.path.dirname(output_path)

    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    df = pd.DataFrame(results)

    df.to_csv(
        output_path,
        index=False
    )

    print(
        f"\nResults saved to: {output_path}"
    )