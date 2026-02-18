import machine
import st7789py as st7789
import time

# 1. EKRAN ARKA IŞIĞINI AÇ (GPIO 15)
# Bu pin HIGH olmazsa ekran karanlık kalır.
backlight = machine.Pin(15, machine.Pin.OUT)
backlight.value(1)

# 2. SPI BAĞLANTISI (ESP32-S3 Standart Pinleri)
spi = machine.SPI(
    1,
    baudrate=40000000,
    polarity=1,
    phase=1,
    sck=machine.Pin(18),
    mosi=machine.Pin(19)
)

# 3. EKRAN KURULUMU
# S3-LCD modellerinde çözünürlük genelde 170x320'dir.
display = st7789.ST7789(
    spi,
    170,
    320,
    reset=machine.Pin(12, machine.Pin.OUT),
    dc=machine.Pin(13, machine.Pin.OUT),
    cs=machine.Pin(10, machine.Pin.OUT),
    rotation=1  # Yatay mod için 1 veya 3 kullanabilirsin
)

# 4. EKRANI BAŞLAT VE YAZI YAZ
display.init()
display.fill(st7789.BLACK)  # Ekranı temizle (Siyah yap)

# Renkler: WHITE, RED, GREEN, BLUE, YELLOW vb. kullanılabilir.
# display.text(font, "Metin", X koordinatı, Y koordinatı, Renk)
display.text(None, "MERHABA", 50, 70, st7789.WHITE)
display.text(None, "ESP32-S3 LCD", 50, 100, st7789.YELLOW)

print("Ekrana yazi yazdirildi!")