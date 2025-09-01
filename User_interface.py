

import tkinter as tk
from threading import Thread
from tkinter import ttk, messagebox
from typing import Optional, Union

from selenium.webdriver.ie.webdriver import WebDriver

from file import my_func
import traceback
import threading

from src.driver_file import Driver

drv: Optional[WebDriver] = None
task_thread: Optional[Thread] = None


def on_submit():
    global task_thread
    val1 = entry1.get().strip()
    val2 = entry2.get().strip()
    val3 = entry3.get().strip()
    val4 = entry4.get().strip()
    if val4 == '':
        val4 = 2
    else:
        val4 = int(entry4.get().strip())
    selected_option = dropdown.get()


    def run_task():
        global drv
        try:
            drv = Driver.driver_headless()
            my_func(val1, val2, selected_option, val3, val4 * 60, driver=drv)
        except Exception as e:
            error_text = traceback.format_exc()
            # print(f"\033[91m{error_text}\033[0m")
            # messagebox.showerror("Սխալ", f"Սխալ տեղի ունեցավ՝ {error_text}")
            pass

    task_thread = threading.Thread(target=run_task, daemon=True)
    task_thread.start()

root = tk.Tk()
root.title("Գրանցման տվյալներ")



# Սոցքարտի համար
tk.Label(root, text="Սոցքարտի համար:").grid(row=0, column=0, padx=10, pady=5, sticky="e")
entry1 = tk.Entry(root)
entry1.grid(row=0, column=1, padx=10, pady=5)

# Հեռախոսի համար
tk.Label(root, text="Հեռախոսի համար:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
entry2 = tk.Entry(root)
entry2.grid(row=1, column=1, padx=10, pady=5)

# Էլ․ հասցե
tk.Label(root, text="Էլ․ հասցե։").grid(row=2, column=0, padx=10, pady=5, sticky="e")
entry3 = tk.Entry(root)
entry3.grid(row=2, column=1, padx=10, pady=5)

# Dropdown
tk.Label(root, text="Ընտրեք բաժինը:").grid(row=3, column=0, padx=10, pady=5, sticky="e")
options = ["", "Երևան", "Գյումրի", "Վանաձոր", "Նոր գյուղ", "Արարատ", "Աշտարակ",
           "Կապան", "Իջևան", "Սևան", "Մարտունի", "Գորիս", "Եղեգնաձոր"]
dropdown = ttk.Combobox(root, values=options, state="readonly")
dropdown.current(0)
dropdown.grid(row=3, column=1, padx=10, pady=5)
tk.Label(root, text="Թարմացման ինտերվալ (րոպե)").grid(row=4, column=0, padx=10, pady=5, sticky='e')
entry4 = tk.Entry(root)
entry4.grid(row=4, column=1, padx=10, pady=5)
# Submit Button
submit_btn = tk.Button(root, text="Ուղարկել", command=on_submit)
submit_btn.grid(row=5, columnspan=2, pady=15)

def on_close():
    if messagebox.askokcancel("Quit", "Do you really want to quit?"):
        try:
            if drv is not None:
                drv.quit()
        except Exception:
            pass
        root.destroy()

def on_stop():
    if messagebox.askokcancel("Stop", "Do you really want to stop?"):
        try:
            if drv is not None:
                drv.close()
        except Exception:
            print('The window was not closed')
            pass

stop_button = tk.Button(root, text="Կանգնեցնել", command=on_stop)
stop_button.grid(row=6, columnspan=2, pady=15)
root.protocol("WM_DELETE_WINDOW", on_close)


root.mainloop()
