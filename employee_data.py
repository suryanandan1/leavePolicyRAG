import pandas as pd


def get_employee_data(employee_id):
    df = pd.read_excel("data/employees.xlsx", header=1)

    # Clean Excel column names
    df.columns = (
        df.columns
        .astype(str)
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    print("Excel Columns Found:", df.columns.tolist())

    # Change this if your Excel uses another column name
    if "employee_id" not in df.columns:
        raise Exception(
            f"Your Excel does not have employee_id column. "
            f"Available columns are: {df.columns.tolist()}"
        )

    employee = df[df["employee_id"].astype(str) == str(employee_id)]

    if employee.empty:
        return None

    row = employee.iloc[0]

    return {
        "employee_id": row.get("employee_id", ""),
        "name": row.get("name", ""),
        "grade": row.get("grade/band", ""),
        "PL_taken": row.get("pl_taken", 0),
        "CL_taken": row.get("cl_taken", 0),
        "SL_taken": row.get("sl_taken", 0),
    }