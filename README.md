# SWARMpy

A Python package for loading and processing CDF files as pandas DataFrames or xarray Datasets.

## Features
- Supports .CDF files
- Converts data to pandas or xarray formats

## Installation
### From Github repo
```bash
git clone https://github.com/bbrawar/SWARMpy.git
cd SWARMpy
pip install .
```
### Using pip
```bash
pip install SWARMpy
```

## Usage
### In IDE
```python
from SWARMpy import load_cdf_file

data = load_cdf_file("example.CDF", output_type="xarray")
print(data)
```
<!---
### Command-Line
```bash
load_cdf example.CDF --output_type pandas
```
--->


## Imported repositories

These repositories were imported with their full git history into `imported/<name>/`, as a first step towards one package. Their code is unchanged and not yet wired into this package. The original repositories still exist and were not changed or archived.

| Folder | Source repository | Imported at |
| --- | --- | --- |
| [imported/SWARM](imported/SWARM) | [bbrawar/SWARM](https://github.com/bbrawar/SWARM) | `b29d8d99` |

The previous `main` is kept on the `old` branch.
