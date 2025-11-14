"""
Arquivo de configuração da aplicação EducAnApp.

Este arquivo contém todas as configurações globais, carregamento da biblioteca C
e definições de tipos ctypes.
"""

import os
import ctypes

# --- Configurações da Biblioteca C ---

# Define o nome da biblioteca com base no sistema operacional
if os.name == 'nt':  # Windows
    LIB_NAME = 'educanet_core.dll'
else:  # Linux ou macOS
    LIB_NAME = 'educanet_core.so'

# Constrói o caminho relativo para a biblioteca
# (Sobe um nível de 'app/' e entra em 'core/')
LIB_PATH = os.path.join(os.path.dirname(__file__), '..', 'core', LIB_NAME)

# Carrega a biblioteca na memória
try:
    educanet_core = ctypes.CDLL(LIB_PATH)
    print(f"✅ Biblioteca carregada com sucesso de: {LIB_PATH}")
except OSError as e:
    print(f"❌ ERRO AO CARREGAR A BIBLIOTECA: {e}")
    print(f"Verifique se o arquivo '{LIB_NAME}' existe em '{os.path.dirname(LIB_PATH)}'")
    exit()

# --- Configuração dos Tipos ctypes ---

# Função init - inicializa o sistema
educanet_core.init.argtypes = []
educanet_core.init.restype = ctypes.c_char_p

# Função save - salva uma nova entidade
educanet_core.save.argtypes = [ctypes.c_char_p, ctypes.c_char_p]
educanet_core.save.restype = ctypes.c_int

# Função find_by_id - encontra entidade por ID
educanet_core.find_by_id.argtypes = [ctypes.c_char_p, ctypes.c_char_p]
educanet_core.find_by_id.restype = ctypes.c_char_p

# Função delete_by_id - deleta entidade por ID
educanet_core.delete_by_id.argtypes = [ctypes.c_char_p, ctypes.c_char_p]
educanet_core.delete_by_id.restype = ctypes.c_int

# Função update_by_id - atualiza entidade por ID
educanet_core.update_by_id.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_char_p]
educanet_core.update_by_id.restype = ctypes.c_int

# Função find_all - encontra todas as entidades de um tipo
educanet_core.find_all.argtypes = [ctypes.c_char_p]
educanet_core.find_all.restype = ctypes.c_char_p

# Função get_all_entities - retorna lista de todas as entidades disponíveis
educanet_core.get_all_entities.argtypes = []
educanet_core.get_all_entities.restype = ctypes.c_char_p

# --- Constantes da Aplicação ---

# Dimensões da janela principal
WINDOW_WIDTH = 768
WINDOW_HEIGHT = 400

# Mapeamento de campos de relacionamento para entidades
ENTITY_MAPPING = {
    'classe_id': 'classes',
    'professor_id': 'professores',
    'aluno_id': 'alunos',
    'aula_id': 'aulas'
}

# Campos que são considerados campos de data
DATE_FIELDS = ['data', 'data_entrega']

# Tamanho padrão dos campos de entrada
DEFAULT_ENTRY_WIDTH = 30

# Largura dos combobox
COMBOBOX_WIDTH = 35
