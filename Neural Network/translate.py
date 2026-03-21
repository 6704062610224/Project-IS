import os

# ไดเรกทอรีที่เก็บรูปภาพ
base_path = 'raw-img'

# พจนานุกรมแปลภาษา (อิตาลี -> อังกฤษ)
translation_dict = {
    'cane': 'dog',
    'cavallo': 'horse',
    'elephant': 'elephant', # ทับศัพท์
    'farfalla': 'butterfly',
    'gallina': 'chicken',
    'gatto': 'cat',
    'mucca': 'cow',
    'pecora': 'sheep',
    'ragno': 'spider',
    'scoiattolo': 'squirrel'
}

def rename_folders():
    # ตรวจสอบว่าโฟลเดอร์ raw-img มีอยู่จริงไหม
    if not os.path.exists(base_path):
        print(f"Error: ไม่พบโฟลเดอร์ {base_path}")
        return

    # วนลูปเปลี่ยนชื่อ
    for italian_name, english_name in translation_dict.items():
        old_dir = os.path.join(base_path, italian_name)
        new_dir = os.path.join(base_path, english_name)
        
        # ตรวจสอบว่ามีโฟลเดอร์ชื่ออิตาลีอยู่ และยังไม่ได้เปลี่ยนเป็นชื่ออังกฤษ
        if os.path.exists(old_dir):
            try:
                os.rename(old_dir, new_dir)
                print(f"Success: เปลี่ยนชื่อ {italian_name} -> {english_name}")
            except Exception as e:
                print(f"Error: ไม่สามารถเปลี่ยนชื่อ {italian_name} ได้เนื่องจาก {e}")
        else:
            print(f"Skip: ไม่พบโฟลเดอร์ {italian_name} (อาจเปลี่ยนชื่อไปแล้ว)")

if __name__ == "__main__":
    rename_folders()