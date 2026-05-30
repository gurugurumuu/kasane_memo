import tkinter as tk
from tkinter import filedialog, colorchooser
import os

# === 位置管理用の変数 ===
pos_x = 60
pos_y = 60
ROW_HEIGHT = 200   # 1段あたりの高さ

def new_memo():
    global pos_x, pos_y

    screen_w = root.winfo_screenwidth()
    screen_h = root.winfo_screenheight()

    # 右端を超えそうなら次の段へ
    if pos_x + 260 > screen_w:
        pos_x = 60
        pos_y += ROW_HEIGHT

    # 下端を超えそうなら最初に戻す
    if pos_y + 190 > screen_h:
        pos_x = 60
        pos_y = 60

    memo = tk.Toplevel()
    memo.title("KasaneMemo")
    memo.geometry(f"240x170+{pos_x}+{pos_y}")

    pos_x += 55   # 横に少しずらす

    # --- ボタンエリア ---
    btn_frame = tk.Frame(memo)
    btn_frame.pack(fill=tk.X, padx=6, pady=4, side=tk.BOTTOM)

    text = tk.Text(memo, wrap=tk.WORD, font=("Meiryo", 10))
    text.pack(expand=True, fill=tk.BOTH, padx=6, pady=(6, 2))

    def change_color():
        color = colorchooser.askcolor(title="色を選んで")[1]
        if color:
            text.config(bg=color)

    def save_memo():
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("テキストファイル", "*.txt")],
            title="名前をつけて保存"
        )
        if file_path:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(text.get("1.0", tk.END))
            memo.title(f"KasaneMemo - {os.path.basename(file_path)}")

    tk.Button(btn_frame, text="🎨色", command=change_color, width=5).pack(side=tk.LEFT, padx=2)
    tk.Button(btn_frame, text="💾保存", command=save_memo, width=6).pack(side=tk.LEFT, padx=2)
    tk.Button(btn_frame, text="閉じる", command=memo.destroy, width=5).pack(side=tk.RIGHT, padx=2)

    text.focus_set()


# === 起動画面 ===
root = tk.Tk()
root.title("KasaneMemo")
root.geometry("240x120")

tk.Label(root, text="KasaneMemo\n＋でメモを増やそう！", font=("Meiryo", 11, "bold")).pack(pady=8)
tk.Button(root, text="+ 新しいメモを開く", font=("Meiryo", 12, "bold"),
          bg="#ff69b4", fg="white", command=new_memo, height=2).pack(expand=True, fill=tk.X, padx=20, pady=8)

root.mainloop()