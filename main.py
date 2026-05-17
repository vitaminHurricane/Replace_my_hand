from pynput import mouse
from pynput import keyboard
from pynput.keyboard import Key, Controller
import pyautogui as gui
import os
import time

locating_flag = False
start_flag = False
break_flag = False
new_line_flag = True

pause_time = 0.02

def click(x, y, button, press):
    global locating_flag
    if button == mouse.Button.left and press == True:
        if locating_flag == False:
            locating_flag = True
            print('已选定写入位置, 按下enter开始写入', end = '\n')
        else:
            print('重新选定写入位置, 按下enter开始写入', end = '\n')

def key_press(key):
    global locating_flag, start_flag, break_flag
    if key == keyboard.Key.enter:
        if locating_flag == True and start_flag == False:
            start_flag = True
            print('开始写入内容', end = '\n')
    elif key == keyboard.Key.esc:
        break_flag = True
        if start_flag == False:
            print('检测到按下esc, 将退出脚本', end = '\n')
        else:
            start_flag = False
            print('')
            print('已终止写入', end = '\n')

listener_m = mouse.Listener(on_click = click)
listener_k = keyboard.Listener(on_press = key_press)
my_hand = Controller()

def main():
    pwd = os.path.dirname(os.path.abspath(__file__))
    listener_m.start()
    listener_k.start()

    while True:
        global start_flag, new_line_flag
        write_list = []
        cur_char, pre_char = '', ''

        if start_flag == True:
            with open(pwd + '/to_write.txt', 'r', encoding = 'utf-8') as temp:
                write_list = temp.readlines()
            for line in range(0, len(write_list), 1):
                if break_flag:
                    break
                write_buffer = write_list[line]
                for index in range(0, len(write_buffer), 1):
                    if break_flag:
                        break
                    pre_char = cur_char
                    cur_char = write_buffer[index]
            #============================检测到中文时输出问号============================#
                    if is_chinese_char(cur_char):   
                        my_hand.press('?')
                        time.sleep(pause_time)
            #===============================其他字符处理================================#
                    else:                           
                        if MODE == 1:
                            if new_line_flag:   #新行刚开始
                                if cur_char == ' ':
                                    pass
                                elif cur_char == '}' or cur_char == ']' or cur_char == ')':
                                    my_hand.press(Key.down)
                                    time.sleep(pause_time) 
                                    new_line_flag = False
                                else:
                                    if cur_char != '\n':
                                        my_hand.press(cur_char)
                                        time.sleep(pause_time) 
                                        new_line_flag = False
                                    else:
                                        my_hand.press(Key.enter)
                                        time.sleep(pause_time) 
                            else:             #正常写后续内容
                                if cur_char == '\n':
                                    my_hand.press(Key.enter)
                                    new_line_flag = True
                                    time.sleep(pause_time)
                                elif cur_char == '}' or cur_char == ']' or cur_char == ')':
                                    my_hand.press(Key.right)
                                    time.sleep(pause_time)
                                else:
                                    my_hand.press(cur_char)
                                    time.sleep(pause_time)
                        elif MODE == 0:
                            if cur_char == '\n':
                                my_hand.press(Key.enter)
                                time.sleep(pause_time)
                            else:
                                my_hand.press(cur_char)
                                time.sleep(pause_time)
            print('')
            if (not break_flag) :
                print('已在指定位置写入内容', end = '\n')
            start_flag = False
        
        if break_flag:
            print('已退出脚本', end = '\n')
            break

def is_chinese_char(c):
    return '\u4e00' <= c <= '\u9fa5'

if __name__ == '__main__':
    MODE = 1
    main()


