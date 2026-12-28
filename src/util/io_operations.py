import subprocess
import tempfile
import os
import psutil
from pathlib import Path
from matio import load_from_mat
from enum import Enum
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent # parent calls: util, src, radar-big-data
FILENAME = "adc_Data.mat"
PART_ONE= "_part1"
MAT_DICT_KEY = "adc_DataTable"

load_dotenv(PROJECT_ROOT / ".env")

USER = os.environ.get("HDFS_USER")
if not USER:
    raise RuntimeError("No User name configured")

class Speed(str, Enum):
    FAST = "Fast"
    SLOW = "Slow"
    SLOWPOCKET = "SlowPocket"

def print_memory_usage(label: str = ""):
    process = psutil.Process(os.getpid())
    mem_mb = process.memory_info().rss / (1024 ** 2)
    print(f"[Memory{' - ' + label if label else ''}] {mem_mb:.2f} MB")

def raw_dataset_directory(user: str = USER) -> Path:
    return Path("/user") / user / "radar" / "raw"

def processed_dataset_directory(user: str = USER) -> Path:
    return Path("/user") / user / "radar" / "processed"

def results_dataset_directory(user: str = USER) -> Path:
    return Path("/user") / user / "radar" / "results"

def raw_speed_dir(speed: Speed) -> Path:
    return raw_dataset_directory() / Path(f"{speed.value}{PART_ONE}")



def processed_speed_dir(speed: Speed) -> Path:
    return processed_dataset_directory() / Path(f"{speed.value}{PART_ONE}")

def results_speed_dir(speed: Speed) -> Path:
    return results_dataset_directory() / Path(f"{speed.value}{PART_ONE}")

def load_speed(speed: Speed):
    speed_directory = raw_speed_dir(speed)


    for i in range(1, 20):
        print_memory_usage(f"before loading {i}")
        matlab_file_path = speed_directory / str(i) / FILENAME
        try:
            yield i, load_from_hdfs(matlab_file_path)
        except subprocess.CalledProcessError:
            print(f"Skipping missing file: {matlab_file_path}")
        print_memory_usage(f"after loading {i}")

def load_background():
    path = raw_dataset_directory() / "Background" / FILENAME
    return load_from_hdfs(path)
def load_from_hdfs(hdfs_path: Path):
    """Download a .mat file from HDFS to a temp directory and load it."""
    with tempfile.TemporaryDirectory() as folder:
        local_file = Path(folder) / "recording.mat"
        # Retrieve recording from HDFS
        print("Retrieving recording from HDFS...")
        subprocess.run(
            ["hdfs", "dfs", "-get", hdfs_path.as_posix(), str(local_file)],
            check=True
        )

        # Load MATLAB file
        print("Loading radar data...\n")
        return load_from_mat(str(local_file))[MAT_DICT_KEY]

def inspecto(speed: Speed, num: int):
    directory = raw_speed_dir(speed) / str(num) / FILENAME

    data = load_from_hdfs(directory)
    print(type(data))
    #idk = data["adc_DataTable"]
    #print(type(idk))

    inspect(data)

def inspect(data):
    # Inspect radar data
    print("\n--- Radar Data Information ---\n")

    for name, value in data.items():
        if name.startswith("__"):
            continue

        print(f"Variable: {name}")
        print(f"Data type: {type(value).__name__}")

        if hasattr(value, "shape"):
            print(f"Dimensions: {value.shape}")

        if hasattr(value, "columns"):
            print(f"Columns: {list(value.columns)}")
            print("\nFirst five rows:")
            print(value.head())

        print("-" * 40)

    print("Inspection completed.")

def inspect_speed(speed: Speed):

    for i, data in load_speed(speed):
        print(f"\n=== Recording {i} ===")
        inspect(data)


if __name__ == "__main__":
    #inspect_speed(Speed.FAST)
    inspecto(Speed.BACKGROUND, 1)