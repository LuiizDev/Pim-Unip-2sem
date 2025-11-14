"""
Componentes de interface reutilizáveis da aplicação EducAnApp.

Este arquivo contém funções para criar componentes de UI que são usados
em várias partes da aplicação.
"""

import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

def create_entity_card(parent_frame, main_text, description_text, edit_command, delete_command):
    """
    Cria e exibe um card de entidade dentro do frame pai.

    Args:
        parent_frame: Frame onde o card será criado
        main_text (str): Texto principal do card (nome/título)
        description_text (str): Texto descritivo do card
        edit_command: Função a ser chamada quando clicar em editar
        delete_command: Função a ser chamada quando clicar em deletar

    Returns:
        ttk.Frame: O frame do card criado
    """

    # 1. O Card (Container Principal)
    # Usamos 'relief="solid"' para criar a borda
    card_frame = ttk.Frame(parent_frame, relief="solid", borderwidth=1, padding=10)
    card_frame.pack(side=tk.TOP, fill='x', padx=10, pady=5)

    # 2. Frame Superior (para o texto principal e os botões)
    top_frame = ttk.Frame(card_frame)
    top_frame.pack(side=tk.TOP, fill='x')  # Preenche a largura do card

    # 3. Texto Principal (Alinhado à ESQUERDA)
    # Usamos uma fonte maior e 'anchor='w'' (west) para garantir.
    main_label = ttk.Label(top_frame, text=main_text, font=("Helvetica", 14, "bold"))
    main_label.pack(side=tk.LEFT, anchor='w')

    # 4. Container de Botões (Alinhado à DIREITA)
    # Criamos um frame extra para manter os botões juntos.
    button_container = ttk.Frame(top_frame)
    button_container.pack(side=tk.RIGHT, anchor='e')  # 'e' (east) = Direita

    # 5. Botões (dentro do container de botões)
    edit_btn = ttk.Button(button_container, text="Edit", command=edit_command)
    edit_btn.pack(side=tk.LEFT, padx=5)

    delete_btn = ttk.Button(button_container, text="Delete", command=delete_command)
    delete_btn.pack(side=tk.LEFT)  # Sem padx à esquerda para ficar junto

    # 6. Texto de Descrição (Abaixo do frame superior)
    desc_label = ttk.Label(card_frame, text=description_text, anchor='w')
    # Usamos 'fill='x'' para que o 'anchor='w'' funcione corretamente
    desc_label.pack(side=tk.TOP, fill='x', pady=(10, 0))  # 10px de padding em cima

    return card_frame

def create_scrollable_frame(parent, width=None, height=None):
    """
    Cria um frame com barra de rolagem vertical.

    Args:
        parent: Widget pai
        width: Largura opcional
        height: Altura opcional

    Returns:
        tuple: (frame_interno, canvas)
    """
    # Container principal
    container = ttk.Frame(parent, width=width, height=height)
    container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    # Canvas
    canvas = tk.Canvas(container)
    canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    # Scrollbar
    scrollbar = ttk.Scrollbar(container, orient=tk.VERTICAL, command=canvas.yview)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    # Configurar canvas
    canvas.configure(yscrollcommand=scrollbar.set)

    # Frame interno para o conteúdo
    inner_frame = ttk.Frame(canvas)
    canvas_window = canvas.create_window((0, 0), window=inner_frame, anchor='nw')

    # Atualizar região de scroll quando o frame muda de tamanho
    inner_frame.bind('<Configure>', lambda e: canvas.configure(scrollregion=canvas.bbox('all')))

    # Bind para permitir scroll com o mouse wheel/trackpad
    # macOS
    canvas.bind_all("<MouseWheel>", lambda e: _on_mousewheel(canvas, e))
    # Linux
    canvas.bind_all("<Button-4>", lambda e: _on_mousewheel(canvas, e))
    canvas.bind_all("<Button-5>", lambda e: _on_mousewheel(canvas, e))

    # Ajustar largura do frame interno quando o canvas muda de tamanho
    canvas.bind('<Configure>', lambda e: canvas.itemconfig(canvas_window, width=e.width))

    return inner_frame, canvas

def _on_mousewheel(canvas, event):
    """
    Função auxiliar para scroll com a roda do mouse/trackpad.
    """
    # Para macOS e Windows
    if event.num == 5 or event.delta < 0:
        canvas.yview_scroll(1, "units")
    elif event.num == 4 or event.delta > 0:
        canvas.yview_scroll(-1, "units")

def show_confirmation_dialog(title, message):
    """
    Mostra um diálogo de confirmação e retorna True se o usuário confirmar.

    Args:
        title (str): Título da janela de confirmação
        message (str): Mensagem a ser exibida

    Returns:
        bool: True se confirmado, False caso contrário
    """
    return messagebox.askyesno(title, message)

def show_info_dialog(title, message):
    """
    Mostra um diálogo de informação.

    Args:
        title (str): Título da janela
        message (str): Mensagem a ser exibida
    """
    messagebox.showinfo(title, message)

def show_error_dialog(title, message):
    """
    Mostra um diálogo de erro.

    Args:
        title (str): Título da janela
        message (str): Mensagem a ser exibida
    """
    messagebox.showerror(title, message)

def center_window(window, width, height):
    """
    Centraliza uma janela na tela.

    Args:
        window: Janela a ser centralizada
        width (int): Largura da janela
        height (int): Altura da janela
    """
    # Obter as dimensões da tela
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()

    # Calcular a posição X,Y para centralizar
    x = (screen_width - width) // 2
    y = (screen_height - height) // 2

    # Definir geometria com posição centralizada
    window.geometry(f"{width}x{height}+{x}+{y}")

def show_warning_dialog(title, message):
    """
    Mostra um diálogo de aviso.

    Args:
        title (str): Título da janela
        message (str): Mensagem a ser exibida
    """
    messagebox.showwarning(title, message)
