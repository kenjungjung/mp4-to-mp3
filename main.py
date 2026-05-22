import os
import subprocess
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

try:
    from tkinterdnd2 import DND_FILES, TkinterDnD
    HAS_DND = True
except ImportError:
    HAS_DND = False


def check_ffmpeg():
    try:
        subprocess.run(["ffmpeg", "-version"], capture_output=True, check=True)
        return True
    except (FileNotFoundError, subprocess.CalledProcessError):
        return False


def convert_to_mp3(input_path, output_path, on_progress, on_error):
    try:
        cmd = [
            "ffmpeg", "-y",
            "-i", input_path,
            "-vn",
            "-acodec", "libmp3lame",
            "-q:a", "2",
            output_path
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if result.returncode != 0:
            on_error(os.path.basename(input_path), result.stderr)
        else:
            on_progress()
    except Exception as e:
        on_error(os.path.basename(input_path), str(e))


class App(TkinterDnD.Tk if HAS_DND else tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("MP4 → MP3 変換ツール")
        self.resizable(False, False)
        self.files = []
        self.output_dir = tk.StringVar()
        self._build_ui()
        self._check_ffmpeg_on_start()

    def _build_ui(self):
        pad = {"padx": 10, "pady": 5}

        # Drop zone
        self.drop_frame = tk.LabelFrame(self, text="ファイル選択", width=480, height=80)
        self.drop_frame.pack(fill="x", **pad)
        self.drop_frame.pack_propagate(False)

        drop_label = tk.Label(
            self.drop_frame,
            text="ここにMP4ファイルをドラッグ&ドロップ",
            fg="gray",
        )
        drop_label.pack(expand=True)

        if HAS_DND:
            self.drop_frame.drop_target_register(DND_FILES)
            self.drop_frame.dnd_bind("<<Drop>>", self._on_drop)
            drop_label.drop_target_register(DND_FILES)
            drop_label.dnd_bind("<<Drop>>", self._on_drop)

        select_btn = tk.Button(self, text="ファイルを選択", command=self._select_files)
        select_btn.pack(**pad)

        # File list
        list_frame = tk.LabelFrame(self, text="変換対象ファイル")
        list_frame.pack(fill="both", expand=True, **pad)

        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side="right", fill="y")

        self.listbox = tk.Listbox(list_frame, yscrollcommand=scrollbar.set, height=8, width=60)
        self.listbox.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.listbox.yview)

        btn_frame = tk.Frame(self)
        btn_frame.pack(fill="x", padx=10)
        tk.Button(btn_frame, text="選択を削除", command=self._remove_selected).pack(side="left")
        tk.Button(btn_frame, text="全てクリア", command=self._clear_files).pack(side="left", padx=5)

        # Output dir
        out_frame = tk.LabelFrame(self, text="出力先フォルダ")
        out_frame.pack(fill="x", **pad)

        tk.Entry(out_frame, textvariable=self.output_dir, width=50).pack(side="left", padx=5, pady=5)
        tk.Button(out_frame, text="参照", command=self._select_output_dir).pack(side="left")

        # Progress
        self.progress = ttk.Progressbar(self, length=480, mode="determinate")
        self.progress.pack(**pad)

        self.status_var = tk.StringVar(value="ファイルを選択してください")
        tk.Label(self, textvariable=self.status_var, fg="gray").pack()

        # Convert button
        self.convert_btn = tk.Button(
            self, text="変換開始", command=self._start_convert,
            bg="#4CAF50", fg="white", font=("", 12, "bold"), padx=20, pady=8
        )
        self.convert_btn.pack(pady=10)

    def _check_ffmpeg_on_start(self):
        if not check_ffmpeg():
            messagebox.showwarning(
                "ffmpegが見つかりません",
                "ffmpegがインストールされていないか、PATHに設定されていません。\n\n"
                "https://ffmpeg.org/download.html からダウンロードしてください。\n"
                "インストール後、PATHを設定して再起動してください。"
            )

    def _on_drop(self, event):
        paths = self.tk.splitlist(event.data)
        self._add_files([p for p in paths if p.lower().endswith(".mp4")])

    def _select_files(self):
        paths = filedialog.askopenfilenames(
            title="MP4ファイルを選択",
            filetypes=[("MP4ファイル", "*.mp4"), ("全てのファイル", "*.*")]
        )
        self._add_files(paths)

    def _add_files(self, paths):
        for p in paths:
            if p not in self.files:
                self.files.append(p)
                self.listbox.insert("end", os.path.basename(p))
        self.status_var.set(f"{len(self.files)} 件のファイルが選択されています")

    def _remove_selected(self):
        selected = list(self.listbox.curselection())
        for i in reversed(selected):
            self.listbox.delete(i)
            self.files.pop(i)
        self.status_var.set(f"{len(self.files)} 件のファイルが選択されています")

    def _clear_files(self):
        self.files.clear()
        self.listbox.delete(0, "end")
        self.status_var.set("ファイルを選択してください")

    def _select_output_dir(self):
        d = filedialog.askdirectory(title="出力先フォルダを選択")
        if d:
            self.output_dir.set(d)

    def _start_convert(self):
        if not self.files:
            messagebox.showwarning("ファイル未選択", "変換するMP4ファイルを選択してください。")
            return
        if not check_ffmpeg():
            messagebox.showerror("エラー", "ffmpegが見つかりません。インストールしてPATHを設定してください。")
            return

        self.convert_btn.config(state="disabled")
        self.progress["maximum"] = len(self.files)
        self.progress["value"] = 0
        self.errors = []
        self.done_count = 0

        threading.Thread(target=self._run_conversions, daemon=True).start()

    def _run_conversions(self):
        for i, f in enumerate(self.files):
            out_dir = self.output_dir.get() or os.path.dirname(f)
            base = os.path.splitext(os.path.basename(f))[0]
            out_path = os.path.join(out_dir, base + ".mp3")

            self.after(0, self.status_var.set, f"変換中... ({i+1}/{len(self.files)}) {os.path.basename(f)}")

            convert_to_mp3(
                f, out_path,
                on_progress=self._on_file_done,
                on_error=lambda name, msg: self.errors.append((name, msg)) or self._on_file_done()
            )

        self.after(0, self._on_all_done)

    def _on_file_done(self):
        self.done_count += 1
        self.after(0, lambda: self.progress.configure(value=self.done_count))

    def _on_all_done(self):
        self.convert_btn.config(state="normal")
        total = len(self.files)
        failed = len(self.errors)
        succeeded = total - failed

        if failed == 0:
            self.status_var.set(f"完了: {succeeded} 件変換しました")
            messagebox.showinfo("完了", f"{succeeded} 件のファイルをMP3に変換しました。")
        else:
            err_names = "\n".join(f"  - {n}" for n, _ in self.errors)
            self.status_var.set(f"完了: {succeeded} 件成功、{failed} 件失敗")
            messagebox.showwarning(
                "一部失敗",
                f"{succeeded} 件成功、{failed} 件失敗\n\n失敗ファイル:\n{err_names}"
            )


if __name__ == "__main__":
    app = App()
    app.mainloop()
