import re
import pandas as pd


# class WorkflowPage:

#     def __init__(self, page):
#         self.page = page

#     # ─── Navigation ───────────────────────────────────────────────
#     def navigate_to_workflow_form(self):
#         self.page.locator("//div[text()='USER MANAGEMENT']").click()
#         self.page.wait_for_load_state("networkidle")

#         self.page.locator("//span[text()='Workflow']").click()
#         self.page.wait_for_load_state("networkidle")

#         self.page.get_by_role("link", name="Work Flow", exact=True).click()
#         self.page.wait_for_load_state("networkidle")

#         self.page.get_by_role("textbox", name="Search").click()
#         self.page.get_by_role("textbox", name="Search").fill("customerRequisition")
#         self.page.wait_for_timeout(1000)
#         self.page.locator(".ri-eye-line").first.click()
#         self.page.wait_for_load_state("networkidle")

#         self.page.get_by_role("button", name="Create Workflow Permission").click()
#         self.page.wait_for_load_state("networkidle")
#         self.page.wait_for_timeout(1000)
#     # def fill_workflow_rows(self, data):

#     #    for i, record in enumerate(data):

#     #     # Process State
#     #         process_state = self.page.locator("//label[text()='Process State *']/following::input").nth(i)
#     #         process_state.click()
#     #         process_state.fill(record["Process State"])
#     #         self.page.keyboard.press("Enter")

#     #         # Initiator
#     #         initiator = self.page.locator("//label[text()='Initiator *']/following::input").nth(i)
#     #         initiator.click()
#     #         initiator.fill(record["Initiator"])
#     #         self.page.keyboard.press("Enter")

#     #         # Next Actioner
#     #         next_action = self.page.locator("//label[text()='Next Actioner']/following::input").nth(i)
#     #         next_action.click()
#     #         next_action.fill(record["Next Action"])
#     #         self.page.keyboard.press("Enter")

#     #         # Status
#     #         status = self.page.locator("//label[text()='Status *']/following::input").nth(i)
#     #         status.click()
#     #         status.fill("active")
#     #         self.page.keyboard.press("Enter")

#     #         # Edit Role
#     #         edit_role = self.page.locator("//label[text()='Edit Role']/following::input").nth(i)
#     #         edit_role.fill(record["Edit Role"])
#     #         self.page.keyboard.press("Enter")

#     #         # Delete Role
#     #         delete_role = self.page.locator("//label[text()='Delete Role']/following::input").nth(i)
#     #         delete_role.fill(record["Delete Role"])
#     #         self.page.keyboard.press("Enter")

#     #         # Add next row
#     #         if i < len(data) - 1:
#     #             self.page.get_by_role("button", name="Add Row").click()
#     #             self.page.wait_for_timeout(500)
#     # ───────── Get Row Container ─────────

 
#         # ─── Navigation ───────────────────────────────────────────────
   
#         # ───────── Get Row Container ─────────
#     # ───────── Angular Dropdown Handler ─────────
#     def select_dropdown(self, container, label, value):

#         if not value:
#             return

#         dropdown = container.get_by_label(label)

#         dropdown.click()

#         dropdown.fill(str(value))

#         self.page.wait_for_timeout(500)

#         self.page.keyboard.press("Enter")

#     # ───────── Fill Header ─────────
#     def fill_header(self, header):

#         self.select_dropdown(self.page, "Role *", header["Role"])

#         self.select_dropdown(self.page, "Process *", header["Process"])

#         self.select_dropdown(self.page, "Office *", header["Office"])

#         self.select_dropdown(self.page, "Department *", header["Department"])

#     # ───────── Get Workflow Row ─────────
#     def get_row(self, index):

#         row = self.page.locator(".status-card").nth(index)

#         row.wait_for(state="visible")

#         return row

#     # ───────── Fill One Row ─────────
#     def fill_row(self, row, record):

#         self.select_dropdown(row, "Process State *", record.get("Process State"))

#         self.select_dropdown(row, "Initiator *", record.get("Initiator"))

#         self.select_dropdown(row, "Next Actioner", record.get("Next Action"))

#         self.select_dropdown(row, "Status *", record.get("Status"))

#         self.select_dropdown(row, "Edit Role", record.get("Edit Role"))

#         self.select_dropdown(row, "Delete Role", record.get("Delete Role"))

#     # ───────── Fill All Rows ─────────
#     def fill_workflow_rows(self, rows):

#         for i, record in enumerate(rows):

#             print(f"Filling Row {i+1}")

#             row = self.get_row(i)

#             self.fill_row(row, record)

#             # Click Add Row for next row
#             if i < len(rows) - 1:

#                 self.page.get_by_role("button", name="Add Row").click()

#                 self.page.locator(".status-card").nth(i + 1).wait_for(state="visible")


# import pandas as pd

# class WorkflowPage:

#     def __init__(self, page):
#         self.page = page


#     # ---------------- Navigation ----------------
#     def navigate_to_workflow_form(self):

#         self.page.locator("//div[text()='USER MANAGEMENT']").click()
#         self.page.wait_for_load_state("networkidle")

#         self.page.locator("//span[text()='Workflow']").click()
#         self.page.wait_for_load_state("networkidle")

#         self.page.get_by_role("link", name="Work Flow", exact=True).click()
#         self.page.wait_for_load_state("networkidle")

#         search = self.page.get_by_role("textbox", name="Search")
#         search.fill("customerRequisition")

#         self.page.wait_for_timeout(1000)

#         self.page.locator(".ri-eye-line").first.click()
#         self.page.wait_for_load_state("networkidle")

#         self.page.get_by_role("button", name="Create Workflow Permission").click()

#         self.page.wait_for_timeout(1500)


#     # ---------------- Dropdown Handler ----------------
#     def select_dropdown(self, container, label, value):

#         if not value:
#             return

#         dropdown = container.get_by_placeholder(label.replace(" *",""))
#         # Click dropdown
#         dropdown.click()

#         self.page.wait_for_timeout(300)

#         # Type value
#         dropdown.press_sequentially(str(value))

#         self.page.wait_for_timeout(300)

#         # Select option
#         self.page.keyboard.press("Enter")


#     # ---------------- Header ----------------
#     def fill_header(self, header):

#         print("Filling Header")

#         self.select_dropdown(self.page, "Role *", header["Role"])
#         self.select_dropdown(self.page, "Process *", header["Process"])
#         self.select_dropdown(self.page, "Office", header["Office"])
#         self.select_dropdown(self.page, "Department", header["Department"])


#     # ---------------- Fill Row ----------------
#     def fill_row(self, row, data):

#         print("Row Data:", data)

#         self.select_dropdown(row, "Process State *", data["Process State"])
#         self.select_dropdown(row, "Initiator *", data["Initiator"])
#         self.select_dropdown(row, "Next Actioner", data["Next Actioner"])
#         self.select_dropdown(row, "Status *", data["Status"])


#     # ---------------- Fill All Rows ----------------
#     def fill_workflow_rows(self, rows):

#         for i, data in enumerate(rows):

#             print(f"Filling Row {i+1}")

#             row = self.page.locator(".status-card").nth(i)

#             row.wait_for(state="visible")

#             self.fill_row(row, data)

#             if i < len(rows) - 1:

#                 self.page.get_by_role("button", name="Add Row").click()

#                 # wait for next row
#                 self.page.locator(".status-card").nth(i+1).wait_for(state="visible")
class WorkflowPage:

    def __init__(self, page):
        self.page = page


    # ---------------- Navigation ----------------
    def navigate_to_workflow_form(self):

        self.page.locator("//div[text()='USER MANAGEMENT']").click()
        self.page.wait_for_load_state("networkidle")

        self.page.locator("//span[text()='Workflow']").click()
        self.page.wait_for_load_state("networkidle")

        self.page.get_by_role("link", name="Work Flow", exact=True).click()
        self.page.wait_for_load_state("networkidle")

        search = self.page.get_by_role("textbox", name="Search")
        search.fill("customerRequisition")

        self.page.wait_for_timeout(1000)

        self.page.locator(".ri-eye-line").first.click()

        self.page.wait_for_load_state("networkidle")

        self.page.get_by_role("button", name="Create Workflow Permission").click()

        self.page.wait_for_timeout(2000)


    # ---------------- Generic Dropdown ----------------
    def select_dropdown(self, dropdown, value):

        if not value:
            return

        # dropdown.click()

        option = self.page.locator("li[role='option']", has_text=value).first

        option.wait_for()

        option.click()


    # ---------------- Multi Select ----------------
    def select_multi_roles(self, container,index , value):

        if not value:
            return

        roles = str(value).split(",")

        # Open dropdown inside this row
        dropdown = container.locator(".p-multiselect").nth(index)
        dropdown.click()

        self.page.wait_for_timeout(500)

        for role in roles:

            role = role.strip()

            if role:

                option = self.page.locator(
                    ".p-multiselect-panel li",
                    has_text=role
                ).first

                option.wait_for()

                option.click()

        self.page.keyboard.press("Escape")

    # ---------------- Header Fill ----------------
    def fill_header(self, header):

        print("Filling Header")

        dropdowns = self.page.get_by_role("combobox")

        self.select_dropdown(dropdowns.nth(0), header["Role"])
        self.select_dropdown(dropdowns.nth(1), header["Process"])
        self.select_dropdown(dropdowns.nth(2), header["Office"])
        self.select_dropdown(dropdowns.nth(3), header["Department"])


    # ---------------- Fill Row ----------------
    def fill_row(self, row, data):

        dropdowns = row.get_by_role("combobox")

        self.select_dropdown(dropdowns.nth(0), data["Process State"])
        self.select_dropdown(dropdowns.nth(1), data["Initiator"])
        self.select_dropdown(dropdowns.nth(2), data["Next Actioner"])
        self.select_dropdown(dropdowns.nth(3), data["Status"])

        # Edit Role
        self.select_multi_roles(row, 0, data["Edit Role"])

        # Delete Role
        self.select_multi_roles(row, 1, data["Delete Role"])
    # ---------------- Fill All Rows ----------------
    def fill_workflow_rows(self, rows):

        for i, data in enumerate(rows):

            print(f"Filling Row {i+1}")

            row = self.page.locator(".status-card").nth(i)

            row.wait_for(state="visible")

            self.fill_row(row, data)

            if i < len(rows) - 1:

                self.page.get_by_role("button", name="Add Row").click()

                self.page.locator(".status-card").nth(i+1).wait_for(state="visible")