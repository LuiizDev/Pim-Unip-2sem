# Educanet

Projeto Integrado Multidisciplinar

### Objetivo geral

Projetar e implementar um sistema acadêmico integrado que permita gerenciar
turmas, alunos, aulas e atividades, com funcionalidades de colaboração,
explorando práticas de engenharia de software ágil e uso de recursos de
Inteligência Artificial.

### Objetivos específicos

- Implementar algoritmos e estruturas de dados em Python aplicados a
funcionalidades de busca, ordenação e relatórios.
- Desenvolver módulos críticos em C estruturado para compreender a
base de sistemas mais próximos do hardware.
- Usar a Inteligência Artificial no desenvolvimento.

## Estrutura do Projeto

O projeto está organizado em módulos para facilitar a manutenção e compreensão:

### `app/` - Interface Gráfica (Python + Tkinter)
- `main.py` - Arquivo principal, coordena a aplicação
- `config.py` - Configurações globais e carregamento da biblioteca C
- `models.py` - Validações e formatação de dados das entidades
- `ui_components.py` - Componentes reutilizáveis da interface
- `forms.py` - Lógica de criação de formulários dinâmicos

### `core/` - Núcleo do Sistema (C)
- `educanet_core.c` - Implementação principal em C
- `educanet_core.h` - Cabeçalhos e definições
- `cJSON.c/cJSON.h` - Biblioteca JSON para C
- `educanet_core.so` - Biblioteca compilada
- `Makefile` - Script de compilação

### `database/` - Dados Persistidos
- `alunos.json` - Dados dos alunos
- `professores.json` - Dados dos professores
- `classes.json` - Dados das turmas
- `aulas.json` - Dados das aulas
- `diario.json` - Diário de classe
- `atividades.json` - Atividades escolares

## Como Executar

### 🔧 Compilação

1. **Compilar o núcleo C:**
   ```bash
   cd core
   make
   ```

   **Nota:** O sistema detecta automaticamente o sistema operacional:
   - **Linux/macOS:** Usa `libuuid` para geração de UUID
   - **Windows:** Usa `rpcrt4.lib` (biblioteca RPC) para geração de UUID

### 🚀 Execução

2. **Executar a aplicação:**
   ```bash
   cd app
   python3 main.py
   ```

### 💻 Compatibilidade

O EducAnApp é **compatível com múltiplas plataformas**:
- ✅ **Linux** (Ubuntu, Fedora, etc.)
- ✅ **macOS** (Intel e Apple Silicon)
- ✅ **Windows** (7, 8, 10, 11)

**Requisitos por sistema:**
- **Linux:** `uuid-dev` (`sudo apt install uuid-dev` no Ubuntu)
- **macOS:** Biblioteca UUID incluída no sistema
- **Windows:** Biblioteca RPC incluída no Windows SDK

### 🪟 Instruções Específicas para Windows

Para compilar no Windows, certifique-se de ter:
1. **MinGW-w64** ou **MSYS2** instalado
2. **Windows SDK** (inclui rpcrt4.lib)
3. Execute: `mingw32-make` ao invés de `make`

```bash
# No Windows com MinGW:
cd core
mingw32-make

# Ou se tiver MSYS2:
cd core
make
```

## Funcionalidades

- ✅ Gerenciamento de alunos, professores e turmas
- ✅ Cadastro e edição de aulas
- ✅ Diário de classe com presença e notas
- ✅ Sistema de atividades escolares
- ✅ Interface gráfica intuitiva
- ✅ Validações automáticas dos dados
- ✅ Relacionamentos entre entidades (1:1 e N:M)
- ✅ **Métricas de Sustentabilidade** - Acompanhe o impacto ambiental positivo

## Sustentabilidade e Meio Ambiente

O EducAnApp foi desenvolvido com foco na **redução do uso de papel** em processos educacionais, contribuindo para um futuro mais sustentável.

### 🌱 Impacto Ambiental Calculado

O sistema calcula automaticamente o impacto ambiental baseado nos registros digitais criados:

- **📄 Papel Economizado**: Cada registro digital substitui documentos em papel
- **🌳 Árvores Preservadas**: Redução no desmatamento para produção de papel
- **💧 Água Economizada**: Menor consumo de água nos processos produtivos
- **⚡ Energia Salva**: Redução no consumo energético
- **🌍 CO₂ Evitado**: Diminuição das emissões de gases do efeito estufa

### 📊 Métricas Disponíveis

Acesse as métricas de sustentabilidade através do botão **"🌱 Sustentabilidade"** na interface principal. O relatório inclui:

- Contagem total de registros digitais por categoria
- Cálculo de papel economizado em folhas A4
- Impacto ambiental detalhado (CO₂, água, energia)
- Equivalências práticas (resmas de papel, jornais, etc.)
- Metas de sustentabilidade atingidas

### 🎯 Objetivos de Sustentabilidade

- **Reduzir 80%** do uso de papel nos processos educacionais
- **Sistema 100% digital** para gestão escolar
- **Monitoramento contínuo** do impacto ambiental positivo
- **Conscientização** sobre práticas sustentáveis na educação