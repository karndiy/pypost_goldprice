import tkinter as tk
from tkinter import filedialog, messagebox, Label, Entry, Button
from PIL import Image, ImageDraw, ImageFont
import os
import platform
from datetime import datetime

class GoldAdGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("โปรแกรมสร้างป้ายยาขายของ - Gold Trader (V.2)")
        self.root.geometry("550x500")
        
        # --- ตั้งค่า Default ---
        self.gold_path = tk.StringVar()
        self.product_path = tk.StringVar()
        
        # ปรับข้อความเริ่มต้นให้ตรงกับสินค้า Deli Safe Box
        self.text_head_var = tk.StringVar(value="ทองแพง ต้องเก็บให้ดี! ตู้เซฟ Deli กันไฟ ลด 50%")
        self.text_sub_var = tk.StringVar(value="👉 ดูพิกัดร้านแนะนำ ที่คอมเมนต์")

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
        Label(root, text="3. พาดหัวตัวใหญ่ (สีขาว):", font=("Tahoma", 10, "bold")).pack(anchor="w", padx=20, pady=(15, 5))
        Entry(root, textvariable=self.text_head_var, font=("Tahoma", 11), width=60).pack(padx=20)

        Label(root, text="4. ข้อความรอง (สีเหลือง):", font=("Tahoma", 10, "bold")).pack(anchor="w", padx=20, pady=(10, 5))
        Entry(root, textvariable=self.text_sub_var, font=("Tahoma", 11), width=60).pack(padx=20)

        # --- ปุ่มสร้างรูป ---
        Button(root, text="✨ สร้างรูปภาพขายของ ✨", command=self.generate_image, 
               bg="#b30000", fg="white", font=("Tahoma", 14, "bold"), height=2).pack(fill="x", padx=30, pady=30)
        
        Label(root, text="เทคนิค: ข้อความรอง ให้ใส่ลูกศร 👇 เพื่อชี้ไปที่คอมเมนต์", fg="gray", font=("Tahoma", 9)).pack(side="bottom", pady=10)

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
            # 1. เปิดรูปภาพ
            gold_img = Image.open(self.gold_path.get())
            product_img = Image.open(self.product_path.get())

            # 2. สร้างพื้นหลัง (สีแดง) - ปรับความสูงให้พอดี
            ad_height = 120 # เพิ่มความสูงอีกนิดให้ดูไม่อึดอัด
            new_width = gold_img.width
            new_height = gold_img.height + ad_height
            new_img = Image.new('RGB', (new_width, new_height), (170, 0, 0)) # แดงเข้ม (Professional Red)
            
            # 3. แปะภาพราคาทอง
            new_img.paste(gold_img, (0, 0))

            # 4. จัดการรูปสินค้า (วางขวาสุด)
            # กำหนดความสูงรูปสินค้าไม่ให้เกินแถบแดง
            max_prod_h = 100 
            ratio = max_prod_h / product_img.height
            target_w = int(product_img.width * ratio)
            
            product_img = product_img.resize((target_w, max_prod_h))
            
            # คำนวณตำแหน่งวาง (ขวาล่าง)
            x_pos = new_width - target_w - 10
            y_pos = gold_img.height + 5 # เว้นขอบบน 10px
            
            # แปะรูป (รองรับพื้นหลังใส)
            if product_img.mode == 'RGBA':
                new_img.paste(product_img, (x_pos, y_pos), product_img)
            else:
                new_img.paste(product_img, (x_pos, y_pos))

            # 5. จัดการข้อความ (วางซ้าย)
            draw = ImageDraw.Draw(new_img)
            font_path = self.get_thai_font()
            
            # ปรับขนาดฟอนต์ให้เล็กลงนิดหน่อยเพื่อรองรับข้อความยาวๆ
            font_header = ImageFont.truetype(font_path, 25) # หัวข้อ 36pt
            font_sub = ImageFont.truetype(font_path, 20)    # รอง 30pt
            
            # ตำแหน่งข้อความ (คำนวณจากความสูงแถบแดง)
            # บรรทัด 1 (หัวข้อ)
            text_x = 20
            text_y_head = gold_img.height + 35 
            
            # บรรทัด 2 (รอง)
            text_y_sub = gold_img.height + 75

            draw.text((text_x, text_y_head), self.text_head_var.get(), font=font_header, fill=(255, 255, 255))
            draw.text((text_x, text_y_sub), self.text_sub_var.get(), font=font_sub, fill=(255, 255, 0))

            # 6. บันทึก
            # save_path = filedialog.asksaveasfilename(defaultextension=".jpg", filetypes=[("JPEG", "*.jpg")])
            # if save_path:
            #     new_img.save(""-save_path)
            #     messagebox.showinfo("สำเร็จ", f"บันทึกรูปเรียบร้อยแล้ว!\nที่: {save_path}")
            #--- 4. ตั้งชื่อไฟล์อัตโนมัติ (Timestamp) ---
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
        # ลำดับฟอนต์ภาษาไทยสวยๆ ใน Windows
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