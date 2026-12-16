"""Execute the notebook from the project root and refresh all exhibits."""
from pathlib import Path
import os
import nbformat
from nbclient import NotebookClient

if __name__ == "__main__":
    os.chdir(Path(__file__).resolve().parent)
    path = Path("selectivity.ipynb")
    nb = nbformat.read(path, as_version=4)
    nbformat.validate(nb)
    NotebookClient(nb, kernel_name="python3", timeout=180, record_timing=False).execute()
    for cell in nb.cells:
        for out in cell.get("outputs", []):
            if out.output_type == "stream":
                print(out.text.strip())
    nbformat.validate(nb)
    nbformat.write(nb, path)
