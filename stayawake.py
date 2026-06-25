import pyautogui as _p
import time as _t
import sys

try:
    while True:
        _p.moveRel(1, 0, duration=0.2)
        _p.moveRel(-1, 0, duration=0.2)

        _p.press('shift')

        print("A.S...")

        _t.sleep(150)

except _p.FailSafeException:
    print("⚠️ FAILSAFE!")

    # Alerta sonoro (Windows)
    try:
        import winsound
        for i in range(3):
            winsound.Beep(440, 1000)  # freq, dura
            winsound.Beep(494, 1000)
    except:
        print("Error som.")

    input("ENTER to close...")
    sys.exit()

except Exception as e:
    print(f"Error: {e}")

    try:
        import winsound
        winsound.Beep(800, 1500)
    except:
        pass
        sys.exit()
    input("ENTER to close...")
