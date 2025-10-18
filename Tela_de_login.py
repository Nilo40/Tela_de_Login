#!/usr/bin/env python3
"""
Login App Dark Mode - Tela de login moderna e estilizada
Boas práticas: classes, funções, docstrings, validação, hashing simulado, UI escura.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import hashlib
import re
import sys
from typing import Dict, Tuple

# -----------------------
# Configurações
# -----------------------
WINDOW_TITLE = "Login Profissional - CallMe App Dark Mode"
WINDOW_WIDTH = 450
WINDOW_HEIGHT = 400
MIN_PASS_LENGTH = 5
AUTH_SIMULATION_MS = 900

FONT_HEADER = ("Segoe UI", 22, "bold")
FONT_LABEL = ("Segoe UI", 12)
FONT_SMALL = ("Segoe UI", 10)
BUTTON_FONT = ("Segoe UI", 12, "bold")

# -----------------------
# Funções auxiliares
# -----------------------
def hash_password(password: str) -> str:
    """Hash simples SHA-256 para demonstração."""
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

def is_valid_password_format(password: str) -> bool:
    """Validação de senha: mínimo de caracteres e pelo menos 1 número."""
    return len(password) >= MIN_PASS_LENGTH and re.search(r"\d", password)

# -----------------------
# Usuários exemplo
# -----------------------
SAMPLE_USERS: Dict[str, str] = {
    "admin": hash_password("12345"),
    "user": hash_password("abcde1"),
    "teste": hash_password("pass123"),
}

# -----------------------
# Classe principal
# -----------------------
class LoginApp(ttk.Frame):
    """Aplicação de login em tema escuro."""

    def __init__(self, master: tk.Tk):
        super().__init__(master, padding=10)
        self.master = master
        self.master.title(WINDOW_TITLE)
        self.master.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.master.resizable(False, False)
        self.center_window()

        self.style = ttk.Style()
        self.setup_style()

        self.var_username = tk.StringVar()
        self.var_password = tk.StringVar()
        self.var_show_password = tk.BooleanVar(value=False)
        self.var_status = tk.StringVar(value="")

        self.create_widgets()
        self.master.bind("<Return>", lambda e: self.on_login_clicked())

    def center_window(self):
        """Centraliza a janela na tela."""
        self.master.update_idletasks()
        screen_w = self.master.winfo_screenwidth()
        screen_h = self.master.winfo_screenheight()
        x = (screen_w // 2) - (WINDOW_WIDTH // 2)
        y = (screen_h // 2) - (WINDOW_HEIGHT // 2)
        self.master.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}+{x}+{y}")

    def setup_style(self):
        """Configura tema escuro."""
        try:
            self.style.theme_use("clam")
        except Exception:
            pass

        # Cores principais
        dark_bg = "#1e1e1e"
        light_fg = "#f0f0f0"
        accent_color = "#3498db"
        error_color = "#e74c3c"

        self.master.configure(bg=dark_bg)
        self.style.configure(".", background=dark_bg, foreground=light_fg, fieldbackground="#2c2c2c")
        self.style.configure("Header.TLabel", font=FONT_HEADER, foreground=light_fg, background=dark_bg)
        self.style.configure("TLabel", font=FONT_LABEL, foreground=light_fg, background=dark_bg)
        self.style.configure("TEntry", font=FONT_LABEL, padding=5)
        self.style.configure("Accent.TButton", font=BUTTON_FONT, background=accent_color, foreground="white")
        self.style.map("Accent.TButton",
                       background=[("active", "#2980b9"), ("!disabled", accent_color)])
        self.style.configure("Status.TLabel", font=FONT_SMALL, foreground=light_fg, background=dark_bg)

        self.dark_bg = dark_bg
        self.light_fg = light_fg
        self.accent_color = accent_color
        self.error_color = error_color

    def create_widgets(self):
        """Cria a UI completa."""
        # Header
        header = ttk.Label(self, text="Bem-vindo ao CallMe App", style="Header.TLabel")
        header.pack(pady=(10, 15))

        # Formulário
        form = ttk.Frame(self, padding=10)
        form.pack(fill="x", padx=20)

        ttk.Label(form, text="Usuário:").grid(row=0, column=0, sticky="w", pady=8)
        self.entry_user = ttk.Entry(form, textvariable=self.var_username, width=30)
        self.entry_user.grid(row=0, column=1, pady=8, padx=(8,0))
        self.entry_user.focus()

        ttk.Label(form, text="Senha:").grid(row=1, column=0, sticky="w", pady=8)
        self.entry_pass = ttk.Entry(form, textvariable=self.var_password, width=30, show="*")
        self.entry_pass.grid(row=1, column=1, pady=8, padx=(8,0))

        # Mostrar senha
        chk_show = ttk.Checkbutton(form, text="Mostrar senha", variable=self.var_show_password,
                                   command=self.toggle_show_password)
        chk_show.grid(row=2, column=1, sticky="w", pady=(0, 8))

        # Botão login + progress
        actions = ttk.Frame(self)
        actions.pack(fill="x", padx=20, pady=(5,10))
        self.btn_login = ttk.Button(actions, text="Entrar", style="Accent.TButton", command=self.on_login_clicked)
        self.btn_login.pack(side="left")
        self.progress = ttk.Progressbar(actions, mode="determinate", length=200)
        self.progress.pack(side="left", padx=10, pady=4)

        # Dica e status
        tip = ttk.Label(self, text=f"Senha: mínimo {MIN_PASS_LENGTH} caracteres e ao menos 1 número", style="Status.TLabel")
        tip.pack(pady=(4,2))
        self.status_label = ttk.Label(self, textvariable=self.var_status, style="Status.TLabel")
        self.status_label.pack(pady=(2,4))

        # Rodapé com exemplos
        footer = ttk.Label(self, text="Exemplos: admin / 12345   |   user / abcde1   |   teste / pass123", font=FONT_SMALL)
        footer.pack(side="bottom", pady=(8,2))

        self.pack(expand=True, fill="both")

    def toggle_show_password(self):
        """Mostra ou oculta senha."""
        self.entry_pass.config(show="" if self.var_show_password.get() else "*")

    def on_login_clicked(self):
        """Valida campos e inicia animação de autenticação."""
        username = self.var_username.get().strip()
        password = self.var_password.get()

        if not username or not password:
            messagebox.showwarning("Aviso", "Preencha todos os campos.")
            return
        if not is_valid_password_format(password):
            messagebox.showerror("Senha inválida", f"A senha precisa ter pelo menos {MIN_PASS_LENGTH} caracteres e conter ao menos 1 número.")
            return

        self.set_ui_state(disabled=True)
        self.var_status.set("Autenticando...")
        self.progress["value"] = 0
        self.master.update_idletasks()

        # Simula progresso
        steps = 10
        step_ms = AUTH_SIMULATION_MS // steps

        def step(i=0):
            if i <= steps:
                self.progress["value"] = (i / steps) * 100
                self.master.update_idletasks()
                self.master.after(step_ms, lambda: step(i+1))
            else:
                self.perform_auth(username, password)

        step(0)

    def perform_auth(self, username: str, password: str):
        """Valida usuário e senha hashed."""
        hashed = hash_password(password)
        stored = SAMPLE_USERS.get(username)

        if stored and stored == hashed:
            self.var_status.set("Login realizado com sucesso ✅")
            messagebox.showinfo("Bem-vindo", f"Bem-vindo, {username}!")
            self.var_username.set("")
            self.var_password.set("")
            self.progress["value"] = 0
        else:
            self.var_status.set("Usuário ou senha incorretos ❌")
            messagebox.showerror("Erro", "Usuário ou senha incorretos.")
            self.progress["value"] = 0

        self.set_ui_state(disabled=False)

    def set_ui_state(self, disabled: bool):
        state = "disabled" if disabled else "normal"
        if disabled:
            self.btn_login.state(["disabled"])
        else:
            self.btn_login.state(["!disabled"])
        self.entry_pass.config(state=state)
        self.entry_user.config(state=state)


# -----------------------
# Main
# -----------------------
def main(argv: Tuple[str, ...] = tuple()):
    root = tk.Tk()
    app = LoginApp(root)
    root.mainloop()

if __name__ == "__main__":
    main(tuple(sys.argv[1:]))
