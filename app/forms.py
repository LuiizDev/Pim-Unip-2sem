"""
Lógica de formulários dinâmicos da aplicação EducAnApp.

Este arquivo contém todas as funções relacionadas à criação e manipulação
de formulários dinâmicos para diferentes entidades.
"""

import tkinter as tk
from tkinter import ttk
import json
from config import educanet_core, ENTITY_MAPPING, DATE_FIELDS, DEFAULT_ENTRY_WIDTH, COMBOBOX_WIDTH
from models import validate_entity_data, get_entity_options
from ui_components import center_window, show_warning_dialog, show_info_dialog, show_error_dialog, create_scrollable_frame

def create_select_entity_window(root, callback):
    """
    Cria uma janela para seleção do tipo de entidade a ser cadastrada.

    Args:
        root: Janela raiz da aplicação
        callback: Função a ser chamada com o tipo selecionado
    """
    # Janela de seleção de entidade
    select_window = tk.Toplevel(root)
    select_window.title("Educanet - Cadastro")
    center_window(select_window, 400, 450)  # Centralizada e com altura maior

    # Frame principal
    main_frame = ttk.Frame(select_window, padding=20)
    main_frame.pack(fill=tk.BOTH, expand=True)

    # Label
    label = ttk.Label(main_frame, text="Selecione o tipo de entidade para cadastrar:")
    label.pack(pady=10)

    # Botões para cada tipo de entidade
    entities = json.loads(educanet_core.get_all_entities().decode('utf-8'))

    button_frame = ttk.Frame(main_frame)
    button_frame.pack(fill='x', pady=20)

    for entity in entities:
        btn = ttk.Button(
            button_frame,
            text=f"📝 Cadastrar {entity.capitalize()}",
            command=lambda e=entity: _on_entity_selected(e, select_window, callback)
        )
        btn.pack(fill='x', pady=5)

def _on_entity_selected(entity_name, select_window, callback):
    """
    Função auxiliar chamada quando uma entidade é selecionada.
    """
    select_window.destroy()
    callback(entity_name)

def create_entity_form(root, entity_name, on_save_callback, template_data=None):
    """
    Cria um formulário dinâmico para uma entidade.

    Args:
        root: Janela raiz da aplicação
        entity_name (str): Nome da entidade
        on_save_callback: Função a ser chamada após salvar com sucesso
        template_data (dict): Dados para preencher o formulário (para edição)
    """
    # Criar janela do formulário
    form_window = tk.Toplevel(root)
    title = f"Editar {entity_name}" if template_data else f"Cadastro de {entity_name.capitalize()}"
    form_window.title(title)
    center_window(form_window, 600, 700)  # Centralizada na tela

    # Frame para os campos com scroll
    fields_frame, canvas = create_scrollable_frame(form_window)

    # Dicionário para armazenar os widgets de entrada
    input_widgets = {}

    # Obter estrutura da entidade
    if template_data:
        entity_structure = template_data
    else:
        try:
            existing_data = json.loads(educanet_core.find_all(entity_name.encode('utf-8')))
            if not existing_data:
                raise ValueError("Nenhum registro encontrado")
            entity_structure = existing_data[0]  # Usar o primeiro como template
        except:
            # Se não conseguir carregar, usar estrutura básica
            entity_structure = {"nome": "", "id": ""}

    # Criar campos dinamicamente
    row = 0
    for field, value in entity_structure.items():
        if field == "id":  # Pular o campo ID
            continue

        _create_form_field(fields_frame, field, value, input_widgets, row, template_data)
        row += 1

    # Configurar grid
    fields_frame.columnconfigure(1, weight=1)

    # Frame para botões
    button_frame = ttk.Frame(form_window, padding=10)
    button_frame.pack(side=tk.BOTTOM, fill='x')

    # Botão salvar
    save_text = "💾 Salvar Alterações" if template_data else "💾 Salvar"
    btn_save = ttk.Button(
        button_frame,
        text=save_text,
        command=lambda: _save_form_data(
            entity_name, input_widgets, form_window, on_save_callback, template_data
        )
    )
    btn_save.pack(side=tk.RIGHT, padx=5)

    # Botão cancelar
    btn_cancel = ttk.Button(button_frame, text="❌ Cancelar", command=form_window.destroy)
    btn_cancel.pack(side=tk.RIGHT)

def _create_form_field(parent_frame, field, value, input_widgets, row, template_data=None):
    """
    Cria um campo individual no formulário.

    Args:
        parent_frame: Frame onde criar o campo
        field (str): Nome do campo
        value: Valor padrão do campo
        input_widgets (dict): Dicionário para armazenar widgets criados
        row (int): Linha do grid onde criar o campo
        template_data (dict): Dados para edição (opcional)
    """
    # Label do campo
    label = ttk.Label(parent_frame, text=f"{field.capitalize()}:")
    label.grid(row=row, column=0, sticky='nw', pady=5)

    # Se estamos editando, usar os dados existentes
    current_value = template_data.get(field, value) if template_data else value

    # Verificar se é um relacionamento 1:1 (campo termina com _id e não é array)
    if field.endswith('_id') and not isinstance(current_value, list):
        _create_relationship_field(parent_frame, field, current_value, input_widgets, row)

    # Verificar se é um array (relacionamento muitos-para-muitos)
    elif isinstance(current_value, list):
        _create_multi_relationship_field(parent_frame, field, current_value, input_widgets, row)

    # Campo de data
    elif field in DATE_FIELDS or 'data' in field.lower():
        _create_date_field(parent_frame, field, current_value, input_widgets, row, template_data)

    else:
        # Campo normal - criar entry
        _create_text_field(parent_frame, field, current_value, input_widgets, row)

def _create_relationship_field(parent_frame, field, current_value, input_widgets, row):
    """
    Cria um campo de relacionamento 1:1 (combobox).
    """
    # Mapear campos _id para entidades corretas
    related_entity_name = ENTITY_MAPPING.get(field, field.replace('_id', ''))

    # Obter opções da entidade relacionada
    options, option_map, _ = get_entity_options(related_entity_name)

    # Criar combobox
    selected_value = tk.StringVar()
    combo = ttk.Combobox(
        parent_frame,
        textvariable=selected_value,
        values=options,
        state='readonly',
        width=COMBOBOX_WIDTH
    )

    # Selecionar valor atual se existir
    if current_value and current_value in option_map.values():
        for display, item_id in option_map.items():
            if item_id == current_value:
                selected_value.set(display)
                break

    combo.grid(row=row, column=1, sticky='ew', pady=5, padx=(10, 0))
    input_widgets[field] = (selected_value, option_map)

def _create_multi_relationship_field(parent_frame, field, current_value, input_widgets, row):
    """
    Cria um campo de relacionamento muitos-para-muitos (checkboxes).
    """
    related_entity_name = field  # O nome do campo é o nome da entidade relacionada
    checkbox_frame = ttk.Frame(parent_frame)
    checkbox_frame.grid(row=row, column=1, sticky='ew', pady=5, padx=(10, 0))

    # Obter opções da entidade relacionada
    _, _, checkbox_options = get_entity_options(related_entity_name)

    # Criar checkboxes
    selected_items = []
    for option_id, option_name in checkbox_options:
        var = tk.BooleanVar(value=(option_id in current_value))  # Marcar se já está na lista
        cb = ttk.Checkbutton(
            checkbox_frame,
            text=f"{option_id[:8]} - {option_name}",
            variable=var
        )
        cb.pack(anchor='w', pady=2)
        selected_items.append((option_id, var))

    input_widgets[field] = selected_items

def _create_date_field(parent_frame, field, current_value, input_widgets, row, template_data):
    """
    Cria um campo de data com placeholder.
    """
    date_entry = ttk.Entry(parent_frame, width=DEFAULT_ENTRY_WIDTH)
    date_value = str(current_value) if current_value else "YYYY-MM-DD"
    date_entry.insert(0, date_value)
    if not template_data or date_value == "YYYY-MM-DD":
        date_entry.configure(foreground='gray')
    date_entry.bind('<FocusIn>', lambda e: _clear_date_placeholder(date_entry))
    date_entry.bind('<FocusOut>', lambda e: _restore_date_placeholder(date_entry))
    date_entry.grid(row=row, column=1, sticky='ew', pady=5, padx=(10, 0))
    input_widgets[field] = date_entry

def _create_text_field(parent_frame, field, current_value, input_widgets, row):
    """
    Cria um campo de texto simples.
    """
    entry = ttk.Entry(parent_frame, width=DEFAULT_ENTRY_WIDTH)
    entry.insert(0, str(current_value) if current_value else "")
    entry.grid(row=row, column=1, sticky='ew', pady=5, padx=(10, 0))
    input_widgets[field] = entry

def _clear_date_placeholder(entry):
    """Limpa o placeholder de data quando o campo ganha foco."""
    if entry.get() == "YYYY-MM-DD":
        entry.delete(0, tk.END)
        entry.configure(foreground='black')

def _restore_date_placeholder(entry):
    """Restaura o placeholder de data se o campo ficar vazio."""
    if entry.get() == "":
        entry.insert(0, "YYYY-MM-DD")
        entry.configure(foreground='gray')

def _save_form_data(entity_name, input_widgets, form_window, on_save_callback, template_data=None):
    """
    Coleta os dados do formulário e salva.

    Args:
        entity_name (str): Nome da entidade
        input_widgets (dict): Widgets do formulário
        form_window: Janela do formulário
        on_save_callback: Função de callback após salvar
        template_data (dict): Dados originais para edição
    """
    # Coletar dados dos campos
    form_data = {}

    for field, widget in input_widgets.items():
        if isinstance(widget, list):  # É uma lista de checkboxes (relacionamento muitos-para-muitos)
            selected_ids = [item_id for item_id, var in widget if var.get()]
            form_data[field] = selected_ids
        elif isinstance(widget, tuple):  # É uma tupla (combobox: StringVar + option_map)
            selected_display, option_map = widget
            selected_id = option_map.get(selected_display.get(), "")
            form_data[field] = selected_id if selected_id else ""
        else:  # É um campo de texto normal
            value = widget.get()
            # Limpar placeholder de data se presente
            if value == "YYYY-MM-DD":
                value = ""
            form_data[field] = value

    # Adicionar ID se for edição
    if template_data:
        form_data['id'] = template_data['id']

    # Validar dados
    validation_error = validate_entity_data(entity_name, form_data)
    if validation_error:
        show_warning_dialog("Aviso", validation_error)
        return

    # Converter para JSON
    json_data = json.dumps(form_data)

    # Chamar função de save/update
    try:
        if template_data:
            # É uma atualização
            result = educanet_core.update_by_id(
                entity_name.encode('utf-8'),
                template_data['id'].encode('utf-8'),
                json_data.encode('utf-8')
            )
        else:
            # É um novo registro
            result = educanet_core.save(
                entity_name.encode('utf-8'),
                json_data.encode('utf-8')
            )

        if result == 0:  # Sucesso
            success_msg = "Registro atualizado com sucesso!" if template_data else f"{entity_name.capitalize()} cadastrado com sucesso!"
            show_info_dialog("Sucesso", success_msg)
            form_window.destroy()
            on_save_callback(entity_name)
        else:
            error_msg = "Erro ao atualizar o registro." if template_data else f"Erro ao cadastrar {entity_name}."
            show_error_dialog("Erro", error_msg)
    except Exception as e:
        show_error_dialog("Erro", f"Erro inesperado: {str(e)}")
