import keyboard
import threading
import time
import tkinter as tk

class StrafeListener:
    def __init__(self, strafe_timing_ms=100, gui_callback=None):
        self.strafe_timing = strafe_timing_ms / 1000.0
        self.is_active = False
        self.is_running = False
        self.w_pressed = False
        self.shift_pressed = False
        self.strafe_thread = None
        self.strafe_active = False
        self.gui_callback = gui_callback
        self.lock = threading.Lock()
        
    def start(self):
        if self.is_running:
            return
        self.is_running = True
        self.is_active = True
        keyboard.add_hotkey('f2', self.activate)
        keyboard.add_hotkey('f3', self.deactivate)
        keyboard.on_press(self._on_key_press)
        keyboard.on_release(self._on_key_release)
        
    def activate(self):
        if not self.is_running:
            return
        self.is_active = True
        if self.gui_callback:
            self.gui_callback(True)
        
    def deactivate(self):
        if not self.is_running:
            return
        self.is_active = False
        self._stop_strafe()
        if self.gui_callback:
            self.gui_callback(False)
        
    def stop(self):
        self.is_running = False
        self.is_active = False
        self._stop_strafe()
        keyboard.unhook_all()
        if self.gui_callback:
            self.gui_callback(False)
        
    def set_strafe_timing(self, timing_ms):
        self.strafe_timing = timing_ms / 1000.0
        
    def _on_key_press(self, event):
        if not self.is_active:
            return
        key_name = event.name.lower()
        
        if key_name == 'w':
            with self.lock:
                self.w_pressed = True
            self._check_strafe_condition()
        elif key_name in ['left shift', 'right shift', 'shift']:
            with self.lock:
                self.shift_pressed = True
            self._check_strafe_condition()
        elif key_name in ['a', 'd'] and self.strafe_active:
            keyboard.release(key_name)
        elif key_name == 'space' and self.strafe_active:
            keyboard.press('space')
            
    def _on_key_release(self, event):
        if not self.is_active:
            return
        key_name = event.name.lower()
        
        if key_name == 'w':
            with self.lock:
                self.w_pressed = False
            self._stop_strafe()
        elif key_name in ['left shift', 'right shift', 'shift']:
            with self.lock:
                self.shift_pressed = False
            self._stop_strafe()
            
    def _check_strafe_condition(self):
        with self.lock:
            w = self.w_pressed
            shift = self.shift_pressed
            active = self.strafe_active
        
        if active:
            if self.strafe_thread is None or not self.strafe_thread.is_alive():
                with self.lock:
                    self.strafe_active = False
                active = False
        
        if w and shift and not active:
            self._start_strafe()
            
    def _start_strafe(self):
        if self.strafe_active:
            return
        self.strafe_active = True
        self.strafe_thread = threading.Thread(target=self._strafe_loop, daemon=True)
        self.strafe_thread.start()
        
    def _stop_strafe(self):
        if not self.strafe_active:
            return
        keyboard.release('space')
        self.strafe_active = False
        keyboard.release('a')
        keyboard.release('d')
        if self.strafe_thread and self.strafe_thread.is_alive():
            self.strafe_thread.join(timeout=0.1)
            
    def _strafe_loop(self):
        keyboard.press('space')
        space_held_by_script = True
        last_space_press_iteration = 0
        current_key = 'a'
        keyboard.press(current_key)
        iteration = 0
        w_false_polls = 0
        shift_false_polls = 0
        
        try:
            while True:
                with self.lock:
                    w_flag = self.w_pressed
                    shift_flag = self.shift_pressed
                    active = self.strafe_active
                
                w_actually_pressed = keyboard.is_pressed('w')
                shift_actually_pressed = keyboard.is_pressed('left shift') or keyboard.is_pressed('right shift')
                
                if not w_actually_pressed and w_flag:
                    w_false_polls += 1
                    if w_false_polls >= 3:
                        with self.lock:
                            self.w_pressed = False
                        w_false_polls = 0
                        if not shift_flag:
                            with self.lock:
                                if self.strafe_active:
                                    self.strafe_active = False
                elif w_actually_pressed:
                    w_false_polls = 0
                    if not w_flag:
                        with self.lock:
                            self.w_pressed = True
                        self._check_strafe_condition()
                
                if not shift_actually_pressed and shift_flag:
                    shift_false_polls += 1
                    if shift_false_polls >= 3:
                        with self.lock:
                            self.shift_pressed = False
                        shift_false_polls = 0
                        if not w_flag:
                            with self.lock:
                                if self.strafe_active:
                                    self.strafe_active = False
                elif shift_actually_pressed:
                    shift_false_polls = 0
                    if not shift_flag:
                        with self.lock:
                            self.shift_pressed = True
                        self._check_strafe_condition()
                
                w = w_flag
                shift = shift_flag
                
                if not (active and w and shift):
                    with self.lock:
                        self.strafe_active = False
                    break
                
                if active and space_held_by_script:
                    if iteration - last_space_press_iteration >= 20:
                        with self.lock:
                            if self.strafe_active:
                                keyboard.press('space')
                                last_space_press_iteration = iteration
                            else:
                                space_held_by_script = False
                elif not active:
                    space_held_by_script = False
                
                keyboard.release(current_key)
                current_key = 'd' if current_key == 'a' else 'a'
                keyboard.press(current_key)
                iteration += 1
                time.sleep(self.strafe_timing)
                
        finally:
            space_held_by_script = False
            keyboard.release('a')
            keyboard.release('d')
            keyboard.release('space')


class StrafeGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Strafe Listener")
        self.root.geometry("300x200")
        self.root.resizable(False, False)
        
        self.listener = StrafeListener(strafe_timing_ms=100, gui_callback=self.update_status)
        self.listener.start()
        
        self.status_label = tk.Label(self.root, text="Status: ACTIVE", font=("Arial", 12, "bold"), fg="green")
        self.status_label.pack(pady=20)
        
        instructions = tk.Label(self.root, text="F2: Activate | F3: Deactivate\nHold Shift+W to strafe", font=("Arial", 9))
        instructions.pack(pady=10)
        
        timing_frame = tk.Frame(self.root)
        timing_frame.pack(pady=10)
        
        tk.Label(timing_frame, text="Strafe Timing (ms):", font=("Arial", 9)).pack(side=tk.LEFT, padx=5)
        
        self.timing_var = tk.StringVar(value="100")
        timing_entry = tk.Entry(timing_frame, textvariable=self.timing_var, width=10)
        timing_entry.pack(side=tk.LEFT, padx=5)
        
        update_btn = tk.Button(timing_frame, text="Update", command=self.update_timing)
        update_btn.pack(side=tk.LEFT, padx=5)
        
        close_btn = tk.Button(self.root, text="Close", command=self.on_closing, width=15)
        close_btn.pack(pady=20)
        
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
    def update_status(self, is_active):
        if is_active:
            self.status_label.config(text="Status: ACTIVE", fg="green")
        else:
            self.status_label.config(text="Status: INACTIVE", fg="red")
            
    def update_timing(self):
        try:
            timing_ms = int(self.timing_var.get())
            if timing_ms > 0:
                self.listener.set_strafe_timing(timing_ms)
                print(f"Strafe timing updated to {timing_ms}ms")
            else:
                print("Timing must be greater than 0")
        except ValueError:
            print("Please enter a valid number")
            
    def on_closing(self):
        self.listener.stop()
        self.root.destroy()
        
    def run(self):
        self.root.mainloop()


def main():
    app = StrafeGUI()
    app.run()


if __name__ == "__main__":
    main()
