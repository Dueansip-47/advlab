import yt_dlp

def download_youtube(url):
    # ตั้งค่าการดาวน์โหลด
    ydl_opts = {
        'format': 'best',          # เลือกคุณภาพดีที่สุด
        'outtmpl': '%(title)s.%(ext)s'  # ตั้งชื่อไฟล์ตามชื่อคลิป
    }

    # เริ่มดาวน์โหลด
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

# รับลิงก์จากผู้ใช้
video_url = input("กรุณาใส่ลิงก์ YouTube: ")

# เรียกฟังก์ชันดาวน์โหลด
download_youtube(video_url)

print("ดาวน์โหลดเสร็จเรียบร้อยแล้ว")
