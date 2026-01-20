import os
from PIL import Image, ImageDraw, ImageFont

def create_selling_image(gold_price_path, product_path, output_path):
    # ตรวจสอบว่ามีไฟล์อยู่จริงไหม
    if not os.path.exists(gold_price_path):
        print(f"Error: หาไฟล์ {gold_price_path} ไม่เจอ")
        return
    if not os.path.exists(product_path):
        print(f"Error: หาไฟล์ {product_path} ไม่เจอ")
        return

    # 1. เปิดรูปภาพ
    gold_img = Image.open(gold_price_path)
    product_img = Image.open(product_path)

    # 2. สร้างพื้นหลังใหม่ (สีแดง)
    ad_height = 150
    new_width = gold_img.width
    new_height = gold_img.height + ad_height
    
    new_img = Image.new('RGB', (new_width, new_height), (204, 0, 0)) # สีแดงเข้มดูแพง
    
    # 3. แปะรูปราคาทอง
    new_img.paste(gold_img, (0, 0))
    
    # 4. แปะรูปสินค้า (ตู้เซฟ)
    # ย่อรูปสินค้าให้สูงไม่เกินแถบโฆษณา (ลบขอบนิดหน่อย)
    product_img.thumbnail((ad_height - 10, ad_height - 10))
    
    # วางไว้ขวาสุด (ถ้ามีพื้นหลังโปร่งใส ใช้ product_img เป็น mask)
    # ตรวจสอบว่ารูปมี Transparency ไหม
    if product_img.mode == 'RGBA':
        new_img.paste(product_img, (new_width - product_img.width - 20, gold_img.height + 5), product_img)
    else:
        new_img.paste(product_img, (new_width - product_img.width - 20, gold_img.height + 5))

    # 5. เขียนข้อความ
    draw = ImageDraw.Draw(new_img)
    
    # พยายามโหลดฟอนต์ภาษาไทย (Windows มักมี Angsana หรือ Leelawadee)
    # หรือถ้าหาฟอนต์ไม่ได้ จะใช้ Default (แต่อ่านไทยไม่ได้)
    try:
        # ลองเปลี่ยน path นี้เป็นที่อยู่ฟอนต์ของคุณ เช่น 'C:/Windows/Fonts/Angsa.ttf'
        font_large = ImageFont.truetype("arial.ttf", 40) 
        font_small = ImageFont.truetype("arial.ttf", 30)
    except:
        font_large = ImageFont.load_default()
        font_small = ImageFont.load_default()

    text1 = "Sale 50%! Safe Box Fingerprint" # ใช้ภาษาอังกฤษก่อนถ้ายังไม่มีฟอนต์ไทย
    text2 = "Check Link in Comment!"
    
    # วาดข้อความ
    draw.text((20, gold_img.height + 20), text1, font=font_large, fill=(255, 255, 255))
    draw.text((20, gold_img.height + 80), text2, font=font_small, fill=(255, 255, 0))

    # 6. บันทึกรูป
    new_img.save(output_path)
    print(f"✅ สร้างรูปสำเร็จ! บันทึกที่: {output_path}")

# --- ส่วนสั่งรันโปรแกรม ---
if __name__ == "__main__":
    # ใส่ชื่อไฟล์รูปของคุณตรงนี้ (ต้องวางไฟล์รูปไว้ที่เดียวกับไฟล์ py นี้นะครับ)
    create_selling_image('daily_gold.png', 'deli_safe.png', 'post_today.jpg')
    # หมายเหตุ: ผมใช้ชื่อไฟล์จากที่คุณอัปโหลดมา (เปลี่ยนชื่อให้ตรงกับไฟล์จริงในเครื่องคุณนะ)