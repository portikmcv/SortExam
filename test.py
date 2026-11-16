import customtkinter as ctk

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("green")

class ModernApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("โปรแกรมจัดการระบบอัจฉริยะ")
        self.geometry("700x450")
        
        # สร้าง Layout หลักแบ่งเป็น 2 ฝั่ง (ซ้าย: เมนูควบคุม, ขวา: พื้นทำงานหลัก)
        self.setup_sidebar()
        self.setup_main_area()

    def setup_sidebar(self):
        # Sidebar Frame ด้านซ้าย
        self.sidebar = ctk.CTkFrame(self, width=180, corner_radius=0)
        self.sidebar.pack(side="left", fill="y")
        
        lbl = ctk.CTkLabel(self.sidebar, text="🛠️ Control Hub", font=("Arial", 16, "bold"))
        lbl.pack(padx=20, pady=30)
        
        # ปุ่มควบคุมกลางใน Sidebar
        self.action_btn = ctk.CTkButton(self.sidebar, text="รีเฟรชข้อมูล", command=self.on_refresh)
        self.action_btn.pack(padx=20, pady=10)

    def setup_main_area(self):
        # Main Area ใช้ Tabview เพื่อแบ่งหน้าย่อยข้างใน
        self.tabview = ctk.CTkTabview(self)
        self.tabview.pack(side="right", fill="both", expand=True, padx=15, pady=15)
        
        # สร้างแท็บย่อย
        tab_editor = self.tabview.add("ตัวแก้ไขโค้ด")
        tab_logs = self.tabview.add("บันทึกระบบ (Logs)")
        
        # เนื้อหาในแท็บตัวแก้ไข
        self.textbox = ctk.CTkTextbox(tab_editor, width=450, height=300)
        self.textbox.pack(padx=10, pady=10, fill="both", expand=True)
        self.textbox.insert("0.0", "# เขียนโค้ดหรือบันทึกข้อความที่นี่...\nprint('Hello CustomTkinter!')")
        
        # เนื้อหาในแท็บ Logs
        self.log_label = ctk.CTkLabel(tab_logs, text="[INFO] ระบบทำงานปกติ\n[INFO] เชื่อมต่อฐานข้อมูลสำเร็จ", justify="left")
        self.log_label.pack(padx=20, pady=20, anchor="nw")

    def on_refresh(self):
        # ตัวอย่างฟังก์ชันเมื่อกดปุ่มรีเฟรช
        self.textbox.insert("end", "\n[INFO] รีเฟรชข้อมูลเรียบร้อยแล้ว!")

if __name__ == "__main__":
    app = ModernApp()
    app.mainloop()