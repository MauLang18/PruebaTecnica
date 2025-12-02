import numpy as np
import pandas as pd
import psycopg2
from psycopg2.extras import RealDictCursor

DB_CONFIG = {
    "host":"pgadmin.visualcon.@property"
    "port":"5432"
    "dbname":"dataanlisis1"
    "user":"testanalistadatos"
    "password":"eediedhi132ef44eaHSAIED23idhss"
}

def get_connection():
    conn = psycopg2.connect(
        host=DB_CONFIG["host"],
        port=DB_CONFIG["port"],
        dbname=DB_CONFIG["dbname"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
        cursor_factory=RealDictCursor,
    )
    return conn

def fetch_object_totals():
    conn = get_connection()
    try:
        df = pd.read_sql("SELECT o.name as object_name, SUM(loml.quantity) AS total_quantity, MAX(loml.quantity) AS max_quantity FROM public.laboratoty_objectmaximumlimit as loml JOIN public.laboratory_object AS o ON loml.object = o.id GROUP BY o.id, o.name HAVING MAX(loml.quantity) >= 1 ORDER BY total_quantity DESC;", conn)
    finally:
        conn.close()
    return df[["object_name", "total_quantity"]]
        

def load_dataconfig(dataconfig_path: str, csv_objects_path: str) -> pd.DataFrame:
    df = pd.read_csv(dataconfig_path)
    expected_columns = {"name", "dataconfig"}
    missing = expected_columns - set(df.columns)
    if missing:
        raise ValueError()

    df_objects = pd.read_csv(csv_objects_path)

    if "name" not in df_objects.columns or "id" not in df_objects.columns:
        raise ValueError()

    df_objects = df_objects.rename(columns={"name": "object_name"})

    id_to_name = (
        df_objects.set_index("id")["object_name"].to_dict()
    )

    resolved_structures = []
    numpy_grids = []

    for _, row in df.iterrows():
        raw_dataconfig = row["dataconfig"]

        parsed_structure = parse_dataconfig(raw_dataconfig)

        resolved_structure = replace_ids_with_names(parsed_structure, id_to_name)
        resolved_structures.append(resolved_structure)

        numpy_grid = build_numpy_grid_if_rectangular(resolved_structures)
        numpy_grids.append(numpy_grid)

    result_df = df.copy()
    result_df["resolved_structure"] = resolved_structures
    result_df["numpy_grid"] = numpy_grids

if __name__ == '__main__':
    dataconfig_csv = '/home/mlang/prueba/test_analista_de_datos/'
    object
