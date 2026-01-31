import tkinter as tk
from tkinter import filedialog, ttk, messagebox
import threading
import os
import sys

# Windows + PyInstaller + PyTorch fix for DLL loading
if getattr(sys, 'frozen', False):
    import pathlib
    # _internal directory (where dependencies are)
    base_path = sys._MEIPASS if hasattr(sys, '_MEIPASS') else os.path.dirname(os.path.abspath(__file__))
    
    # Add torch/lib to DLL search path
    torch_lib_path = os.path.join(base_path, 'torch', 'lib')
    if os.path.exists(torch_lib_path) and hasattr(os, 'add_dll_directory'):
        try:
            os.add_dll_directory(torch_lib_path)
        except Exception:
            pass

import transcribe

class TranscribeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("音起こしツール (Whisper GUI)")
        self.root.geometry("500x350")
        
        # Variables
        self.video_path_var = tk.StringVar()
        self.model_var = tk.StringVar(value="small")
        self.language_var = tk.StringVar(value="ja")
        self.status_var = tk.StringVar(value="待機中")
        
        self.create_widgets()
        
    def create_widgets(self):
        # Frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Video Selection
        ttk.Label(main_frame, text="動画ファイル:").pack(anchor=tk.W)
        file_frame = ttk.Frame(main_frame)
        file_frame.pack(fill=tk.X, pady=5)
        
        ttk.Entry(file_frame, textvariable=self.video_path_var).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(file_frame, text="参照...", command=self.browse_file).pack(side=tk.LEFT, padx=5)
        
        # Settings Frame
        settings_frame = ttk.LabelFrame(main_frame, text="設定", padding="10")
        settings_frame.pack(fill=tk.X, pady=10)
        
        # Model Selection
        mm_frame = ttk.Frame(settings_frame)
        mm_frame.pack(fill=tk.X, pady=2)
        ttk.Label(mm_frame, text="モデルサイズ (精度):").pack(side=tk.LEFT)
        models = ["tiny", "base", "small", "medium", "large"]
        ttk.Combobox(mm_frame, textvariable=self.model_var, values=models, state="readonly", width=10).pack(side=tk.LEFT, padx=10)
        
        # Language Selection
        l_frame = ttk.Frame(settings_frame)
        l_frame.pack(fill=tk.X, pady=2)
        ttk.Label(l_frame, text="言語:").pack(side=tk.LEFT)
        languages = ["ja", "en"]
        ttk.Combobox(l_frame, textvariable=self.language_var, values=languages, state="readonly", width=5).pack(side=tk.LEFT, padx=10)
        
        # Execute Button
        self.run_button = ttk.Button(main_frame, text="文字起こし開始 (GO)", command=self.start_transcription)
        self.run_button.pack(fill=tk.X, pady=10)
        
        # Progress Bar (Determinate)
        self.progress_bar = ttk.Progressbar(main_frame, mode='determinate', maximum=100)
        self.progress_bar.pack(fill=tk.X, pady=5)
        
        # Status Label
        ttk.Label(main_frame, textvariable=self.status_var).pack(pady=5)
        
    def browse_file(self):
        filename = filedialog.askopenfilename(
            filetypes=[("Video Files", "*.mp4;*.mov;*.mkv;*.avi"), ("All Files", "*.*")]
        )
        if filename:
            self.video_path_var.set(filename)
            
    def start_transcription(self):
        video_path = self.video_path_var.get()
        if not video_path:
            messagebox.showerror("エラー", "動画ファイルを選択してください。")
            return
            
        if not os.path.exists(video_path):
            messagebox.showerror("エラー", "指定されたファイルが見つかりません。")
            return
            
        # UI Update
        self.run_button.config(state=tk.DISABLED)
        self.progress_bar['value'] = 0
        self.status_var.set("処理中... AIモデルのロードと解析を行っています。")
        
        # Run in thread
        self.worker_thread = threading.Thread(target=self.run_process, args=(video_path,))
        self.worker_thread.start()
        
        # Start fake progress
        self.update_progress()
        
    def update_progress(self):
        """
        実際の進捗は取得できないため、視覚的なフィードバックとして
        プログレスバーをゆっくり進める
        """
        if self.worker_thread.is_alive():
            current_val = self.progress_bar['value']
            if current_val < 100:
                # ゆっくり進める (90%まで)
                new_val = current_val + 0.1
                if new_val > 95:
                    new_val = 95
                self.progress_bar['value'] = new_val
            self.root.after(50, self.update_progress)
        
    def run_process(self, video_path):
        try:
            model = self.model_var.get()
            lang = self.language_var.get()
            
            # Using the refactored transcribe function
            # We don't pass output_path yet, we get content first
            srt_content = transcribe.transcribe_video(
                video_path, 
                model_name=model, 
                language=lang,
                output_path=None 
            )
            
            # Update UI from main thread
            self.root.after(0, lambda: self.on_process_complete(srt_content, video_path))
            
        except Exception as e:
            self.root.after(0, lambda: self.on_process_error(str(e)))
            
    def on_process_complete(self, srt_content, video_path):
        self.progress_bar['value'] = 100
        self.run_button.config(state=tk.NORMAL)
        self.status_var.set("完了！保存先を指定してください。")
        
        # Default filename
        base_name = os.path.splitext(os.path.basename(video_path))[0]
        
        # Save As Dialog
        save_path = filedialog.asksaveasfilename(
            defaultextension=".srt",
            initialfile=f"{base_name}.srt",
            filetypes=[("SubRip Subtitle", "*.srt"), ("All Files", "*.*")]
        )
        
        if save_path:
            try:
                with open(save_path, "w", encoding="utf-8") as f:
                    f.write(srt_content)
                messagebox.showinfo("成功", f"ファイルを保存しました:\n{save_path}")
                self.status_var.set("保存完了")
            except Exception as e:
                messagebox.showerror("エラー", f"保存に失敗しました:\n{e}")
        else:
            self.status_var.set("保存がキャンセルされました")

    def on_process_error(self, error_msg):
        self.progress_bar.stop()
        self.run_button.config(state=tk.NORMAL)
        self.status_var.set("エラーが発生しました")
        messagebox.showerror("処理エラー", f"エラーが発生しました:\n{error_msg}")

if __name__ == "__main__":
    root = tk.Tk()
    app = TranscribeApp(root)
    root.mainloop()
