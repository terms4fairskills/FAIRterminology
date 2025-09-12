# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "click",
#     "pandas",
# ]
# ///

from pathlib import Path

import click
import pandas as pd

HERE = Path(__file__).parent.resolve()
CLASSES_PATH = HERE.joinpath("t4fs.tsv")
CLASSES_URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vRe9zJ351ztTeGizKLvbwANVJJhSFwsgBtMNKtDe719wlunilWM_tXhpgOUEUW1EVLdbaRhWlJa2QNR/pub?gid=1212939068&single=true&output=tsv"


@click.command()
def main() -> None:
    """Add terms from remote sheets."""
    df_local = pd.read_csv(CLASSES_PATH, sep='\t')
    df_remote = pd.read_csv(CLASSES_URL, sep='\t')

    if list(df_local.columns) != list(df_remote.columns):
        raise ValueError(f"different columns")

    df_new = pd.concat([df_local, df_remote]).drop_duplicates()
    df_new.to_csv(CLASSES_PATH, sep='\t', index=False)


if __name__ == '__main__':
    main()
