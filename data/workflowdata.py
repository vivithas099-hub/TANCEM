import pandas as pd

def load_workflow_data():

    file_path = r"D:\VS\SalesWorkflow\salesdata.xlsx"

    df = pd.read_excel(file_path)

    df.columns = df.columns.str.strip()

    df = df.fillna("")

    header = {
        "Role": df.iloc[0]["Role"],
        "Process": df.iloc[0]["Process"],
        "Office": df.iloc[0]["Office"],
        "Department": df.iloc[0]["Department"]
    }

    rows = df[
        [
            "Process State",
            "Initiator",
            "Next Actioner",
            "Status",
            "Edit Role",
            "Delete Role"
        ]
    ].to_dict(orient="records")

    return header, rows