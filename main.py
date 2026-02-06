from tkinter import *
from tkinter import messagebox, filedialog
import qrcode
import os


def generate_qrcode():
    url = input_url.get()
    image_name = image_names.get()

    if not url:
        messagebox.showerror("Error", "Please enter a URL")
        return

    if not image_name:
        messagebox.showerror("Error", "Please enter image name")
        return

    # انتخاب مسیر ذخیره
    folder = filedialog.askdirectory(title="Select save location")
    if not folder:
        return

    file_path = os.path.join(folder, image_name + ".png")

    img = qrcode.make(url)
    img.save(file_path)

    messagebox.showinfo("Success", "QR Code generated successfully!")

def clear_fields():
    input_url.delete(0, END)
    image_names.delete(0, END)



# ---------- UI ----------
window = Tk()
window.geometry("400x320")
window.title("QR Code Generator")
window.resizable(False, False)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# آیکون پنجره (Windows - ico)
icon_ico_path = os.path.join(BASE_DIR, "qrcode_img.ico")
if os.path.exists(icon_ico_path):
    window.iconbitmap(icon_ico_path)

# آیکون برای UI (png)
icon_png_path = os.path.join(BASE_DIR, "qrcode.png")
if os.path.exists(icon_png_path):
    app_icon = PhotoImage(file=icon_png_path)
    window.iconphoto(False, app_icon)


Label(window, text="Enter your URL", font=("Arial", 9)).pack(pady=5)
input_url = Entry(window, width=40)
input_url.pack()

Label(window, text="Enter your image name", font=("Arial", 9)).pack(pady=5)
image_names = Entry(window, width=30)
image_names.pack()

Button(
    window,
    text="Generate QR Code",
    command=generate_qrcode
).pack(pady=15)

Button(
    window,
    text="Clear",
    command=clear_fields
).pack()

window.mainloop()