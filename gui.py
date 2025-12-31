import tkinter as tk
from tkinter import ttk
import threading
import requests

BASE_URL = "http://127.0.0.1:8000/quotes"


# ---------- Utility ----------

def set_status(text):
    status_label.config(text=text)


# ---------- API Actions (Threaded) ----------

def refresh_quotes():
    def task():
        set_status("資料載入中...")
        try:
            res = requests.get(BASE_URL)
            data = res.json()

            tree.delete(*tree.get_children())
            for q in data:
                tree.insert(
                    "",
                    "end",
                    iid=q["id"],
                    values=(q["id"], q["author"], q["text"], q["tags"])
                )
            set_status("資料載入完成")
        except:
            set_status("API 連線失敗")

    threading.Thread(target=task, daemon=True).start()


def add_quote():
    def task():
        payload = {
            "text": text_box.get("1.0", tk.END).strip(),
            "author": author_entry.get(),
            "tags": tags_entry.get()
        }
        requests.post(BASE_URL, json=payload)
        refresh_quotes()
        set_status("新增完成")

    threading.Thread(target=task, daemon=True).start()


def update_quote():
    selected = tree.focus()
    if not selected:
        return

    def task():
        payload = {
            "text": text_box.get("1.0", tk.END).strip(),
            "author": author_entry.get(),
            "tags": tags_entry.get()
        }
        requests.put(f"{BASE_URL}/{selected}", json=payload)
        refresh_quotes()
        set_status("更新完成")

    threading.Thread(target=task, daemon=True).start()


def delete_quote():
    selected = tree.focus()
    if not selected:
        return

    def task():
        requests.delete(f"{BASE_URL}/{selected}")
        refresh_quotes()
        set_status("刪除完成")

    threading.Thread(target=task, daemon=True).start()


# ---------- Event ----------

def on_select(event):
    selected = tree.focus()
    if not selected:
        return

    values = tree.item(selected)["values"]

    id_var.set(values[0])

    author_entry.delete(0, tk.END)
    author_entry.insert(0, values[1])

    text_box.delete("1.0", tk.END)
    text_box.insert("1.0", values[2])

    tags_entry.delete(0, tk.END)
    tags_entry.insert(0, values[3])


# ---------- UI ----------

root = tk.Tk()
root.title("名言佳句管理系統")
root.geometry("800x600")


# === Treeview ===

columns = ("id", "author", "text", "tags")
tree = ttk.Treeview(root, columns=columns, show="headings", height=12)

tree.heading("id", text="ID")
tree.heading("author", text="作者")
tree.heading("text", text="名言內容")
tree.heading("tags", text="標籤")

tree.column("id", width=50, anchor="center")
tree.column("author", width=150)
tree.column("text", width=420)
tree.column("tags", width=200)

tree.pack(fill=tk.BOTH, padx=10, pady=5)
tree.bind("<<TreeviewSelect>>", on_select)


# === Edit Area ===

edit_frame = tk.Frame(root)
edit_frame.pack(fill=tk.X, padx=10)

tk.Label(edit_frame, text="名言內容 (Text):").grid(row=0, column=0, sticky="w")
text_box = tk.Text(edit_frame, height=4, width=100)
text_box.grid(row=1, column=0, columnspan=4, pady=3)

tk.Label(edit_frame, text="作者 (Author):").grid(row=2, column=0, sticky="w")
author_entry = tk.Entry(edit_frame, width=40)
author_entry.grid(row=2, column=1, sticky="w")

tk.Label(edit_frame, text="標籤 (Tags):").grid(row=2, column=2, sticky="w")
tags_entry = tk.Entry(edit_frame, width=40)
tags_entry.grid(row=2, column=3, sticky="w")


# === Buttons ===

btn_frame = tk.Frame(root)
btn_frame.pack(pady=8)

tk.Button(btn_frame, text="重新整理 (Refresh)", width=18, command=refresh_quotes).pack(side=tk.LEFT, padx=5)
tk.Button(btn_frame, text="新增 (Add)", width=18, bg="#90EE90", command=add_quote).pack(side=tk.LEFT, padx=5)
tk.Button(btn_frame, text="更新 (Update)", width=18, bg="#FFD700", command=update_quote).pack(side=tk.LEFT, padx=5)
tk.Button(btn_frame, text="刪除 (Delete)", width=18, bg="#FF7F7F", command=delete_quote).pack(side=tk.LEFT, padx=5)


# === Status Bar ===

status_frame = tk.Frame(root)
status_frame.pack(fill=tk.X, side=tk.BOTTOM)

id_var = tk.StringVar()
tk.Label(status_frame, textvariable=id_var, anchor="w").pack(side=tk.LEFT, padx=10)

status_label = tk.Label(status_frame, text="Ready", anchor="e")
status_label.pack(side=tk.RIGHT, padx=10)


# ---------- Start ----------

refresh_quotes()
root.mainloop()
