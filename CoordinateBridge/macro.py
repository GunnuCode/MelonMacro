import SocketRecieve as sr
import keyboard
import pyautogui
import asyncio
import math

en = False
inputs_held = False
last_x = 0.0
x1, z1 = 51, -144 # change to right ones later
key = "h"

def toggle():
    global en
    en = not en
    print("Enabled:", en)


keyboard.add_hotkey(key, toggle)

def stop_inputs():
    pyautogui.mouseUp(button="left")
    pyautogui.keyUp("w")
    pyautogui.keyUp("a")
    pyautogui.keyUp("d")






async def traveling(last_x):
    while math.ceil(sr.coordinates["x"]) == last_x:
        if keyboard.is_pressed(key):
            stop_inputs()
            raise SystemExit
        await asyncio.sleep(0.25)



async def macro():
    while True:

        if en:
            await asyncio.sleep(1.5) 
            print(
                "Enabled:",
                sr.coordinates["x"],
                sr.coordinates["y"],
                sr.coordinates["z"]
            )

            #MACRO START

            pyautogui.keyDown("w")
            await asyncio.sleep(.05)
            pyautogui.keyDown("a")
            await asyncio.sleep(.1)
            pyautogui.mouseDown(button="left")

            last_x = math.ceil(sr.coordinates["x"])

            ####### MAIN LOOP #######

            while True:
                await traveling(last_x)

                if sr.coordinates["z"] > -49: # LEFT BOUND COORDS OF FARM
                    await asyncio.sleep(.5)

                    if keyboard.is_pressed(key):
                        stop_inputs()
                        raise SystemExit
                    else:
                        pyautogui.keyUp("a")
                        pyautogui.keyDown("d")

                last_x = math.ceil(sr.coordinates["x"])

                await traveling(last_x)

                if sr.coordinates["z"] < -141: # RIGHT BOUND COORDS OF FARM
                    
                    await asyncio.sleep(.35)

                    if sr.coordinates["z"] < -143: #WALK BACK COORDS

                        pyautogui.keyUp("w")
                        pyautogui.keyUp("d")
                        pyautogui.mouseUp(button="left")
                        pyautogui.keyDown("s")

                        while math.ceil(sr.coordinates["x"]) < 143:
                            await asyncio.sleep(.25)

                            if keyboard.is_pressed(key):
                                stop_inputs()
                                raise SystemExit

                        pyautogui.keyUp("s")
                        pyautogui.keyDown("a")
                        await asyncio.sleep(.1)
                        pyautogui.keyDown("w")
                        pyautogui.mouseDown(button="left")

                    else:    
                        if keyboard.is_pressed(key):
                            stop_inputs()
                            raise SystemExit
                        else:
                            pyautogui.keyUp("d")
                            pyautogui.keyDown("a")




        elif not en:
            print("Disabled")

            await asyncio.sleep(0.1)


async def main():
    try:
        await asyncio.gather(
            sr.receive_coordinates(),
            macro()
        )

    finally:
        # Always release inputs if the program exits
        stop_inputs()


asyncio.run(main())
