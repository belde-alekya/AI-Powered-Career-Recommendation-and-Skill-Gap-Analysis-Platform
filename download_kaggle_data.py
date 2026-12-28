"""Download the Kaggle dataset. Requires Kaggle API credentials."""
import subprocess, sys
from pathlib import Path
root = Path(__file__).resolve().parents[1]
target = root / 'data' / 'raw'
target.mkdir(parents=True, exist_ok=True)
cmd = [sys.executable, '-m', 'kaggle', 'datasets', 'download', '-d',
       'bohdandanoi/data-analyst-skills-evolution-2022-2026', '-p', str(target), '--unzip', '-o']
print('Downloading Kaggle dataset to', target)
subprocess.run(cmd, check=True)
print('Download complete. CSV files:', [p.name for p in target.glob('*.csv')])
