import pandas as pd

from db.config import BaseConfig
from src.db.session import get_engine


def read_pg_table(
        table_name: str, config: BaseConfig, columns: str | list[str] = '*', index_col: str | list[str] | None = None,
        optional_query: str = ''
    ) -> pd.DataFrame:
    """
    Read a PostgreSQL table into a pandas DataFrame.

    Parameters
    ----------
        table_name : str
            The name of the table to read.
        config : BaseConfig
            The database configuration.
        columns :str | list[str], default '*'
            The columns to select. If '*', all columns will be selected.
        index_col : str | list[str] | None, default None
            The column(s) to use as the index of the DataFrame
        optional_query : str, default ''
            An optional SQL query to append to the SELECT statement (e.g., WHERE clause).

    Returns:
        pd.DataFrame: A DataFrame containing the data from the specified table.
    """
    if isinstance(columns, list):
        columns = ','.join(f'"{column}"' for column in columns)
    elif columns != '*':
        raise ValueError("columns must be either '*' or a list of column names.")
    query = f'SELECT {columns} FROM "{config.app_db_schema}"."{table_name}"'
    if optional_query:
        query += f' {optional_query}'
    return pd.read_sql(query, con=get_engine(config), index_col=index_col)
