"""
Definições de modelos e validações da aplicação EducAnApp.

Este arquivo contém:
- Validações específicas para cada tipo de entidade
- Lógica de formatação de dados para exibição
- Constantes relacionadas aos modelos
"""

import json
from config import educanet_core

def validate_entity_data(entity_name, data):
    """
    Valida os dados de uma entidade antes de salvar.

    Args:
        entity_name (str): Nome da entidade ('alunos', 'classes', etc.)
        data (dict): Dados a serem validados

    Returns:
        str or None: Mensagem de erro se inválido, None se válido
    """
    validation_error = None

    if entity_name == "alunos":
        if not data.get('nome', '').strip():
            validation_error = "O campo 'Nome' é obrigatório para alunos."
        elif not data.get('email', '').strip():
            validation_error = "O campo 'Email' é obrigatório para alunos."

    elif entity_name == "classes":
        if not data.get('nome', '').strip():
            validation_error = "O campo 'Nome' é obrigatório para turmas."

    elif entity_name == "professores":
        if not data.get('nome', '').strip():
            validation_error = "O campo 'Nome' é obrigatório para professores."

    elif entity_name == "aulas":
        if not data.get('nome', '').strip():
            validation_error = "O campo 'Nome' é obrigatório para aulas."
        elif not data.get('classe_id', '').strip():
            validation_error = "É obrigatório selecionar uma turma para a aula."
        elif not data.get('professor_id', '').strip():
            validation_error = "É obrigatório selecionar um professor para a aula."

    elif entity_name == "diario":
        if not data.get('aula_id', '').strip():
            validation_error = "É obrigatório selecionar uma aula."
        elif not data.get('aluno_id', '').strip():
            validation_error = "É obrigatório selecionar um aluno."

    elif entity_name == "atividades":
        if not data.get('titulo', '').strip():
            validation_error = "O campo 'Título' é obrigatório para atividades."
        elif not data.get('classe_id', '').strip():
            validation_error = "É obrigatório selecionar uma turma para a atividade."

    else:
        # Validação genérica para entidades desconhecidas
        if not any(data.values()):  # Se nenhum campo foi preenchido
            validation_error = "Pelo menos um campo deve ser preenchido."

    return validation_error

def format_entity_display_data(entity_name, item):
    """
    Formata os dados de uma entidade para exibição em cards.

    Args:
        entity_name (str): Nome da entidade
        item (dict): Dados da entidade

    Returns:
        tuple: (nome_principal, descricao)
    """
    if entity_name == "alunos":
        item_name = item.get('nome', 'Sem nome')
        item_description = f"Email: {item.get('email', 'N/A')} | RA: {item.get('ra', 'N/A')}"

    elif entity_name == "classes":
        item_name = item.get('nome', 'Turma sem nome')
        alunos_count = len(item.get('alunos', []))
        item_description = f"Alunos matriculados: {alunos_count}"

    elif entity_name == "professores":
        item_name = item.get('nome', 'Professor sem nome')
        item_description = "Professor"

    elif entity_name == "aulas":
        # Prioriza nome se existir, senão usa conteúdo
        item_name = item.get('nome', item.get('conteudo', 'Aula sem nome/conteúdo'))
        item_description = f"Data: {item.get('data', 'N/A')} | Horário: {item.get('horario', 'N/A')}"

    elif entity_name == "diario":
        presenca = "Presente" if item.get('presenca', False) else "Ausente"
        nota = item.get('nota', 'N/A')
        if nota and nota != 'N/A':
            item_name = f"{presenca} - Nota: {nota}"
        else:
            item_name = f"{presenca}"
        item_description = f"Aula ID: {item.get('aula_id', 'N/A')[:8]}"

    elif entity_name == "atividades":
        item_name = item.get('titulo', 'Atividade sem título')
        item_description = f"Entrega: {item.get('data_entrega', 'N/A')} | Nota máx: {item.get('nota_maxima', 'N/A')}"

    else:
        # Fallback para entidades desconhecidas
        item_name = item.get('nome', item.get('titulo', item.get('id', 'Sem nome')[:8]))
        item_description = "Entidade"

    return item_name, item_description

def get_entity_options(related_entity_name):
    """
    Obtém opções de uma entidade relacionada para combobox/checklists.

    Args:
        related_entity_name (str): Nome da entidade relacionada

    Returns:
        tuple: (opções_para_combobox, mapa_display_para_id, lista_para_checkboxes)
    """
    try:
        related_data = json.loads(educanet_core.find_all(related_entity_name.encode('utf-8')))
        options = [""]  # Começar com opção vazia
        option_map = {"": ""}  # Mapear display para ID
        checkbox_options = []

        for item in related_data:
            item_id = item.get('id', '')
            item_name = item.get('nome', '')

            # Evitar mostrar ID duplicado se nome não existir
            if item_name and item_name != item_id[:8]:
                display_text = f"{item_id[:8]} - {item_name}"
            else:
                # Para entidades que não têm nome, usar apenas o ID abreviado
                display_text = item_id[:8]

            options.append(display_text)
            option_map[display_text] = item_id
            checkbox_options.append((item_id, item_name or item_id[:8]))

        return options, option_map, checkbox_options

    except Exception as e:
        print(f"Erro ao carregar opções para {related_entity_name}: {e}")
        return [""], {"": ""}, []
