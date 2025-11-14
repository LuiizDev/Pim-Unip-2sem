"""
Módulo de métricas de sustentabilidade da aplicação EducAnApp.

Este módulo calcula e exibe métricas relacionadas à redução do uso de papel
e impacto ambiental positivo do sistema digital.
"""

import json
from config import educanet_core

# Constantes de cálculo de sustentabilidade
PAPER_PER_STUDENT = 2.5  # páginas de papel por aluno (boletim, ficha, etc.)
PAPER_PER_CLASS = 1.0    # páginas de papel por turma (lista, plano de aula)
PAPER_PER_TEACHER = 3.0  # páginas de papel por professor (documentos administrativos)
PAPER_PER_LESSON = 0.5   # páginas de papel por aula (chamada, conteúdo)
PAPER_PER_ACTIVITY = 1.0 # páginas de papel por atividade (descrição, avaliação)
PAPER_PER_DIARY = 0.3    # páginas de papel por registro no diário

# Fatores de conversão para impacto ambiental
CO2_PER_SHEET = 0.01    # kg de CO2 por folha de papel A4
TREES_SAVED_PER_TON = 17  # árvores salvas por tonelada de papel reciclado
WATER_PER_SHEET = 10    # litros de água por folha de papel
ENERGY_PER_SHEET = 0.05 # kWh de energia por folha de papel

def get_sustainability_metrics():
    """
    Calcula todas as métricas de sustentabilidade baseadas nos dados atuais.

    Returns:
        dict: Dicionário com todas as métricas calculadas
    """
    # Obter contagens de cada entidade
    counts = {}
    entities = json.loads(educanet_core.get_all_entities().decode('utf-8'))

    for entity in entities:
        try:
            data = json.loads(educanet_core.find_all(entity.encode('utf-8')))
            counts[entity] = len(data)
        except:
            counts[entity] = 0

    # Calcular papel economizado
    paper_saved = calculate_paper_saved(counts)

    # Calcular impactos ambientais
    environmental_impact = calculate_environmental_impact(paper_saved)

    # Calcular estatísticas adicionais
    additional_stats = calculate_additional_stats(counts)

    return {
        'counts': counts,
        'paper_saved': paper_saved,
        'environmental_impact': environmental_impact,
        'additional_stats': additional_stats
    }

def calculate_paper_saved(counts):
    """
    Calcula quantas páginas de papel foram economizadas.

    Args:
        counts (dict): Contagem de registros por entidade

    Returns:
        dict: Métricas de papel economizado
    """
    paper_students = counts.get('alunos', 0) * PAPER_PER_STUDENT
    paper_classes = counts.get('classes', 0) * PAPER_PER_CLASS
    paper_teachers = counts.get('professores', 0) * PAPER_PER_TEACHER
    paper_lessons = counts.get('aulas', 0) * PAPER_PER_LESSON
    paper_activities = counts.get('atividades', 0) * PAPER_PER_ACTIVITY
    paper_diary = counts.get('diario', 0) * PAPER_PER_DIARY

    total_paper = (paper_students + paper_classes + paper_teachers +
                   paper_lessons + paper_activities + paper_diary)

    return {
        'students': paper_students,
        'classes': paper_classes,
        'teachers': paper_teachers,
        'lessons': paper_lessons,
        'activities': paper_activities,
        'diary': paper_diary,
        'total': total_paper
    }

def calculate_environmental_impact(paper_saved):
    """
    Calcula o impacto ambiental baseado no papel economizado.

    Args:
        paper_saved (dict): Métricas de papel economizado

    Returns:
        dict: Impacto ambiental calculado
    """
    total_paper = paper_saved['total']

    co2_saved = total_paper * CO2_PER_SHEET  # kg de CO2
    trees_saved = (total_paper / 1000) / (1/TREES_SAVED_PER_TON)  # árvores
    water_saved = total_paper * WATER_PER_SHEET  # litros
    energy_saved = total_paper * ENERGY_PER_SHEET  # kWh

    return {
        'co2_saved_kg': co2_saved,
        'trees_saved': trees_saved,
        'water_saved_liters': water_saved,
        'energy_saved_kwh': energy_saved
    }

def calculate_additional_stats(counts):
    """
    Calcula estatísticas adicionais para o relatório.

    Args:
        counts (dict): Contagem de registros por entidade

    Returns:
        dict: Estatísticas adicionais
    """
    total_records = sum(counts.values())

    # Calcular eficiência por entidade
    efficiency = {}
    for entity, count in counts.items():
        if total_records > 0:
            efficiency[entity] = (count / total_records) * 100
        else:
            efficiency[entity] = 0

    return {
        'total_records': total_records,
        'efficiency_by_entity': efficiency,
        'avg_paper_per_record': PAPER_PER_STUDENT  # média aproximada
    }

def format_sustainability_report(metrics):
    """
    Formata as métricas em um relatório legível.

    Args:
        metrics (dict): Métricas calculadas

    Returns:
        str: Relatório formatado
    """
    paper = metrics['paper_saved']
    env = metrics['environmental_impact']
    stats = metrics['additional_stats']
    counts = metrics['counts']

    report = "🌱 RELATÓRIO DE SUSTENTABILIDADE - EDUCANET\n"
    report += "=" * 50 + "\n\n"

    report += "📊 REGISTROS DIGITAIS CRIADOS:\n"
    for entity, count in counts.items():
        report += f"• {entity.capitalize()}: {count} registros\n"
    report += f"• Total: {stats['total_records']} registros\n\n"

    report += "📄 PAPEL ECONOMIZADO (folhas A4):\n"
    report += f"• Alunos: {paper['students']:.1f} folhas\n"
    report += f"• Turmas: {paper['classes']:.1f} folhas\n"
    report += f"• Professores: {paper['teachers']:.1f} folhas\n"
    report += f"• Aulas: {paper['lessons']:.1f} folhas\n"
    report += f"• Atividades: {paper['activities']:.1f} folhas\n"
    report += f"• Diário: {paper['diary']:.1f} folhas\n"
    report += f"• TOTAL: {paper['total']:.1f} folhas economizadas!\n\n"

    report += "🌍 IMPACTO AMBIENTAL POSITIVO:\n"
    report += f"• CO₂ evitado: {env['co2_saved_kg']:.2f} kg\n"
    report += f"• Árvores preservadas: {env['trees_saved']:.3f}\n"
    report += f"• Água economizada: {env['water_saved_liters']:.0f} litros\n"
    report += f"• Energia economizada: {env['energy_saved_kwh']:.2f} kWh\n\n"

    report += "💡 EQUIVALÊNCIAS INTERESSANTES:\n"
    report += f"• Equivale a {paper['total']/500:.1f} resmas de papel\n"
    report += f"• Impressão necessária para {paper['total']/100:.0f} jornais\n"
    report += f"• Energia para carregar {env['energy_saved_kwh']/100:.0f} smartphones por 1 ano\n\n"

    report += "🎯 META DE SUSTENTABILIDADE:\n"
    report += "Reduzir o uso de papel em 80% nos processos educacionais\n"
    report += "Objetivo: Sistema 100% digital para gestão escolar\n\n"

    return report

def get_sustainability_summary():
    """
    Retorna um resumo rápido das métricas de sustentabilidade.

    Returns:
        str: Resumo formatado para exibição rápida
    """
    try:
        metrics = get_sustainability_metrics()
        paper = metrics['paper_saved']
        env = metrics['environmental_impact']

        summary = f"""🌱 Sustentabilidade EducAnApp

📄 {paper['total']:.0f} folhas de papel economizadas
🌳 {env['trees_saved']:.2f} árvores preservadas
💧 {env['water_saved_liters']:.0f}L de água economizados
⚡ {env['energy_saved_kwh']:.1f}kWh de energia salvos

Redução estimada de CO₂: {env['co2_saved_kg']:.1f}kg"""

        return summary
    except Exception as e:
        return f"Erro ao calcular métricas: {e}"
