import pandas as pd

#allows to treat file content as an in-memory binary stream, enabling reading of Excel files without relying on file extension 
from io import BytesIO


def read_excel_file(file_path):
    """
    Read an Excel file regardless of its misleading extension.
    """

    #read binary
    with open(file_path, "rb") as file:
        file_content = BytesIO(file.read())

    df = pd.read_excel(
        file_content,
        engine="openpyxl"
    )

    return df