import math
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
  result = None
  selected_menu = request.form.get("menu", "1")

  if request.method == "POST":
    try:
      menu = request.form.get("menu")

      if menu == "1":  # พื้นที่สี่เหลี่ยม
        l = float(request.form.get("val1", 0))
        w = float(request.form.get("val2", 0))
        result = f"พื้นที่ของสี่เหลี่ยม = {l * w:,.2f}"

      elif menu == "2":  # พื้นที่สามเหลี่ยม (แก้สูตรให้ถูกต้อง)
        b = float(request.form.get("val1", 0))
        h = float(request.form.get("val2", 0))
        result = f"พื้นที่ของสามเหลี่ยม = {0.5 * b * h:,.2f}"

      elif menu == "3":  # พื้นที่วงกลม
        r = float(request.form.get("val1", 0))
        result = f"พื้นที่ของวงกลม = {math.pi * r**2:,.2f}"

      elif menu == "4":  # Gay Detective
        people = float(request.form.get("val1", 0))
        result = f"จำนวนเกย์ในกลุ่ม = {int(people // 2)} คน"

      elif menu == "5":  # พื้นที่สี่เหลี่ยมคางหมู
        h = float(request.form.get("val1", 0))
        p1 = float(request.form.get("val2", 0))
        p2 = float(request.form.get("val3", 0))
        result = f"พื้นที่สี่เหลี่ยมคางหมู = {0.5 * h * (p1 + p2):,.2f}"

      elif menu == "6":  # หาเปอร์เซ็นต์
        part = float(request.form.get("val1", 0))
        total = float(request.form.get("val2", 0))
        if total == 0:
          result = "Error: ตัวหารต้องไม่เป็น 0"
        else:
          result = f"คิดเป็น {(part / total) * 100:.2f}%"

      elif menu == "7":  # เซนติเมตรเป็นกิโลเมตร
        cm = float(request.form.get("val1", 0))
        result = f"{cm:,.2f} เซนติเมตร = {cm / 100000:g} กิโลเมตร"

      elif menu == "8":  # เซนติเมตรเป็นมิลลิเมตร
        cm = float(request.form.get("val1", 0))
        result = f"{cm:,.2f} เซนติเมตร = {cm * 10:,.2f} มิลลิเมตร"

      elif menu == "9":  # เลขคู่เลขคี่
        num = int(float(request.form.get("val1", 0)))
        status = "เป็นเลขคู่ (Even)" if num % 2 == 0 else "เป็นเลขคี่ (Odd)"
        result = f"ตัวเลข {num} -> {status}"

      elif menu == "10":  # องศา C เป็น F
        c = float(request.form.get("val1", 0))
        f = c * 9 / 5 + 32
        result = f"{c}°C = {f:.2f}°F"

      elif menu == "11":  # หาจำนวนเฉพาะ (แก้บั๊ก Loop ให้ครบถ้วน)
        num = int(float(request.form.get("val1", 0)))
        if num <= 1:
          result = f"{num} ไม่ใช่จำนวนเฉพาะ"
        else:
          is_prime = True
          for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
              is_prime = False
              break
          result = (
              f"{num} เป็นจำนวนเฉพาะ"
              if is_prime
              else f"{num} ไม่ใช่จำนวนเฉพาะ"
          )

      elif menu == "12":  # ความเร็วลม
        dist = float(request.form.get("val1", 0))
        time = float(request.form.get("val2", 0))
        if time <= 0:
          result = "Error: เวลาต้องมากกว่า 0 วินาที"
        else:
          ms = dist / time
          kmh = ms * 3.6
          result = f"ความเร็วลม = {ms:.2f} m/s ({kmh:.2f} km/h)"

      elif menu == "13":  # ความเร็วของเสียง
        temp = float(request.form.get("val1", 0))
        speed = 331 + (0.6 * temp)
        result = f"ความเร็วเสียงที่ {temp}°C = {speed:.2f} m/s"

      elif menu == "14":  # ความเร็วของแสง
        freq = float(request.form.get("val1", 0))
        wave = float(request.form.get("val2", 0))
        result = f"ความเร็วแสง = {freq * wave:.2e} m/s"

      elif menu == "15":  # ความเร็วของม้า
        km = float(request.form.get("val1", 0))
        mins = int(float(request.form.get("val2", 0)))
        secs = float(request.form.get("val3", 0))
        total_hours = (mins * 60 + secs) / 3600
        if total_hours <= 0:
          result = "Error: เวลาต้องมากกว่า 0"
        else:
          result = f"ความเร็วเฉลี่ยของม้าแข่ง = {km / total_hours:.2f} km/h"

    except ValueError:
      result = "Error: กรุณากรอกข้อมูลเป็นตัวเลขที่ถูกต้อง"

  return render_template(
      "index.html", result=result, selected_menu=selected_menu
  )


if __name__ == "__main__":
  app.run(debug=True)