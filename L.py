import os
import shutil
import glob

print("🧹 กำลังทำความสะอาดไฟล์ขยะ...")

# 1. ลบโฟลเดอร์ downloads เก่าทิ้งทั้งยวง
if os.path.exists('downloads'):
    shutil.rmtree('downloads')
    print("✅ ลบโฟลเดอร์ 'downloads' และไฟล์ข้างในเกลี้ยงแล้ว!")

# 2. ลบไฟล์ .tmp ที่อาจจะหลงเหลืออยู่ข้างนอก
for tmp_file in glob.glob("*.tmp"):
    try:
        os.remove(tmp_file)
        print(f"✅ ลบไฟล์ขยะ: {tmp_file}")
    except:
        pass

print("✨ เสร็จสิ้น! โปรเจกต์ของคุณสะอาดเอี่ยมแล้วครับ!")