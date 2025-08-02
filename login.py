import customtkinter as ctk

# configuração de aparência
ctk.set_appearance_mode('dark')

# função de validação
def validar_login():
    usuario = campo_usuario.get()
    senha = campo_senha.get()

    if usuario == 'Leandro' and senha == '135':
        resultado_login.configure(text='Login feito com sucesso!', text_color='green')
    else:
        resultado_login.configure(text='Login incorreto', text_color='red')

# janela principal
app = ctk.CTk()
app.title('Sisteminha de login')
app.geometry('300x300')

# campo usuário
label_usuario = ctk.CTkLabel(app, text='Usuário:', font=('Arial', 20))
label_usuario.pack(pady=8)

campo_usuario = ctk.CTkEntry(app, placeholder_text='Digite seu usuário', font=('Arial', 20))
campo_usuario.pack(pady=8)

# campo senha
label_senha = ctk.CTkLabel(app, text='Senha:', font=('Arial', 20))
label_senha.pack(pady=8)

campo_senha = ctk.CTkEntry(app, placeholder_text='Digite sua senha', font=('Arial', 20), show="*")
campo_senha.pack(pady=8)

# botão login
botao_login = ctk.CTkButton(app, text='Login', command=validar_login)
botao_login.pack(pady=10)

# feedback
resultado_login = ctk.CTkLabel(app, text='')
resultado_login.pack(pady=5)

# iniciar app
app.mainloop()
