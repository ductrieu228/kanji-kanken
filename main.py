import json,sys,os
import random
import re
import copy
import unicodedata
import tkinter as tk
from tkinter import messagebox, simpledialog, ttk

def resource_path(relative_path):
    """Lấy path đúng kể cả khi đã đóng gói .exe"""
    try:
        base_path = sys._MEIPASS  # PyInstaller tạo ra
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)
def load_data(filename):
    with open(resource_path(filename), encoding='utf-8') as f:
        data = json.load(f)
        for i, entry in enumerate(data, start=1):
            entry["id"] = i
        return data


def normalize_text(text):
    return re.sub(r'\s+', ' ', text.strip().lower())


def normalize_japanese(text):
    text = re.sub(r'\s+', '', text.strip())  # remove spaces
    text = unicodedata.normalize('NFKC', text)  # unicode normalize
    return text


def smart_match(answer, user_input):
    answer_norm = normalize_japanese(answer)
    user_norm = normalize_japanese(user_input)
    answer_kanji_only = re.sub(r'([一-龯])[ぁ-んァ-ン]+', r'\1', answer_norm)
    answer_kana_only = ''.join(re.findall(r'[ぁ-んァ-ン]+', answer_norm))

    return (
        user_norm == answer_norm or
        user_norm == answer_kanji_only or
        user_norm == answer_kana_only
    )


def smart_match_vietnamese(answer, user_input):
    def normalize(text):
        text = text.lower()
        text = re.sub(r'[^\w\s]', '', text)
        text = re.sub(r'\s+', ' ', text).strip()
        return text

    answer_norm = normalize(answer)
    user_norm = normalize(user_input)
    answer_parts = re.split(r'[,\-]', answer)
    answer_parts = [normalize(p) for p in answer_parts if p.strip()]

    return normalize(user_input) in answer_parts


class KanjiGameGUI:
    def __init__(self, master, data):
        self.master = master
        self.master.title("🎌 Game đoán Kanji - Nghĩa tiếng Việt")

        self.full_data = data
        self.data = self.ask_range(data)
        if not self.data:
            messagebox.showinfo("Thông báo", "Không có dữ liệu hợp lệ.")
            master.destroy()
            return

        self.remaining_entries = self.data.copy()
        random.shuffle(self.remaining_entries)
        self.current_entry = None
        self.ask_kanji = True

        self.setup_ui()
        self.next_question()
        self.entry_answer.focus_force()

    def ask_range(self, data):
      max_id = len(data)
      self.result_data = None

      def ask_start():
          start = simpledialog.askinteger(
              "Phạm vi ôn tập", f"Nhập số bắt đầu (1 - {max_id}):",
              minvalue=1, maxvalue=max_id
          )
          if start is None:
              self.result_data = data
              return

          def ask_end():
              end = simpledialog.askinteger(
                  "Phạm vi ôn tập", f"Nhập số kết thúc ({start} - {max_id}):",
                  minvalue=start, maxvalue=max_id
              )
              if end is None:
                  self.master.after(100, ask_start)
                  return
              if start <= end <= max_id:
                  self.result_data = [item for item in data if start <= item["id"] <= end]
              else:
                  self.master.after(100, ask_start)

          self.master.after(100, ask_end)

      self.master.after(0, ask_start)

      # Chờ cho tới khi self.result_data được set
      while self.result_data is None:
          self.master.update()
          self.master.update_idletasks()
      
      return self.result_data

    def setup_ui(self):
      self.top_frame = ttk.Frame(self.master)
      self.top_frame.pack(fill=tk.X, pady=5)
      self.btn_reset = ttk.Button(
          self.top_frame, text="Chọn lại phạm vi (Ctrl + N)", command=self.reset_game)
      self.btn_reset.pack(side=tk.RIGHT, padx=10)
      self.btn_next = ttk.Button(
          self.top_frame, text="Câu hỏi tiếp theo (>)", command=self.next_question)
      self.btn_next.pack(side=tk.RIGHT, padx=10)

      self.label_question = ttk.Label(
          self.master, text="", font=("Arial", 20), wraplength=500, anchor="center", justify="center")
      self.label_question.pack(pady=20)

      self.entry_answer = ttk.Entry(self.master, font=("Arial", 16), width=50)
      self.entry_answer.pack(pady=10)
      self.entry_answer.bind("<Return>", self.check_answer)

      self.btn_submit = ttk.Button(
          self.master, text="✅ Trả lời", command=self.check_answer)
      self.btn_submit.pack(pady=10)
      
      self.label_feedback = ttk.Label(
          self.master, text="", font=("Arial", 14), foreground="blue", wraplength=500)
      self.label_feedback.pack(pady=10)

      self.btn_quit = ttk.Button(self.master, text="❌ Thoát", command=self.master.quit)
      self.btn_quit.pack(side=tk.RIGHT,pady=5, padx=10)

      # --- Thêm phím tắt 'n' để next câu hỏi ---
      self.master.bind('<Right>', lambda event: self.next_question())
      self.master.bind('<Control-n>', lambda event: self.reset_game())

    def next_question(self):
        self.label_feedback.config(text="")
        self.entry_answer.delete(0, tk.END)

        if not self.remaining_entries:
            self.remaining_entries = self.data.copy()
            random.shuffle(self.remaining_entries)

        self.current_entry = self.remaining_entries.pop()
        self.ask_kanji = random.choice([True, False])

        if self.ask_kanji:
            self.label_question.config(
                text=f"#{self.current_entry['id']} - Kanji: {self.current_entry['kanji']}\n👉 Hãy nhập **nghĩa tiếng Việt**:")
        else:
            self.label_question.config(
                text=f"#{self.current_entry['id']} - Nghĩa: {self.current_entry['nghia']}\n👉 Hãy nhập **Kanji / Hiragana**:")
    def reset_game(self):
        self.data = self.ask_range(self.full_data)
        if not self.data:
            messagebox.showinfo(
                "Thông báo", "Không có dữ liệu hợp lệ trong phạm vi đã chọn.")
            self.master.destroy()
            return
        self.remaining_entries = self.data.copy()
        random.shuffle(self.remaining_entries)
        self.next_question()
        self.label_feedback.config(text="Game đã được reset! Bắt đầu lại từ phạm vi mới.")
    def check_answer(self, event=None):
        user_ans = self.entry_answer.get().strip()
        if not user_ans:
            self.label_feedback.config(text="❗ Bạn chưa nhập gì cả!", foreground="orange")
            return

        if self.ask_kanji:
            if smart_match_vietnamese(self.current_entry['nghia'] , user_ans) or smart_match(self.current_entry['reading'], user_ans):
                self.label_feedback.config(
                    text=f"✅ Chính xác! {self.current_entry['nghia']}", foreground="green")
            else:
                self.label_feedback.config(
                    text=f"❌ Sai rồi! Đáp án đúng là: {self.current_entry['nghia']}", foreground="red")
        else:
            if (
                self.current_entry.get('kanji') and smart_match(self.current_entry['kanji'], user_ans)
            ) or (
                self.current_entry.get('kanji_raw') and smart_match(self.current_entry['kanji_raw'], user_ans)
            ) or (
                self.current_entry.get('reading') and smart_match(self.current_entry['reading'], user_ans)
            ):
                self.label_feedback.config(text="✅ Chính xác!", foreground="green")
            else:
                self.label_feedback.config(
                    text=f"❌ Sai rồi! Đáp án đúng là: {self.current_entry['kanji']}", foreground="red")


if __name__ == "__main__":
    # filename = "./clear_data.json"
    # filename = "./output.json"
    filename = "./4-1.json"
    data = load_data(filename)

    root = tk.Tk()
    root.geometry("900x350")
    style = ttk.Style()
    style.theme_use('vista')  # giao diện hiện đại hơn ('vista', 'clam', 'alt' tùy máy)
    app = KanjiGameGUI(root, data)
    root.mainloop()
