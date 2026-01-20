import tkinter as tk
from tkinter import filedialog, messagebox, Label, Entry, Button
from PIL import Image, ImageDraw, ImageFont
import os
import platform
from datetime import datetime

class GoldAdGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Gold Trader Tool V.3 (Compact Mode)")
        self.root.geometry("550x500")
        
        # --- ตัวแปรเก็บ Path ---
        self.gold_path = tk.StringVar()
        self.product_path = tk.StringVar()
        
        # ข้อความ Default (ปรับให้สั้นกระชับขึ้น)
        self.text_head_var = tk.StringVar(value="ทองแพง! เก็บให้ดีด้วยตู้เซฟ กันไฟ ลด 50%")
        self.text_sub_var = tk.StringVar(value="ดูพิกัดร้านที่คอมเมนต์")

        # --- UI ส่วนเลือกไฟล์ ---
        Label(root, text="1. เลือกรูปตารางราคาทอง:", font=("Tahoma", 10, "bold")).pack(anchor="w", padx=20, pady=(20, 5))
        frame1 = tk.Frame(root)
        frame1.pack(fill="x", padx=20)
        Entry(frame1, textvariable=self.gold_path, width=50).pack(side="left")
        Button(frame1, text="เลือกไฟล์", command=self.select_gold).pack(side="left", padx=5)

        Label(root, text="2. เลือกรูปสินค้า (ตู้เซฟ):", font=("Tahoma", 10, "bold")).pack(anchor="w", padx=20, pady=(15, 5))
        frame2 = tk.Frame(root)
        frame2.pack(fill="x", padx=20)
        Entry(frame2, textvariable=self.product_path, width=50).pack(side="left")
        Button(frame2, text="เลือกไฟล์", command=self.select_product).pack(side="left", padx=5)

        # --- UI ส่วนพิมพ์ข้อความ ---
        Label(root, text="3. พาดหัว (ตัวบน):", font=("Tahoma", 10, "bold")).pack(anchor="w", padx=20, pady=(15, 5))
        Entry(root, textvariable=self.text_head_var, font=("Tahoma", 11), width=60).pack(padx=20)

        Label(root, text="4. รองพาดหัว (ตัวล่าง):", font=("Tahoma", 10, "bold")).pack(anchor="w", padx=20, pady=(10, 5))
        Entry(root, textvariable=self.text_sub_var, font=("Tahoma", 11), width=60).pack(padx=20)

        # --- ปุ่มสร้างรูป ---
        Button(root, text="✨ สร้างรูป (แบบแถบเล็ก) ✨", command=self.generate_image, 
               bg="#b30000", fg="white", font=("Tahoma", 14, "bold"), height=2).pack(fill="x", padx=30, pady=30)

    def select_gold(self):
        filename = filedialog.askopenfilename(title="เลือกรูปราคาทอง", filetypes=[("Image Files", "*.jpg;*.png;*.jpeg")])
        if filename: self.gold_path.set(filename)

    def select_product(self):
        filename = filedialog.askopenfilename(title="เลือกรูปสินค้า", filetypes=[("Image Files", "*.jpg;*.png;*.jpeg")])
        if filename: self.product_path.set(filename)

    def generate_image(self):
        if not self.gold_path.get() or not self.product_path.get():
            messagebox.showwarning("แจ้งเตือน", "กรุณาเลือกรูปภาพให้ครบทั้ง 2 รูปครับ")
            return

        try:
            gold_img = Image.open(self.gold_path.get())
            product_img = Image.open(self.product_path.get())

            # --- 1. ปรับขนาดพื้นที่โฆษณา (Compact Size) ---
            # ลดจาก 180 เหลือ 90 pixel (50%)
            ad_height = 90 
            
            new_width = gold_img.width
            new_height = gold_img.height + ad_height
            new_img = Image.new('RGB', (new_width, new_height), (170, 0, 0)) # แดงเข้ม
            
            new_img.paste(gold_img, (0, 0))

            # --- 2. ปรับรูปสินค้าให้เล็กลง ---
            # ให้สูงไม่เกิน 80px (เพื่อให้ใส่ในแถบ 90px ได้)
            max_prod_h = 80 
            ratio = max_prod_h / product_img.height
            target_w = int(product_img.width * ratio)
            
            product_img = product_img.resize((target_w, max_prod_h))
            
            # วางชิดขวา
            x_pos = new_width - target_w - 10
            y_pos = gold_img.height + 5 # เว้นขอบบน 5px
            
            if product_img.mode == 'RGBA':
                new_img.paste(product_img, (x_pos, y_pos), product_img)
            else:
                new_img.paste(product_img, (x_pos, y_pos))

            # --- 3. ปรับฟอนต์ให้เล็กลง ---
            draw = ImageDraw.Draw(new_img)
            font_path = self.get_thai_font()
            
            # ลดขนาดฟอนต์ (Header 24, Sub 20)
            font_header = ImageFont.truetype(font_path, 24) 
            font_sub = ImageFont.truetype(font_path, 20)    
            
            # จัดวางข้อความ
            text_x = 20
            # บรรทัดบน
            draw.text((text_x, gold_img.height + 15), self.text_head_var.get(), font=font_header, fill=(255, 255, 255))
            # บรรทัดล่าง
            draw.text((text_x, gold_img.height + 50), self.text_sub_var.get(), font=font_sub, fill=(255, 255, 0))

            # --- 4. ตั้งชื่อไฟล์อัตโนมัติ (Timestamp) ---
            # รูปแบบ: goldprice_20012026_0722.jpg
            current_time = datetime.now().strftime("%d%m%Y_%H%M")
            default_name = f"goldprice_{current_time}.jpg"

            save_path = filedialog.asksaveasfilename(
                initialfile=default_name,
                defaultextension=".jpg", 
                filetypes=[("JPEG", "*.jpg")]
            )
            
            if save_path:
                new_img.save(save_path)
                messagebox.showinfo("สำเร็จ", f"บันทึกรูปเรียบร้อยแล้ว!\nที่: {save_path}")
                
        except Exception as e:
            messagebox.showerror("Error", f"เกิดข้อผิดพลาด: {str(e)}")

    def get_thai_font(self):
        system = platform.system()
        preferred_fonts = ["leelawad.ttf", "leelawdb.ttf", "tahoma.ttf", "angsab.ttf"]
        if system == "Windows":
            for f in preferred_fonts:
                path = f"C:/Windows/Fonts/{f}"
                if os.path.exists(path):
                    return path
        return "arial.ttf"

if __name__ == "__main__":
    root = tk.Tk()
    app = GoldAdGenerator(root)
    root.mainloop()