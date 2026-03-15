Import pytesseract
From PIL import Image
Import pandas as pd
# Set Tesseract path (for Windows)
Pytesseract.pytesseract.tesseract_cmd = r”C:\Program Files\Tesseract-OCR\tesseract.exe”
# Load attendance image
Image_path = “attendance.jpg” # image in same folder
Image = Image.open(image_path)
# Extract text using OCR
Text = pytesseract.image_to_string(image)
Print(“Extracted Text:\n”, text)
# Parse names from extracted text
Names = []
For line in text.split(“\n”):
 Line = line.strip()
 If line:
 Parts = line.split()
 If len(parts) >= 2:
 Name = “ “.join(parts[1:]) # remove roll number
 Names.append(name)
# Create attendance data
Attendance = {
 “Roll No”: list(range(1, len(names) + 1)),
“Name”: names,
 “Attendance”: [“Present”] * len(names)
}
# Save to Excel
Df = pd.DataFrame(attendance)
Df.to_excel(“attendance.xlsx”, index=False)
Print(“ Attendance successfully entered into attendance.xlsx”)