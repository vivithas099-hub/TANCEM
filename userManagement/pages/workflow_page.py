import re


class WorkflowPage:

    def __init__(self, page):
        self.page = page

    # ─── Navigation ───────────────────────────────────────────────
    def navigate_to_workflow_form(self):
        self.page.locator("//div[text()='USER MANAGEMENT']").click()
        self.page.wait_for_load_state("networkidle")

        self.page.locator("//span[text()='Workflow']").click()
        self.page.wait_for_load_state("networkidle")

        self.page.get_by_role("link", name="Work Flow", exact=True).click()
        self.page.wait_for_load_state("networkidle")

        self.page.get_by_role("textbox", name="Search").click()
        self.page.get_by_role("textbox", name="Search").fill("Raise Purchase Request")
        self.page.wait_for_timeout(1000)
        self.page.locator(".ri-eye-line").first.click()
        self.page.wait_for_load_state("networkidle")

        self.page.get_by_role("button", name="Create Workflow Permission").click()
        self.page.wait_for_load_state("networkidle")
        self.page.wait_for_timeout(1000)

    # ─── KEY METHOD: Get the Nth row container ────────────────────
    def _get_row_container(self, row_index):
        """
        Uses the 'status-card' class which wraps each cloneable row.
        row_index 0 = Row 1, row_index 1 = Row 2, etc.
        """
        return self.page.locator(".status-card").nth(row_index)

    # ─── Helper: global dropdown by label (for fixed fields only) ─
    def _get_dropdown_by_label(self, label_text, nth=0):
        return self.page.locator(
            f"//label[normalize-space()='{label_text}']/following::div[contains(@class,'p-dropdown') and not(contains(@class,'p-dropdown-item'))]"
        ).nth(nth)

    def _get_multiselect_by_label(self, label_text, nth=0):
        return self.page.locator(
            f"//label[normalize-space()='{label_text}']/following::div[contains(@class,'p-multiselect') and not(contains(@class,'p-multiselect-item'))]"
        ).nth(nth)

    # ─── Fixed dropdowns (Role, Process, Office, Department) ──────
    def select_from_dropdown(self, label_text, search_text, nth=0):
        """Used only for the top fixed fields."""
        self._get_dropdown_by_label(label_text, nth).click()
        self.page.wait_for_timeout(500)
        self.page.locator("input.p-dropdown-filter").last.fill(search_text)
        self.page.wait_for_timeout(500)
        self.page.locator(".p-dropdown-item").filter(has_text=search_text).first.click()
        self.page.wait_for_timeout(400)

    def select_from_dropdown_no_search(self, label_text, option_text, nth=0):
        self._get_dropdown_by_label(label_text, nth).click()
        self.page.wait_for_timeout(500)
        self.page.locator(".p-dropdown-item").filter(has_text=option_text).first.click()
        self.page.wait_for_timeout(400)

    def select_from_multiselect(self, label_text, values: list, nth=0):
        self._get_multiselect_by_label(label_text, nth).click()
        self.page.wait_for_timeout(500)
        for value in values:
            self.page.locator("input.p-multiselect-filter").last.fill(value)
            self.page.wait_for_timeout(500)
            self.page.locator(".p-multiselect-item").filter(has_text=value).first.click()
            self.page.wait_for_timeout(300)
            self.page.locator("input.p-multiselect-filter").last.fill("")
            self.page.wait_for_timeout(200)
        self.page.keyboard.press("Escape")
        self.page.wait_for_timeout(300)

    # ─── Fill top fixed fields ────────────────────────────────────
    def fill_fixed_fields(self, role, process, office, department):
        print(f"  Filling Role: {role}")
        self.select_from_dropdown("Role *", role)

        print(f"  Filling Process: {process}")
        self.select_from_dropdown("Process *", process)

        print(f"  Filling Office: {office}")
        self.select_from_dropdown("Office", office)

        print(f"  Filling Department: {department}")
        self.select_from_dropdown("Department", department)

    # ─── Fill cloneable row (SCOPED to status-card container) ─────
    def fill_row(self, row_index, process_state, initiator, next_actioner, status, edit_roles, delete_roles):
        
        # ── Get THIS row's container box ──────────────────────────
        # All selectors below search INSIDE this box only
        # This prevents picking wrong dropdowns from other rows
        row = self._get_row_container(row_index)
        print(f"    Filling row container index: {row_index}")

        # ── Process State ─────────────────────────────────────────
        print(f"    Process State: {process_state}")
        row.locator(".p-dropdown").nth(0).click()
        self.page.wait_for_timeout(500)
        self.page.locator("input.p-dropdown-filter").last.fill(process_state)
        self.page.wait_for_timeout(500)
        self.page.locator(".p-dropdown-item").filter(has_text=process_state).first.click()
        self.page.wait_for_timeout(400)

        # ── Initiator ─────────────────────────────────────────────
        print(f"    Initiator: {initiator}")
        row.locator(".p-dropdown").nth(1).click()
        self.page.wait_for_timeout(500)
        self.page.locator("input.p-dropdown-filter").last.fill(initiator)
        self.page.wait_for_timeout(500)
        self.page.locator(".p-dropdown-item").filter(has_text=initiator).first.click()
        self.page.wait_for_timeout(400)

        # ── Next Actioner ─────────────────────────────────────────
        if next_actioner:
            print(f"    Next Actioner: {next_actioner}")
            row.locator(".p-dropdown").nth(2).click()
            self.page.wait_for_timeout(500)
            self.page.locator("input.p-dropdown-filter").last.fill(next_actioner)
            self.page.wait_for_timeout(500)
            self.page.locator(".p-dropdown-item").filter(has_text=next_actioner).first.click()
            self.page.wait_for_timeout(400)
        else:
            print(f"    Next Actioner: skipped (empty)")

        # ── Status (no search filter) ─────────────────────────────
        print(f"    Status: {status}")
        row.locator(".p-dropdown").nth(3).click()
        self.page.wait_for_timeout(500)
        self.page.locator(".p-dropdown-item").filter(has_text=status).first.click()
        self.page.wait_for_timeout(400)

        # ── Edit Role (multiselect) ───────────────────────────────
        if edit_roles:
            print(f"    Edit Role: {edit_roles}")
            row.locator(".p-multiselect").nth(0).click()
            self.page.wait_for_timeout(500)
            for value in edit_roles:
                self.page.locator("input.p-multiselect-filter").last.fill(value)
                self.page.wait_for_timeout(500)
                self.page.locator(".p-multiselect-item").filter(has_text=value).first.click()
                self.page.wait_for_timeout(300)
                self.page.locator("input.p-multiselect-filter").last.fill("")
                self.page.wait_for_timeout(200)
            self.page.keyboard.press("Escape")
            self.page.wait_for_timeout(300)
        else:
            print(f"    Edit Role: skipped (empty)")

        # ── Delete Role (multiselect) ─────────────────────────────
        if delete_roles:
            print(f"    Delete Role: {delete_roles}")
            row.locator(".p-multiselect").nth(1).click()
            self.page.wait_for_timeout(500)
            for value in delete_roles:
                self.page.locator("input.p-multiselect-filter").last.fill(value)
                self.page.wait_for_timeout(500)
                self.page.locator(".p-multiselect-item").filter(has_text=value).first.click()
                self.page.wait_for_timeout(300)
                self.page.locator("input.p-multiselect-filter").last.fill("")
                self.page.wait_for_timeout(200)
            self.page.keyboard.press("Escape")
            self.page.wait_for_timeout(300)
        else:
            print(f"    Delete Role: skipped (empty)")

    # ─── Add Row button ───────────────────────────────────────────
    def click_add_row(self):
        self.page.get_by_role("button", name="Add Row").click()
        self.page.wait_for_timeout(800)