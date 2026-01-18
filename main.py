from tkinter import *
from tkinter import filedialog
from tkinter import ttk
from PIL import Image, ImageTk, ImageFont, ImageDraw, ImageFile, ImageOps
import os

root = Tk()
frm = ttk.Frame(root, padding=10)
frm.grid()

font = ImageFont.truetype("arial.ttf", int(500))

ImageFile.LOAD_TRUNCATED_IMAGES = True

def open_file():
        file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png *.jpg *.jpeg *.gif")])
        if file_path:
                try:
                        image = Image.open(file_path)
                except UnidentifiedImageError:
                        return 
                image = image.convert("RGBA")
                image = ImageOps.exif_transpose(image)
                # photo = ImageTk.PhotoImage(image)
                # label.config(image=photo, text="")
                # label.image = photo
                w,h = image.size
                x,y = int(w/2), int(h/2)
                if x > y:
                        font_size = y/12
                else:
                        font_size = x/12
                try:
                        font = ImageFont.truetype("arial.ttf", int(font_size))
                except OSError:
                        font = ImageFont.load_default()
                MARGIN = int(min(w,h)) * 0.05
                draw = ImageDraw.Draw(image)
                draw.text((int(w)- MARGIN,int(h) - MARGIN), "PS", fill=(255,255,0,255), font=font, anchor="rd")

                base_name = os.path.splitext(os.path.basename(file_path))[0]
                out_path = filedialog.asksaveasfilename(
                        title="Save watermarked image as",
                        defaultextension=".png",
                        initialfile=f"{base_name}_watermarked",
                        filetypes=[
                                ("PNG", "*.png"),
                                ("JPEG", "*.jpg"),
                                ("All Files", "*.*"),
                        ],
                )

                if not out_path:
                        return  # User cancelled

                # Save based on chosen extension
                ext = os.path.splitext(out_path)[1].lower()
                if ext in (".jpg", ".jpeg"):
                        image.convert("RGB").save(out_path, quality=95)
                else:
                        image.save(out_path)

label = ttk.Label(frm, text="Image Watermark Tool")
label.grid(row=0, column=0)

btn = ttk.Button(frm, text="Add Watermark", command=open_file).grid(row=1, column=0)

root.mainloop()