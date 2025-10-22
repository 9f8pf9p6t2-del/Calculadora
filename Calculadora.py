import tkinter as tk

# --- Funções da Calculadora ---

def ao_clicar(caractere):
    """Adiciona o caractere clicado ao campo de entrada."""
    campo_entrada.insert(tk.END, caractere)

def limpar_campo():
    """Limpa o campo de entrada."""
    campo_entrada.delete(0, tk.END)

def calcular_resultado():
    """Calcula a expressão no campo de entrada."""
    try:
        # Pega a expressão atual do campo de entrada
        expressao = campo_entrada.get()
        
        # Usa a função eval() para calcular o resultado
        # Nota: eval() é poderosa, mas deve ser usada com cuidado
        # Para uma calculadora simples, é a solução mais direta.
        resultado = eval(expressao)
        
        # Limpa o campo antes de inserir o resultado
        limpar_campo()
        
        # Insere o resultado no campo
        campo_entrada.insert(0, str(resultado))
        
    except Exception as e:
        # Se houver um erro (ex: Divisão por zero, sintaxe errada)
        limpar_campo()
        campo_entrada.insert(0, "Erro")

# --- Configuração da Janela Principal ---
janela = tk.Tk()
janela.title("Calculadora")
janela.configure(bg="#333333") # Fundo escuro

# --- Campo de Entrada (Display) ---
# O sticky="nsew" faz o campo se expandir nas 4 direções
# columnspan=4 faz ele ocupar 4 colunas da grade
campo_entrada = tk.Entry(janela, width=20, font=('Arial', 24), borderwidth=2, relief="solid", justify="right")
campo_entrada.grid(row=0, column=0, columnspan=4, padx=10, pady=10, ipady=10, sticky="nsew")

# --- Configurações dos Botões ---
# Define uma aparência padrão para os botões
opcoes_botoes = {
    'font': ('Arial', 18),
    'padx': 20,
    'pady': 20,
    'width': 2, # Largura fixa
    'relief': 'raised',
    'bd': 2
}

# --- Criação e Posicionamento dos Botões (Grid) ---

# Fila 1: 7, 8, 9, /
tk.Button(janela, text='7', **opcoes_botoes, bg="#f0f0f0", command=lambda: ao_clicar('7')).grid(row=1, column=0, padx=5, pady=5)
tk.Button(janela, text='8', **opcoes_botoes, bg="#f0f0f0", command=lambda: ao_clicar('8')).grid(row=1, column=1, padx=5, pady=5)
tk.Button(janela, text='9', **opcoes_botoes, bg="#f0f0f0", command=lambda: ao_clicar('9')).grid(row=1, column=2, padx=5, pady=5)
tk.Button(janela, text='/', **opcoes_botoes, bg="#ff9500", fg="white", command=lambda: ao_clicar('/')).grid(row=1, column=3, padx=5, pady=5)

# Fila 2: 4, 5, 6, *
tk.Button(janela, text='4', **opcoes_botoes, bg="#f0f0f0", command=lambda: ao_clicar('4')).grid(row=2, column=0, padx=5, pady=5)
tk.Button(janela, text='5', **opcoes_botoes, bg="#f0f0f0", command=lambda: ao_clicar('5')).grid(row=2, column=1, padx=5, pady=5)
tk.Button(janela, text='6', **opcoes_botoes, bg="#f0f0f0", command=lambda: ao_clicar('6')).grid(row=2, column=2, padx=5, pady=5)
tk.Button(janela, text='*', **opcoes_botoes, bg="#ff9500", fg="white", command=lambda: ao_clicar('*')).grid(row=2, column=3, padx=5, pady=5)

# Fila 3: 1, 2, 3, -
tk.Button(janela, text='1', **opcoes_botoes, bg="#f0f0f0", command=lambda: ao_clicar('1')).grid(row=3, column=0, padx=5, pady=5)
tk.Button(janela, text='2', **opcoes_botoes, bg="#f0f0f0", command=lambda: ao_clicar('2')).grid(row=3, column=1, padx=5, pady=5)
tk.Button(janela, text='3', **opcoes_botoes, bg="#f0f0f0", command=lambda: ao_clicar('3')).grid(row=3, column=2, padx=5, pady=5)
tk.Button(janela, text='-', **opcoes_botoes, bg="#ff9500", fg="white", command=lambda: ao_clicar('-')).grid(row=3, column=3, padx=5, pady=5)

# Fila 4: 0, ., +, =
tk.Button(janela, text='0', **opcoes_botoes, bg="#f0f0f0", command=lambda: ao_clicar('0')).grid(row=4, column=0, padx=5, pady=5)
tk.Button(janela, text='.', **opcoes_botoes, bg="#f0f0f0", command=lambda: ao_clicar('.')).grid(row=4, column=1, padx=5, pady=5)
tk.Button(janela, text='+', **opcoes_botoes, bg="#ff9500", fg="white", command=lambda: ao_clicar('+')).grid(row=4, column=2, padx=5, pady=5)
tk.Button(janela, text='=', **opcoes_botoes, bg="#4CAF50", fg="white", command=calcular_resultado).grid(row=4, column=3, padx=5, pady=5)

# Fila 5: Botão Limpar (C)
# O sticky="nsew" faz o botão se expandir nas 4 colunas
tk.Button(janela, text='C', font=('Arial', 18), padx=20, pady=20, relief='raised', bd=2, bg="#f44336", fg="white", command=limpar_campo).grid(row=5, column=0, columnspan=4, padx=5, pady=5, sticky="nsew")

# --- Iniciar a Janela ---
# Configura a grade para que se ajuste ao tamanho da janela
janela.grid_columnconfigure((0, 1, 2, 3), weight=1)
janela.grid_rowconfigure((0, 1, 2, 3, 4, 5), weight=1)

janela.mainloop()
