import cv2
import numpy as np
import time

# تابع تشخیص بالگرد (در اینجا از روش تشخیص شیء ساده استفاده شده، در واقعیت می‌توان از مدل‌های پیشرفته‌تر استفاده کرد)
def detect_helicopter(frame):
    # تبدیل فریم به سیاه و سفید برای ساده‌سازی پردازش
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    # شناسایی لبه‌ها
    edges = cv2.Canny(gray, 50, 150)
    # در این مرحله باید از یک الگوریتم یا مدل آموزش‌دیده برای شناسایی بالگرد استفاده شود.
    # به عنوان مثال فرض می‌کنیم بالگرد به شکل خاصی از نظر لبه‌ها شناسایی شده است.
    # برای سادگی فرض می‌کنیم که یک ناحیه مستطیلی شامل بالگرد است.
    contours, _ = cv2.findContours(edges, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    
    # فرض می‌کنیم اگر یک کانتور بزرگ پیدا شد، این همان بالگرد است
    helicopter_contour = max(contours, key=cv2.contourArea) if contours else None
    if helicopter_contour is not None:
        x, y, w, h = cv2.boundingRect(helicopter_contour)
        return (x, y, w, h)
    return None

# تابع محاسبه سرعت بالگرد
def calculate_speed(pos1, pos2, time_diff):
    distance = np.sqrt((pos2[0] - pos1[0])**2 + (pos2[1] - pos1[1])**2)
    speed = distance / time_diff  # سرعت بر حسب پیکسل بر ثانیه
    return speed

# تابع شناسایی نوع بالگرد (در اینجا به صورت فرضی، در واقعیت باید از مدل‌های یادگیری ماشین استفاده کرد)
def identify_helicopter():
    # فرض کنیم 3 نوع بالگرد داریم: نوع A، نوع B، نوع C
    # اینجا از یک مدل استفاده می‌شود که نوع بالگرد را شناسایی کند
    return "Type A"  # به صورت فرضی نوع A را برمی‌گرداند

# باز کردن دوربین
cap = cv2.VideoCapture(0)

# موقعیت قبلی بالگرد و زمان قبلی
prev_pos = None
prev_time = None

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # شناسایی بالگرد در فریم
    helicopter_pos = detect_helicopter(frame)
    
    if helicopter_pos is not None:
        # نمایش بالگرد شناسایی شده در تصویر
        x, y, w, h = helicopter_pos
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        
        # محاسبه سرعت در صورتی که موقعیت قبلی موجود باشد
        current_time = time.time()
        if prev_pos is not None and prev_time is not None:
            speed = calculate_speed(prev_pos, helicopter_pos, current_time - prev_time)
            cv2.putText(frame, f"Speed: {speed:.2f} pixels/sec", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
        
        # بروزرسانی موقعیت و زمان قبلی
        prev_pos = helicopter_pos
        prev_time = current_time

        # شناسایی نوع بالگرد
        helicopter_type = identify_helicopter()
        cv2.putText(frame, f"Helicopter Type: {helicopter_type}", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

    # نمایش فریم
    cv2.imshow("Helicopter Detection", frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()