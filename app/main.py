"""
Aplicação principal EducAnApp - Sistema de Gestão Educacional.

Esta aplicação permite gerenciar alunos, professores, aulas, turmas,
diário de classe e atividades escolares através de uma interface gráfica.
"""

import json
import tkinter as tk
from tkinter import ttk

# Importar módulos da aplicação
from config import educanet_core, WINDOW_WIDTH, WINDOW_HEIGHT
from ui_components import (
    create_entity_card,
    create_scrollable_frame,
    center_window,
    show_confirmation_dialog,
    show_info_dialog,
    show_error_dialog
)
from forms import create_select_entity_window, create_entity_form
from models import format_entity_display_data
from sustainability import get_sustainability_summary, format_sustainability_report, get_sustainability_metrics

class EducAnApp:
    """
    Classe principal da aplicação EducAnApp.

    Esta classe gerencia a interface principal e coordena as operações
    entre os diferentes módulos da aplicação.
    """

    def __init__(self, root):
        """
        Inicializa a aplicação principal.

        Args:
            root: Janela raiz do tkinter
        """
        self.root = root
        self.root.title("Educanet - Painel")

        # Centralizar a janela na tela
        self.center_window(WINDOW_WIDTH, WINDOW_HEIGHT)

        # Estado da aplicação
        self.current_entity = None

        # Criar interface
        self.create_widgets()
        self.create_scrollable_frame()

        # Inicializar o sistema
        educanet_core.init()
        print("✅ Educanet inicializado com sucesso")

    def center_window(self, width, height):
        """
        Centraliza a janela na tela.

        Args:
            width (int): Largura da janela
            height (int): Altura da janela
        """
        center_window(self.root, width, height)

    def create_scrollable_frame(self):
        """
        Cria um frame com scroll vertical para exibir os cards das entidades.
        """
        self.cards_frame, self.canvas = create_scrollable_frame(self.root)

    def create_widgets(self):
        """
        Cria os widgets da interface principal (botões de navegação).
        """
        # Frame superior com botões de navegação
        top_frame = ttk.Frame(self.root)
        top_frame.pack(side=tk.TOP, pady=10, fill='x')

        # Botões para as entidades existentes
        entities = json.loads(educanet_core.get_all_entities().decode('utf-8'))
        for entity in entities:
            btn_entity = ttk.Button(
                top_frame,
                text=entity,
                command=lambda e=entity: self.set_current_entity(e)
            )
            btn_entity.pack(side=tk.LEFT, padx=5, expand=True, fill='x')

        # Frame inferior com botões especiais
        bottom_frame = ttk.Frame(self.root)
        bottom_frame.pack(side=tk.TOP, pady=(0, 10), fill='x')

        # Botão "Cadastrar" para criar uma nova entidade
        btn_new = ttk.Button(
            bottom_frame,
            text="Cadastrar",
            command=self.create_new_entity,
            style='Accent.TButton'
        )
        btn_new.pack(side=tk.LEFT, padx=5, expand=True, fill='x')

        # Botão "Sustentabilidade" para ver métricas ambientais
        btn_sustainability = ttk.Button(
            bottom_frame,
            text="🌱 Sustentabilidade",
            command=self.show_sustainability_report
        )
        btn_sustainability.pack(side=tk.LEFT, padx=5, expand=True, fill='x')

    def create_new_entity(self):
        """
        Abre uma janela para selecionar o tipo de entidade a ser cadastrada.
        """
        create_select_entity_window(self.root, self.create_entity_form)

    def show_sustainability_report(self):
        """
        Mostra o relatório completo de sustentabilidade em uma nova janela.
        """
        # Criar janela do relatório
        report_window = tk.Toplevel(self.root)
        report_window.title("EducAnApp - Relatório de Sustentabilidade")
        center_window(report_window, 700, 600)

        # Frame principal
        main_frame = ttk.Frame(report_window, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Título
        title_label = ttk.Label(
            main_frame,
            text="🌱 Relatório de Sustentabilidade",
            font=("Helvetica", 16, "bold")
        )
        title_label.pack(pady=(0, 20))

        # Área de texto com scroll para o relatório
        text_frame = ttk.Frame(main_frame)
        text_frame.pack(fill=tk.BOTH, expand=True)

        # Text widget com scrollbar
        text_widget = tk.Text(
            text_frame,
            wrap=tk.WORD,
            font=("Courier", 10),
            padx=10,
            pady=10
        )
        scrollbar = ttk.Scrollbar(text_frame, command=text_widget.yview)
        text_widget.configure(yscrollcommand=scrollbar.set)

        # Empacotar
        text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Obter e inserir o relatório
        try:
            report = format_sustainability_report(get_sustainability_metrics())
            text_widget.insert(tk.END, report)
            text_widget.config(state=tk.DISABLED)  # Tornar somente leitura
        except Exception as e:
            text_widget.insert(tk.END, f"Erro ao gerar relatório: {e}")
            text_widget.config(state=tk.DISABLED)

        # Frame para botões
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill='x', pady=(20, 0))

        # Botão fechar
        btn_close = ttk.Button(
            button_frame,
            text="Fechar",
            command=report_window.destroy
        )
        btn_close.pack(side=tk.RIGHT)

        # Botão atualizar
        btn_refresh = ttk.Button(
            button_frame,
            text="Atualizar",
            command=lambda: self._refresh_sustainability_report(text_widget)
        )
        btn_refresh.pack(side=tk.RIGHT, padx=(0, 10))

    def _refresh_sustainability_report(self, text_widget):
        """
        Atualiza o conteúdo do relatório de sustentabilidade.

        Args:
            text_widget: Widget de texto a ser atualizado
        """
        try:
            # Limpar conteúdo atual
            text_widget.config(state=tk.NORMAL)
            text_widget.delete(1.0, tk.END)

            # Inserir relatório atualizado
            report = format_sustainability_report(get_sustainability_metrics())
            text_widget.insert(tk.END, report)
            text_widget.config(state=tk.DISABLED)

        except Exception as e:
            text_widget.config(state=tk.NORMAL)
            text_widget.delete(1.0, tk.END)
            text_widget.insert(tk.END, f"Erro ao atualizar relatório: {e}")
            text_widget.config(state=tk.DISABLED)

    def create_entity_form(self, entity_name):
        """
        Cria um formulário para cadastrar uma nova entidade.

        Args:
            entity_name (str): Nome da entidade a ser criada
        """
        create_entity_form(self.root, entity_name, self.on_entity_saved)

    def on_entity_saved(self, entity_name):
        """
        Callback chamado após salvar uma entidade com sucesso.

        Args:
            entity_name (str): Nome da entidade que foi salva
        """
        # Recarregar os cards se a entidade atual for a mesma
        if self.current_entity == entity_name:
            self.set_current_entity(entity_name)

    def set_current_entity(self, entity_name):
        """
        Atualiza a entidade atual e recarrega os dados para exibição.

        Args:
            entity_name (str): Nome da entidade a ser exibida
        """
        self.current_entity = entity_name
        print(f"✅ Entidade atual alterada para: {self.current_entity}")

        # Limpar cards existentes
        for widget in self.cards_frame.winfo_children():
            widget.destroy()

        # Resetar a posição do canvas
        self.canvas.yview_moveto(0)

        # Carregar novos cards
        self.load_all_cards(entity_name)

    def delete_entity(self, entity_name, entity_id):
        """
        Deleta uma entidade após confirmação do usuário.

        Args:
            entity_name (str): Nome da entidade
            entity_id (str): ID da entidade a ser deletada
        """
        # Confirmar antes de deletar
        if show_confirmation_dialog(
            "Confirmar Exclusão",
            f"Tem certeza que deseja excluir este registro?\n\nID: {entity_id[:8]}"
        ):
            result = educanet_core.delete_by_id(
                entity_name.encode('utf-8'),
                entity_id.encode('utf-8')
            )

            if result == 0:  # Sucesso
                show_info_dialog("Sucesso", "Registro excluído com sucesso!")
                # Recarregar os cards
                self.set_current_entity(entity_name)
            else:
                show_error_dialog("Erro", "Erro ao excluir o registro.")

    def edit_entity(self, entity_name, entity_id, current_data):
        """
        Abre um formulário para editar uma entidade existente.

        Args:
            entity_name (str): Nome da entidade
            entity_id (str): ID da entidade a ser editada
            current_data (dict): Dados atuais da entidade
        """
        create_entity_form(self.root, entity_name, self.on_entity_saved, current_data)

    def load_all_cards(self, entity_name):
        """
        Carrega e exibe todos os cards para uma entidade específica.

        Args:
            entity_name (str): Nome da entidade cujos dados serão exibidos
        """
        print(f"Carregando todos os cards para {entity_name}...")
        result = json.loads(educanet_core.find_all(entity_name.encode('utf-8')))

        for item in result:
            # Formatar dados para exibição
            item_name, item_description = format_entity_display_data(entity_name, item)

            # Obter IDs para exibição
            item_id = item.get('id', None)
            item_id_short = item_id[:8] if item_id else "N/A"

            print(f"Criando card para {item_name}...")

            # Criar funções de callback para os botões
            edit_cmd = lambda item=item, eid=item_id: self.edit_entity(entity_name, eid, item)
            delete_cmd = lambda eid=item_id: self.delete_entity(entity_name, eid)

            # Criar o card na interface
            create_entity_card(
                self.cards_frame,
                f"{item_id_short} - {item_name}",
                item_description,
                edit_cmd,
                delete_cmd
            )

# --- Bloco principal para rodar a aplicação ---
if __name__ == "__main__":
    root = tk.Tk()       # Cria a janela raiz
    app = EducAnApp(root)  # Cria a instância da nossa aplicação
    root.mainloop()      # Inicia o loop da interface
