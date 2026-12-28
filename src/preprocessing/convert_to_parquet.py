#from pyspark.sql import SparkSession
import gc
import subprocess
import tempfile
from pathlib import Path
import numpy as np
import pandas as pd
from src.util.io_operations import load_speed, Speed, processed_dataset_directory, load_background, raw_speed_dir, raw_dataset_directory

"""
def preprocessing():
    speed = Speed.FAST
    HDFS_URI = "hdfs://127.0.0.1:9000"

    spark = SparkSession.builder.appName("preprocessing").getOrCreate()

    # What and how to preprocess?
"""

def split_complex_columns(df: pd.DataFrame, dtype=np.float32) -> pd.DataFrame:
    """
    Split complex columns into separate real (_i) and imaginary (_q) columns
    because Parquet and Spark do not natively support complex dtypes.
    """
    out_data = {}
    for col in df.columns:
        series = df[col]
        if np.iscomplexobj(series.values):
            out_data[f"{col}_r"] = series.values.real.astype(dtype)
            out_data[f"{col}_i"] = series.values.imag.astype(dtype)
        else:
            out_data[col] = series.values
    return pd.DataFrame(out_data)


def convert_speed_to_parquet( speed: Speed, dtype=np.float32):
    """
    Iterate over all recordings for a given Speed, split complex columns,
    and upload each recording as a Parquet file to HDFS.
    """
    base_out = raw_speed_dir(speed) #Path(hdfs_output_base) / str(speed)

    for i, df in load_speed(speed):
        print(f"Converting recording {i} (shape {df.shape})...")
        df_parquet = split_complex_columns(df, dtype=dtype)

        # Free the original complex DataFrame before writing to disk
        del df
        gc.collect()

        hdfs_out_path = base_out / str(i) / "adc_Data.parquet"

        with tempfile.TemporaryDirectory() as out_dir:
            local_parquet = Path(out_dir) / "adc_Data.parquet"

            print(f"Writing Parquet locally to {local_parquet}...")
            df_parquet.to_parquet(
                local_parquet,
                engine="pyarrow",
                compression="snappy",
                index=False,
            )

            # Free the split DataFrame as soon as it's written to disk
            del df_parquet
            gc.collect()

            subprocess.run(
                ["hdfs", "dfs", "-mkdir", "-p", hdfs_out_path.parent.as_posix()],
                check=True,
            )

            print(f"Uploading to HDFS: {hdfs_out_path}...")
            subprocess.run(
                ["hdfs", "dfs", "-put", "-f", str(local_parquet), hdfs_out_path.as_posix()],
                check=True,
            )
            print(f"Finished recording {i}.\n")

def convert_background():
    dtype = np.float32
    back = load_background()
    df = split_complex_columns(back, dtype=dtype)

    path = raw_dataset_directory() /  "Background" / "adc_Data.parquet"

    with tempfile.TemporaryDirectory() as out_dir:
        local = Path(out_dir) / "recording.parquet"
        df.to_parquet(
            local,
            engine="pyarrow",
            compression="snappy",
            index=False,
        )

        subprocess.run(
            ["hdfs", "dfs", "-mkdir", "-p", path.parent.as_posix()],
            check=True,
        )

        print(f"Uploading to HDFS: {path}...")
        subprocess.run(
            ["hdfs", "dfs", "-put", "-f", str(local), path.as_posix()],
            check=True,
        )
        print("done!")



def convert_all_mat_files():
    # Replace Speed.YOUR_VALUE with an actual member of your Speed enum/class
    convert_background()

    convert_speed_to_parquet(
        speed=Speed.FAST,
        dtype=np.float32,
    )
    convert_speed_to_parquet(
        speed=Speed.SLOW,
        dtype=np.float32,
    )

    convert_speed_to_parquet(
        speed=Speed.SLOWPOCKET,
        dtype=np.float32,
    )
def rename():
    root = raw_dataset_directory()

    for path in root.rglob("recording.parquet"):
        path.rename(path.with_name("adc_Data.parquet"))

if __name__ == "__main__":
    #convert_all_mat_files()
    convert_background()









