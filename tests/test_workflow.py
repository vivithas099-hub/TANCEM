import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.login_page import LoginPage
from pages.workflow import WorkflowPage
from data.workflowdata import load_workflow_data


BASE_URL = "https://erp.tancem.org"
USERNAME = "admin@tn.gov.in"
PASSWORD = "Tancem@123"


def test_workflow(page):

    # Login
    login = LoginPage(page)

    login.navigate(BASE_URL)

    login.login(USERNAME, PASSWORD)

    page.wait_for_load_state("networkidle")


    # Load Excel
    header, rows = load_workflow_data()

    print("Loaded Header:", header)
    print("Total Rows:", len(rows))


    # Workflow Page
    workflow = WorkflowPage(page)

    workflow.navigate_to_workflow_form()


    # Fill Header
    workflow.fill_header(header)


    # Fill Rows
    workflow.fill_workflow_rows(rows)


    page.wait_for_timeout(3000)