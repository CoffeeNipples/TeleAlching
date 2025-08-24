# WHEN ALCHING DONT RECLICK!!
import pyautogui as cl
import time
import sys
import random as r

end_time = time.time() + r.uniform(1800, 3400)
cl.press('f2')
start = True
counter = 0

def human_wiggle(x, y):
    wiggle_x = r.uniform(-1.1,1.2)
    wiggle_y = r.uniform(-1.1,1.2)
    cl.moveTo(x+wiggle_x, y+wiggle_y, duration=r.uniform(0.1, 0.5))
    time.sleep(r.uniform(0.01, 0.08))
    cl.click()
    time.sleep(r.uniform(0.01, 0.04))
    if r.randint(1,5) == 2:
       cl.click()

def timed_wiggle(x, y, dur):
    wiggle_x = r.uniform(-1.1, 1.2)
    wiggle_y = r.uniform(-1.1, 1.2)
    cl.moveTo(x+wiggle_x, y+wiggle_y, duration=dur)

def logout():

    log_x = r.uniform(985, 1007)
    log_y = r.uniform(754, 782)

    log2_x = r.uniform(900, 1075)
    log2_y = r.uniform(753, 782)

    time.sleep(r.uniform(3, 5))
    timed_wiggle(log_x, log_y, r.uniform(1, 1.5))

    time.sleep(r.uniform(2, 3))
    timed_wiggle(log2_x, log2_y, r.uniform(0.8, 1.2))

def login():

    login_x = r.uniform(453,744)
    login_y = r.uniform(400, 469)

    play_x = r.uniform(458, 738)
    play_y = r.uniform(500, 594)

    time.sleep(r.uniform(3, 5))
    timed_wiggle(login_x, login_y, r.uniform(1, 1.5))

    time.sleep(r.uniform(2, 3))
    timed_wiggle(play_x, play_y, r.uniform(0.8, 1.2))
if __name__ == "__main__":
    count = 0

    while True:

        cammy_x = r.randint(1061, 1076)
        cammy_y = r.randint(468, 482)

        alch_x = r.randint(865, 885)
        alch_y = r.randint(538, 548)

        item_x = r.randint(879, 903)
        item_y = r.randint(533, 558)

        if start:
            human_wiggle(cammy_x, cammy_y)
            cl.click()
            cl.press('f2')
            start = False

        cl.moveTo(cammy_x, cammy_y)
        human_wiggle(cammy_x, cammy_y)

        time.sleep(r.uniform(0.5, 2))

        cl.moveTo(alch_x, alch_y)
        human_wiggle(alch_x, alch_y)

        time.sleep(r.uniform(0.3, 0.6))

        cl.moveTo(item_x, item_y)
        human_wiggle(item_x, item_y)
        time.sleep(r.uniform(0.5, 0.9))
        cl.press('f2')

        time.sleep(r.uniform(0.8, 1.2))

        if r.randint(1, 50) == 5:
            time.sleep(r.uniform(5,20))

        count += 1
        print(count)

        if count >= 4000:
            logout()
            time.sleep(r.uniform(280, 340))
            login()
            count = 0
            
            











