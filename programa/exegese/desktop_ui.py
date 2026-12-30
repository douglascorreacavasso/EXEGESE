"""Componentes gráficos locais. Nenhum conhecimento de missão ou autorização."""
import json
import queue
import threading
import tkinter as tk
from tkinter import ttk

BG = "#101827"
PANEL = "#17263a"
INK = "#e5edf8"
MUTED = "#a8bacf"
EDGE = "#29425b"

def pretty(value):
    return json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True)

class Desktop:
    def __init__(self, root, title, subtitle, accent):
        self.root = root
        self.accent = accent
        root.title(title)
        root.geometry("1120x730")
        root.minsize(850, 570)
        root.configure(bg=BG)
        style = ttk.Style(root)
        style.theme_use("clam")
        style.configure(".", background=BG, foreground=INK, font=("Segoe UI", 10))
        style.configure("TFrame", background=BG)
        style.configure("TLabel", background=BG, foreground=INK)
        style.configure("Muted.TLabel", foreground=MUTED, background=BG)
        style.configure("Title.TLabel", foreground=accent, font=("Segoe UI", 20, "bold"))
        style.configure("TButton", padding=(12, 8), background=PANEL, foreground=INK, bordercolor=EDGE)
        style.map("TButton", background=[("active", EDGE)], foreground=[("disabled", "#708196")])
        style.configure("TNotebook", background=BG, borderwidth=0)
        style.configure("TNotebook.Tab", background=PANEL, foreground=MUTED, padding=(16,10))
        style.map("TNotebook.Tab", background=[("selected", EDGE)], foreground=[("selected", accent)])
        style.configure("TEntry", fieldbackground=PANEL, foreground=INK, insertcolor=INK)
        style.configure("Treeview", background=PANEL, fieldbackground=PANEL, foreground=INK, rowheight=28)
        style.configure("Treeview.Heading", background=EDGE, foreground=INK, padding=5)
        style.map("Treeview", background=[("selected", EDGE)], foreground=[("selected", accent)])
        outer=ttk.Frame(root, padding=20); outer.pack(fill="both", expand=True)
        ttk.Label(outer, text=title, style="Title.TLabel").pack(anchor="w")
        ttk.Label(outer, text=subtitle, style="Muted.TLabel").pack(anchor="w", pady=(1,14))
        self.tabs=ttk.Notebook(outer); self.tabs.pack(fill="both", expand=True)
        self.status=tk.StringVar(value="Nenhuma consulta realizada.")
        ttk.Label(outer,textvariable=self.status,style="Muted.TLabel",wraplength=1040).pack(anchor="w",pady=(10,0))
        self.jobs=queue.Queue(); self.busy=False; self.closed=False
        self.buttons=[]; self._restore=None
        root.protocol("WM_DELETE_WINDOW",self.close)
        root.after(70,self._drain)

    def tab(self, name):
        frame=ttk.Frame(self.tabs,padding=14);self.tabs.add(frame,text=name);return frame

    def label(self,parent,text):
        return ttk.Label(parent,text=text,style="Muted.TLabel")

    def button(self,parent,text,command):
        b=ttk.Button(parent,text=text,command=command); self.buttons.append(b); return b

    def text(self,parent,*,height=10,editable=False):
        wrapper=ttk.Frame(parent)
        box=tk.Text(wrapper,bg=PANEL,fg=INK,insertbackground=INK,relief="flat",
                    font=("Consolas",10),wrap="word",padx=10,pady=8,height=height)
        scroll=ttk.Scrollbar(wrapper,orient="vertical",command=box.yview);box.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right",fill="y");box.pack(side="left",fill="both",expand=True)
        wrapper.pack(fill="both",expand=True,pady=(5,10))
        if not editable:box.configure(state="disabled")
        return box

    def table(self,parent,columns,*,height=8):
        wrapper=ttk.Frame(parent)
        tree=ttk.Treeview(wrapper,columns=[c[0] for c in columns],show="headings",height=height,selectmode="browse")
        for key,label,width in columns:
            tree.heading(key,text=label);tree.column(key,width=width,minwidth=70,stretch=True)
        scroll=ttk.Scrollbar(wrapper,orient="vertical",command=tree.yview);tree.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right",fill="y");tree.pack(fill="both",expand=True)
        wrapper.pack(fill="both",expand=True,pady=(5,10))
        return tree

    @staticmethod
    def set_text(box,value):
        box.configure(state="normal");box.delete("1.0","end")
        box.insert("1.0",value if isinstance(value,str) else pretty(value));box.configure(state="disabled")

    @staticmethod
    def rows(tree,values):
        for i in tree.get_children():tree.delete(i)
        for row in values:tree.insert("","end",values=row)

    def submit(self,work,done,failed,restore=lambda:None):
        if self.busy or self.closed:return False
        self.busy=True;self._restore=restore;self.status.set("Consultando motor local…")
        for b in self.buttons:b.state(["disabled"])
        def thread():
            try:self.jobs.put((done,work()))
            except Exception as exc:self.jobs.put((failed,exc))
        threading.Thread(target=thread,daemon=False).start()
        return True

    def _drain(self):
        if self.closed:return
        try:fn,result=self.jobs.get_nowait()
        except queue.Empty:pass
        else:
            self.busy=False
            for b in self.buttons:b.state(["!disabled"])
            try:fn(result)
            finally:
                if self._restore:self._restore()
                self._restore=None
        if not self.closed:self.root.after(70,self._drain)

    def close(self):
        # Não terminar uma operação em trânsito nem controlar o host ao fechar a janela.
        if self.busy:
            self.status.set("Aguarde a operação local concluir antes de fechar.");return
        self.closed=True;self.root.destroy()
