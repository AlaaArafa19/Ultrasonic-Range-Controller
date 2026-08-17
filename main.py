from machine import Pin, ADC
import time

# تعريف دبابيس الـ Ultrasonic
trig = Pin(2, Pin.OUT)
echo = Pin(3, Pin.IN)

# تعريف دبوس الـ Potentiometer (ADC0)
pot = ADC(Pin(26))

def get_distance():
    # إرسال نبضة Trigger
    trig.value(0)
    time.sleep_us(2)
    trig.value(1)
    time.sleep_us(10)
    trig.value(0)
    
    # قياس زمن النبضة
    while echo.value() == 0:
        pulse_start = time.ticks_us()
    while echo.value() == 1:
        pulse_end = time.ticks_us()
        
    pulse_duration = time.ticks_diff(pulse_end, pulse_start)
    # حساب المسافة بالسنتيمتر
    distance = (pulse_duration * 0.0343) / 2
    return distance

while True:
    # قراءة الـ Potentiometer لتحديد الـ Span (قيمة من 0 لـ 65535 تحول لمسافة 0-400 سم)
    pot_raw = pot.read_u16()
    span_threshold = (pot_raw / 65535.0) * 400
    
    # قياس المسافة الحالية
    dist = get_distance()
    
    # تسجيل الـ Log فقط إذا كانت المسافة أقل من الـ Span
    if dist < span_threshold:
        print(f"[LOG] Distance: {dist:.1f} cm (Less than Span Limit: {span_threshold:.1f} cm)")
    else:
        print(f"Ignored: {dist:.1f} cm exceeds span ({span_threshold:.1f} cm)")
        
    time.sleep(1)