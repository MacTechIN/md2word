import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import threading
from converter import convert_md_to_docx
import os

class MdToWordApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Markdown to Word Converter")
        self.root.geometry("600x500")
        
        # Configure grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(1, weight=1)
        
        # Header
        header_frame = tk.Frame(self.root)
        header_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=10)
        
        tk.Label(header_frame, text="Markdown 입력 또는 파일 업로드", font=("Arial", 12, "bold")).pack(side=tk.LEFT)
        tk.Button(header_frame, text="파일 불러오기 (.md)", command=self.load_file).pack(side=tk.RIGHT)
        
        # Text Area
        self.text_area = scrolledtext.ScrolledText(self.root, wrap=tk.WORD, font=("Consolas", 10))
        self.text_area.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 10))
        
        # Footer (Action Buttons)
        footer_frame = tk.Frame(self.root)
        footer_frame.grid(row=2, column=0, sticky="ew", padx=10, pady=10)
        
        self.status_label = tk.Label(footer_frame, text="준비됨", fg="gray")
        self.status_label.pack(side=tk.LEFT)
        
        tk.Button(footer_frame, text="Word로 변환 및 저장", command=self.save_and_convert, bg="#007bff", fg="white", font=("Arial", 10, "bold")).pack(side=tk.RIGHT)

    def load_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("Markdown Files", "*.md"), ("Text Files", "*.txt"), ("All Files", "*.*")])
        if file_path:
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()
                    self.text_area.delete("1.0", tk.END)
                    self.text_area.insert("1.0", content)
                self.status_label.config(text=f"파일 로드됨: {os.path.basename(file_path)}")
            except Exception as e:
                messagebox.showerror("오류", f"파일을 읽을 수 없습니다: {e}")

    def save_and_convert(self):
        md_content = self.text_area.get("1.0", tk.END).strip()
        if not md_content:
            messagebox.showwarning("경고", "변환할 내용이 없습니다.")
            return
            
        file_path = filedialog.asksaveasfilename(defaultextension=".docx", filetypes=[("Word Documents", "*.docx")])
        if file_path:
            self.status_label.config(text="변환 중...")
            # Threading to not freeze UI
            threading.Thread(target=self.run_conversion, args=(md_content, file_path)).start()

    def run_conversion(self, md_text, output_path):
        success = convert_md_to_docx(md_text, output_path)
        if success:
            self.root.after(0, lambda: self.status_label.config(text="변환 완료!"))
            self.root.after(0, lambda: messagebox.showinfo("성공", "변환이 완료되었습니다."))
        else:
            self.root.after(0, lambda: self.status_label.config(text="변환 실패"))
            self.root.after(0, lambda: messagebox.showerror("실패", "변환 중 오류가 발생했습니다."))

if __name__ == "__main__":
    root = tk.Tk()
    app = MdToWordApp(root)
    root.mainloop()
