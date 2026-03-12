import openpyxl
import os


def load_workflow_data(excel_path):
    """
    Reads the WorkFlow.xlsx and returns a list of workflow groups.

    Each group = one form submission:
    {
        "role": "...",
        "process": "...",
        "office": "...",
        "department": "...",
        "rows": [
            {
                "process_state": "...",
                "initiator": "...",
                "next_actioner": "..." or None,
                "status": "...",
                "edit_roles": ["...", "..."] or [],
                "delete_roles": ["...", "..."] or [],
            },
            ...
        ]
    }
    """
    wb = openpyxl.load_workbook(excel_path)
    ws = wb.active

    workflows = []
    current_workflow = None

    for i, row in enumerate(ws.iter_rows(values_only=True)):
        # Skip empty rows and header row
        if i < 3:
            continue
        if all(v is None for v in row):
            continue

        _, role, process, office, department, process_state, initiator, next_actioner, status, edit_role, delete_role = row

        # If role is present → start of a new form submission
        if role:
            if current_workflow:
                workflows.append(current_workflow)

            current_workflow = {
                "role": role,
                "process": process,
                "office": office,
                "department": department,
                "rows": []
            }

        # Parse multiselect values (separated by \n)
        def parse_multi(value):
            if not value or value == '—':
                return []
            return [v.strip() for v in str(value).split('\n') if v.strip() and v.strip() != '—']

        # Parse single value (skip if '—')
        def parse_single(value):
            if not value or value == '—':
                return None
            return str(value).strip()

        # Add the cloneable row data
        if current_workflow and process_state:
            current_workflow["rows"].append({
                "process_state": parse_single(process_state),
                "initiator": parse_single(initiator),
                "next_actioner": parse_single(next_actioner),
                "status": parse_single(status),
                "edit_roles": parse_multi(edit_role),
                "delete_roles": parse_multi(delete_role),
            })

    # Don't forget the last workflow
    if current_workflow:
        workflows.append(current_workflow)

    return workflows


if __name__ == "__main__":
    # Test the data reader
    path = os.path.join(os.path.dirname(__file__), "..", "WorkFlow.xlsx")
    data = load_workflow_data(path)
    print(f"Total workflow forms: {len(data)}")
    for wf in data:
        print(f"\nRole: {wf['role']}")
        print(f"Process: {wf['process']}")
        print(f"Office: {wf['office']}")
        print(f"Department: {wf['department']}")
        print(f"Total rows: {len(wf['rows'])}")
        for j, r in enumerate(wf['rows']):
            print(f"  Row {j+1}: {r}")