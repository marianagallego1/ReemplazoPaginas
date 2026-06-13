import pandas as pd


#-------> CÁLCULO DE PROMEDIO DE FAULTS
def calculate_average_faults(csv_path):

    df = pd.read_csv(csv_path)

    averages = (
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

    return averages


#-------> CÁLCULO DE DESVIACIÓN ESTÁNDAR DE FAULTS
def calculate_standard_deviation(csv_path):

    df = pd.read_csv(csv_path)

    std_deviation = (
        df.groupby(
            [
                "workload_type",
                "frames",
                "algorithm"
            ]
        )["page_faults"]
        .std()
        .reset_index()
    )

    return std_deviation


#-------> CREACIÓN DE TABLA DE RESUMEN
def create_summary_table(csv_path):

    df = pd.read_csv(csv_path)

    summary = (
        df.groupby(
            [
                "workload_type",
                "frames",
                "algorithm"
            ]
        )["page_faults"]
        .agg(
            Mean="mean",
            Std="std"
        )
        .reset_index()
    )

    return summary