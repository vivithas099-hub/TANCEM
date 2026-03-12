import os
import sys
import pytest

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.login_page import LoginPage
from pages.workflow_page import WorkflowPage
from data.workflow_data import load_workflow_data

# ── Config ────────────────────────────────────────────────────────
BASE_URL      = "https://erp.tancem.org"
USERNAME      = "admin@tn.gov.in"
PASSWORD      = "Tancem@123"
EXCEL_PATH    = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "WorkFlow.xlsx")


def test_workflow(page):
    # ── Step 1: Login ─────────────────────────────────────────────
    login = LoginPage(page)
    login.navigate(BASE_URL)
    login.login(USERNAME, PASSWORD)
    page.wait_for_load_state("networkidle")
    page.wait_for_timeout(6000)

    # ── Step 2: Load Excel data ───────────────────────────────────
    workflows = load_workflow_data(EXCEL_PATH)
    print(f"\nTotal workflow forms to fill: {len(workflows)}")

    # ── Step 3: Navigate to workflow form ─────────────────────────
    workflow_page = WorkflowPage(page)
    workflow_page.navigate_to_workflow_form()

    # ── Step 4: Loop through each workflow form ───────────────────
    for wf_index, workflow in enumerate(workflows):
        print(f"\n--- Filling Workflow {wf_index + 1} ---")
        print(f"Role: {workflow['role']}")
        print(f"Process: {workflow['process']}")
        print(f"Office: {workflow['office']}")
        print(f"Department: {workflow['department']}")
        print(f"Total rows: {len(workflow['rows'])}")

        # ── Fill fixed dropdowns once ──────────────────────────
        workflow_page.fill_fixed_fields(
            role=workflow["role"],
            process=workflow["process"],
            office=workflow["office"],
            department=workflow["department"]
        )

        # ── Fill each cloneable row ────────────────────────────
        for row_index, row in enumerate(workflow["rows"]):
            print(f"  Filling row {row_index + 1}: {row['process_state']}")

            # Click Add Row before filling (except for first row)
            if row_index > 0:
                workflow_page.click_add_row()

            # Fill the row
            workflow_page.fill_row(
                row_index=row_index,
                process_state=row["process_state"],
                initiator=row["initiator"],
                next_actioner=row["next_actioner"],
                status=row["status"],
                edit_roles=row["edit_roles"],
                delete_roles=row["delete_roles"]
            )

        print(f"\nAll rows filled for workflow {wf_index + 1}!")

    # ── Step 5: Pause ONCE at the very end to verify ──────────────
    print("\nAll workflows filled. Pausing for verification...")
    page.pause()  # ← only ONE pause at the end, after everything is done