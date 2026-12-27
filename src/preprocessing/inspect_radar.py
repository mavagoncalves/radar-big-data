import sys
import subprocess
import tempfile
from pathlib import Path
from matio import load_from_mat

if len(sys.argv) < 2:
    print("Please provide an HDFS file path.")
    sys.exit(1)

hdfs_path = sys.argv[1]

with tempfile.TemporaryDirectory() as folder:
    local_file = Path(folder) / "recording.mat"

    # Retrieve recording from HDFS
    print("Retrieving recording from HDFS...")

    subprocess.run(
        ["hdfs", "dfs", "-get", hdfs_path, str(local_file)],
        check=True
    )

    # Load MATLAB file
    print("Loading radar data...")
    data = load_from_mat(str(local_file))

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