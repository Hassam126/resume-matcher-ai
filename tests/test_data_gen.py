from pathlib import Path  # Helps us build file paths cleanly
import sys  # Lets us tell Python where to look for our source code

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))  # Add the project's src/ folder so we can import matcher

from matcher.data_gen import generate_all  # Import our main generator function


def test_deterministic_output(tmp_path):  # pytest automatically gives us a temporary folder (tmp_path)
    run1_dir = tmp_path / "run1"  # Create path for the first test run's output
    run2_dir = tmp_path / "run2"  # Create path for the second test run's output

    counts1 = generate_all(output_dir=run1_dir, seed=42)  # Run the generator the 1st time with seed 42
    counts2 = generate_all(output_dir=run2_dir, seed=42)  # Run the generator the 2nd time with seed 42

    assert counts1 == (300, 60, 1200)  # Check that run 1 produced exact counts: 300, 60, 1200
    assert counts2 == (300, 60, 1200)  # Check that run 2 produced exact counts: 300, 60, 1200

    for filename in ["candidates.jsonl", "jobs.jsonl", "outcomes.jsonl"]:  # Loop through all 3 output files
        bytes1 = (run1_dir / filename).read_bytes()  # Read raw bytes of the file from run 1
        bytes2 = (run2_dir / filename).read_bytes()  # Read raw bytes of the file from run 2
        assert bytes1 == bytes2, f"{filename} is not byte-identical!"  # Fail the test if even 1 byte is different