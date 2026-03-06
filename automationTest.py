
import time
import pyautogui
import pytesseract
from datetime import datetime
from groq import Groq
import os
from dotenv import load_dotenv


load_dotenv()
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

region = (155 - 30, 479 - 50 - 70, 782 + 30, 52 + 50)

print("Switch to the screen/app you want. Capturing in 10 seconds...")
time.sleep(10)

img = pyautogui.screenshot(region=region)


# Save screenshot as question.png
img.save("question.png")
print("Screenshot saved as question.png")

config = "--oem 3 --psm 7"
text = pytesseract.image_to_string(img, config=config)

print("OCR result:")
print(text.strip())
question = text.strip()
prompt = f'''Rules:
- Give the shortest correct answer possible.
- Use 1–2 sentences maximum.
- Sound natural and human, like a student answering a test, while maintaining summarised and concise but accurate answers.
- No introductions, no headings, no bullet points.
- Output only the answer.{question}'''

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

print("AI response:")
print(response.choices[0].message.content)

ai_response = response.choices[0].message.content.strip()

# wait a moment so the window is ready
time.sleep(3)

input_location = pyautogui.locateCenterOnScreen("inputtext.png", confidence=0.6)


# if not found, try the second style
if input_location is None:
    input_location = pyautogui.locateCenterOnScreen("inputtext2.png", confidence=0.6)

# if either was found
if input_location:
    # Take a screenshot of the input field region and save as input.png
    # We'll use a small region around the center point
    input_x, input_y = input_location
    input_region = (int(input_x) - 100, int(input_y) - 20, 200, 40)  # width=200, height=40
    input_img = pyautogui.screenshot(region=input_region)
    input_img.save("input.png")
    print("Input field screenshot saved as input.png")

    pyautogui.click(input_location)
    pyautogui.write(ai_response, interval=0.02)

    time.sleep(0.5)

    # locate the submit button
    submit_location = pyautogui.locateCenterOnScreen("submitbutton.png", confidence=0.6)
    if submit_location:
        pyautogui.click(submit_location)