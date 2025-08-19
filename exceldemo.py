import openpyxl

# Load an actual Excel file - replace with your file path
book = openpyxl.load_workbook(r"C:\Users\vishesh\Documents\your_file.xlsx")

# Alternative: Create a new workbook if you don't have an existing file
# book = openpyxl.Workbook()

sheet = book.active
cell = sheet.cell(row=1, column=2)
print(cell.value)

sheet.cell(row=2, column=2).value = "Rahul"
print(sheet.cell(row=2, column=2).value)

# Don't forget to save if you want to keep the changes
book.save(r"C:\Users\vishesh\Documents\your_file.xlsx")
