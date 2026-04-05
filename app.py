import customtkinter as ctk

# aparencia

ctk.set_appearance_mode('light')

#função de validade

def validar_login():
    usuario = campo_usuario.get()
    senha = campo_senha.get()

    # verificar se o usuario é leticia e a senha 123456
    if usuario == 'leticia' and senha == '123456':
        resultado_login.configure(text='Login feito com sucesso!', text_color='pink')

    else:
        resultado_login.configure(text='Login incorreto' , text_color='red')


# janela principal

app = ctk.CTk()
app.title('Sistema de Login')
app.geometry('300x300')

# campos

#label

label_usuario = ctk.CTkLabel(app,text='Usuário')
label_usuario.pack(pady=10)

#entry

campo_usuario = ctk.CTkEntry(app,placeholder_text='Digite seu usuário')
campo_usuario.pack(pady=10)

#label

label_senha = ctk.CTkLabel(app,text='Senha')
label_senha.pack(pady=10)

#entry

campo_senha = ctk.CTkEntry(app,placeholder_text='Digite sua senha')
campo_senha.pack(pady=10)

#button

butao_login = ctk.CTkButton(app, text='Login', command=validar_login)
butao_login.pack(pady=10)

# campo feedback login

resultado_login = ctk.CTkLabel(app,text='')
resultado_login.pack(pady=10)



# iniciar aplicação

app.mainloop()

