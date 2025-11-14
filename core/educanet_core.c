#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifdef _WIN32
    #include <Rpc.h>
    #include <sys/stat.h>
#else
    #include <sys/stat.h>
    #include <uuid/uuid.h>
#endif

#include "cJSON.h"

// Entidades válidas
const char* VALID_ENTITIES[] = {
  "classes",
  "alunos",
  "professores",
  "aulas",
  "diario",
  "atividades",
  NULL,
};

// Caminho do banco de dados
const char* DATABASE_PATH = "../database";

// Retorna um array JSON de todas as entidades
__declspec(dllexport) char* get_all_entities() {
  cJSON* json_array = cJSON_CreateArray();

  // Obtém todas as entidades de VALID_ENTITIES
  for (int i = 0; VALID_ENTITIES[i] != NULL; i++) {
    cJSON_AddItemToArray(json_array, cJSON_CreateString(VALID_ENTITIES[i]));
  }

  // Retorna o array JSON
  char* json_string = cJSON_Print(json_array);
  cJSON_Delete(json_array);

  return json_string;
}

// Gera o nome do arquivo JSON para uma entidade
static const char* generate_json_filename(const char* entity) {
  char* json_filename = malloc(strlen(DATABASE_PATH) + strlen(entity) + 5);

  strcpy(json_filename, DATABASE_PATH);
  strcat(json_filename, "/");
  strcat(json_filename, entity);
  strcat(json_filename, ".json");

  return (const char*)json_filename;
}

// Verifica se um caminho é um diretório
static int is_directory(const char *path) {
  struct stat st;

  if (stat(path, &st) == 0) {
    return S_ISDIR(st.st_mode);
  }

  return 0;

}

// Gera uma string UUID
static char* generate_uuid_string() {
#ifdef _WIN32
  // Implementação para Windows usando RPC
  UUID uuid;
  RPC_CSTR uuid_str_rpc;
  char* uuid_str = malloc(37); // String UUID tem 36 caracteres + terminador nulo

  // Gera um UUID aleatório
  UuidCreate(&uuid);

  // Converte o UUID para string
  UuidToStringA(&uuid, &uuid_str_rpc);

  // Copia a string e converte para minúsculas
  strcpy(uuid_str, (char*)uuid_str_rpc);

  // Libera a string RPC
  RpcStringFreeA(&uuid_str_rpc);

  return uuid_str;
#else
  // Implementação para Linux/macOS usando libuuid
  uuid_t binuuid;
  char* uuid_str = malloc(37); // String UUID tem 36 caracteres + terminador nulo

  // Gera um UUID aleatório
  uuid_generate(binuuid);

  // Converte o UUID para string
  uuid_unparse_lower(binuuid, uuid_str);

  return uuid_str;
#endif
}

// Cria dados de exemplo para cada entidade para garantir que os formulários funcionem
__declspec(dllexport) void create_sample_data(const char* entity) {
  const char* entity_filename = generate_json_filename(entity);
  FILE* file = fopen(entity_filename, "w");

  if (file == NULL) {
    printf("Erro: Falha ao criar arquivo de dados de exemplo: %s\n", entity);
    return;
  }

  cJSON* json_array = cJSON_CreateArray();

  if (strcmp(entity, "alunos") == 0) {
    // Cria estudante de exemplo
    cJSON* student = cJSON_CreateObject();
    char* student_id = generate_uuid_string();
    cJSON_AddStringToObject(student, "id", student_id);
    cJSON_AddStringToObject(student, "nome", "João Silva");
    cJSON_AddStringToObject(student, "email", "joao.silva@email.com");
    cJSON_AddStringToObject(student, "ra", "12345678901");
    cJSON_AddItemToArray(json_array, student);
    free(student_id);
  }
  else if (strcmp(entity, "classes") == 0) {
    // Cria turma de exemplo
    cJSON* class_obj = cJSON_CreateObject();
    char* class_id = generate_uuid_string();
    char* student_id = generate_uuid_string();

    cJSON_AddStringToObject(class_obj, "id", class_id);
    cJSON_AddStringToObject(class_obj, "nome", "Turma de Programação 2025");
    cJSON* alunos_array = cJSON_CreateArray();
    cJSON_AddItemToArray(alunos_array, cJSON_CreateString(student_id));
    cJSON_AddItemToObject(class_obj, "alunos", alunos_array);
    cJSON_AddItemToArray(json_array, class_obj);

    free(class_id);
    free(student_id);
  }
  else if (strcmp(entity, "professores") == 0) {
    // Cria professor de exemplo
    cJSON* professor = cJSON_CreateObject();
    char* professor_id = generate_uuid_string();
    cJSON_AddStringToObject(professor, "id", professor_id);
    cJSON_AddStringToObject(professor, "nome", "Maria Santos");
    cJSON_AddStringToObject(professor, "email", "maria.santos@email.com");
    cJSON_AddStringToObject(professor, "materia", "Lógica de Programação");
    cJSON_AddItemToArray(json_array, professor);
    free(professor_id);
  }
  else if (strcmp(entity, "aulas") == 0) {
    // Cria aula de exemplo - precisamos obter IDs existentes de outras entidades
    // Por enquanto, usaremos IDs placeholder que serão substituídos por reais
    cJSON* aula = cJSON_CreateObject();
    char* aula_id = generate_uuid_string();
    cJSON_AddStringToObject(aula, "id", aula_id);
    cJSON_AddStringToObject(aula, "classe_id", "placeholder-class-id");
    cJSON_AddStringToObject(aula, "professor_id", "placeholder-professor-id");
    cJSON_AddStringToObject(aula, "data", "2025-01-15");
    cJSON_AddStringToObject(aula, "horario", "08:00-10:00");
    cJSON_AddStringToObject(aula, "nome", "Introdução à Lógica de Programação");
    cJSON_AddStringToObject(aula, "observacoes", "Aula inaugural da disciplina");
    cJSON_AddItemToArray(json_array, aula);
    free(aula_id);
  }
  else if (strcmp(entity, "diario") == 0) {
    // Cria entrada do diário de exemplo
    cJSON* diario = cJSON_CreateObject();
    char* diario_id = generate_uuid_string();
    cJSON_AddStringToObject(diario, "id", diario_id);
    cJSON_AddStringToObject(diario, "aula_id", "placeholder-lesson-id");
    cJSON_AddStringToObject(diario, "aluno_id", "placeholder-student-id");
    cJSON_AddBoolToObject(diario, "presenca", 1);  // Usa 1 para verdadeiro
    cJSON_AddNumberToObject(diario, "nota", 9.5);
    cJSON_AddStringToObject(diario, "observacoes", "Participação excelente na aula");
    cJSON_AddItemToArray(json_array, diario);
    free(diario_id);
  }
  else if (strcmp(entity, "atividades") == 0) {
    // Cria atividade de exemplo
    cJSON* atividade = cJSON_CreateObject();
    char* atividade_id = generate_uuid_string();
    cJSON_AddStringToObject(atividade, "id", atividade_id);
    cJSON_AddStringToObject(atividade, "classe_id", "placeholder-class-id");
    cJSON_AddStringToObject(atividade, "titulo", "Exercícios de Lógica Básica");
    cJSON_AddStringToObject(atividade, "descricao", "Resolver os problemas de lógica apresentados em aula");
    cJSON_AddStringToObject(atividade, "data_entrega", "2025-01-20");
    cJSON_AddStringToObject(atividade, "arquivo", "exercicios_logica.pdf");
    cJSON* alunos_entregaram = cJSON_CreateArray();
    cJSON_AddItemToArray(alunos_entregaram, cJSON_CreateString("placeholder-student-id"));
    cJSON_AddItemToObject(atividade, "alunos_entregaram", alunos_entregaram);
    cJSON_AddNumberToObject(atividade, "nota_maxima", 10);
    cJSON_AddItemToArray(json_array, atividade);
    free(atividade_id);
  }

  // Escreve o array JSON no arquivo
  char* json_string = cJSON_Print(json_array);
  fwrite(json_string, 1, strlen(json_string), file);
  free(json_string);
  cJSON_Delete(json_array);

  fclose(file);
  printf("Dados de exemplo criados para entidade: %s\n", entity);
}

// Cria dados de exemplo com relacionamentos adequados
__declspec(dllexport) void create_sample_data_with_relationships() {
  // A ordem importa: criar entidades independentes primeiro, depois as dependentes
  const char* creation_order[] = {
    "alunos",      // Independente
    "professores", // Independente
    "classes",     // Depende de alunos
    "aulas",       // Depende de classes e professores
    "diario",      // Depende de aulas e alunos
    "atividades",  // Depende de classes e alunos
    NULL
  };

  // Armazena IDs gerados para relacionamentos
  char* student_id = NULL;
  char* professor_id = NULL;
  char* class_id = NULL;
  char* lesson_id = NULL;

  for (int i = 0; creation_order[i] != NULL; i++) {
    const char* entity = creation_order[i];
    const char* entity_filename = generate_json_filename(entity);
    FILE* file = fopen(entity_filename, "w");

    if (file == NULL) {
      printf("Erro: Falha ao criar arquivo de dados de exemplo: %s\n", entity);
      continue;
    }

    cJSON* json_array = cJSON_CreateArray();

    if (strcmp(entity, "alunos") == 0) {
      // Cria estudante de exemplo
      student_id = generate_uuid_string();
      cJSON* student = cJSON_CreateObject();
      cJSON_AddStringToObject(student, "id", student_id);
      cJSON_AddStringToObject(student, "nome", "João Silva");
      cJSON_AddStringToObject(student, "email", "joao.silva@email.com");
      cJSON_AddStringToObject(student, "ra", "12345678901");
      cJSON_AddItemToArray(json_array, student);
    }
    else if (strcmp(entity, "professores") == 0) {
      // Cria professor de exemplo
      professor_id = generate_uuid_string();
      cJSON* professor = cJSON_CreateObject();
      cJSON_AddStringToObject(professor, "id", professor_id);
      cJSON_AddStringToObject(professor, "nome", "Maria Santos");
      cJSON_AddStringToObject(professor, "email", "maria.santos@email.com");
      cJSON_AddStringToObject(professor, "materia", "Lógica de Programação");
      cJSON_AddItemToArray(json_array, professor);
    }
    else if (strcmp(entity, "classes") == 0) {
      // Cria turma de exemplo
      class_id = generate_uuid_string();
      cJSON* class_obj = cJSON_CreateObject();
      cJSON_AddStringToObject(class_obj, "id", class_id);
      cJSON_AddStringToObject(class_obj, "nome", "Turma de Programação 2025");
      cJSON* alunos_array = cJSON_CreateArray();
      cJSON_AddItemToArray(alunos_array, cJSON_CreateString(student_id));
      cJSON_AddItemToObject(class_obj, "alunos", alunos_array);
      cJSON_AddItemToArray(json_array, class_obj);
    }
    else if (strcmp(entity, "aulas") == 0) {
      // Cria aula de exemplo
      lesson_id = generate_uuid_string();
      cJSON* aula = cJSON_CreateObject();
      cJSON_AddStringToObject(aula, "id", lesson_id);
      cJSON_AddStringToObject(aula, "classe_id", class_id);
      cJSON_AddStringToObject(aula, "professor_id", professor_id);
      cJSON_AddStringToObject(aula, "data", "2025-01-15");
      cJSON_AddStringToObject(aula, "horario", "08:00-10:00");
      cJSON_AddStringToObject(aula, "nome", "Introdução à Lógica de Programação");
      cJSON_AddStringToObject(aula, "observacoes", "Aula inaugural da disciplina");
      cJSON_AddItemToArray(json_array, aula);
    }
    else if (strcmp(entity, "diario") == 0) {
      // Cria entrada do diário de exemplo
      cJSON* diario = cJSON_CreateObject();
      char* diario_id = generate_uuid_string();
      cJSON_AddStringToObject(diario, "id", diario_id);
      cJSON_AddStringToObject(diario, "aula_id", lesson_id);
      cJSON_AddStringToObject(diario, "aluno_id", student_id);
      cJSON_AddBoolToObject(diario, "presenca", 1);  // Usa 1 para verdadeiro
      cJSON_AddNumberToObject(diario, "nota", 9.5);
      cJSON_AddStringToObject(diario, "observacoes", "Participação excelente na aula");
      cJSON_AddItemToArray(json_array, diario);
      free(diario_id);
    }
    else if (strcmp(entity, "atividades") == 0) {
      // Cria atividade de exemplo
      cJSON* atividade = cJSON_CreateObject();
      char* atividade_id = generate_uuid_string();
      cJSON_AddStringToObject(atividade, "id", atividade_id);
      cJSON_AddStringToObject(atividade, "classe_id", class_id);
      cJSON_AddStringToObject(atividade, "titulo", "Exercícios de Lógica Básica");
      cJSON_AddStringToObject(atividade, "descricao", "Resolver os problemas de lógica apresentados em aula");
      cJSON_AddStringToObject(atividade, "data_entrega", "2025-01-20");
      cJSON_AddStringToObject(atividade, "arquivo", "exercicios_logica.pdf");
      cJSON* alunos_entregaram = cJSON_CreateArray();
      cJSON_AddItemToArray(alunos_entregaram, cJSON_CreateString(student_id));
      cJSON_AddItemToObject(atividade, "alunos_entregaram", alunos_entregaram);
      cJSON_AddNumberToObject(atividade, "nota_maxima", 10);
      cJSON_AddItemToArray(json_array, atividade);
      free(atividade_id);
    }

    // Escreve o array JSON no arquivo
    char* json_string = cJSON_Print(json_array);
    fwrite(json_string, 1, strlen(json_string), file);
    free(json_string);
    cJSON_Delete(json_array);

    fclose(file);
    printf("Dados de exemplo criados para entidade: %s\n", entity);
  }

  // Libera IDs alocados
  free(student_id);
  free(professor_id);
  free(class_id);
  free(lesson_id);
}

// Gera todos os arquivos de entidades no diretório do banco de dados
__declspec(dllexport) const char* init() {

  if (!is_directory(DATABASE_PATH)) {
    printf("Diretório do banco de dados não existe, criando...\n");

    if (mkdir(DATABASE_PATH) != 0) {
      printf("Erro: Falha ao criar diretório do banco de dados\n");
      return NULL;
    }

    printf("Diretório do banco de dados criado com sucesso\n");
  } else {
    printf("Diretório do banco de dados já existe\n");
  }

  // Verifica se algum arquivo de entidade existe - se nenhum existir, cria dados de exemplo
  int has_existing_data = 0;
  for (int i = 0; VALID_ENTITIES[i] != NULL; i++) {
    const char* entity_filename = generate_json_filename(VALID_ENTITIES[i]);
    FILE* file = fopen(entity_filename, "r");
    if (file != NULL) {
      fclose(file);
      has_existing_data = 1;
      break;
    }
  }

  // Se não há dados existentes, cria dados de exemplo com relacionamentos
  if (!has_existing_data) {
    create_sample_data_with_relationships();
  } else {
    printf("Banco de dados já contém dados, pulando criação de dados de exemplo\n");
  }

  return NULL;
}

static cJSON* get_json(FILE* file) {
  if (file == NULL) {
    printf("Erro: Arquivo é NULL\n");
    return NULL;
  }

  // Lê o conteúdo do arquivo
  fseek(file, 0, SEEK_END);
  long file_size = ftell(file);
  fseek(file, 0, SEEK_SET);
  char* file_content = malloc(file_size + 1);
  fread(file_content, 1, file_size, file);
  file_content[file_size] = '\0';


  // Faz o parse do array JSON do conteúdo do arquivo
  cJSON* json_array = cJSON_Parse(file_content);
  if (json_array == NULL) {
    printf("Erro: Falha ao fazer parse do array JSON do arquivo\n");
    return NULL;
  }

  // Fecha o arquivo
  fclose(file);

  return json_array;
}

__declspec(dllexport) int save(const char* entity, const char* json_object_string) {
  FILE* file = NULL;
  file = fopen(generate_json_filename(entity), "r");
  if (file == NULL) {
    printf("Erro: Falha ao abrir arquivo: %s\n", entity);
    return -1;
  }
  // Obtém JSON da entidade
  cJSON* json_array = get_json(file);

  if (json_array == NULL) {
    printf("Erro: Falha ao obter array JSON do arquivo: %s\n", entity);
    return -2;
  }

  // Faz o parse da string do objeto JSON para um objeto JSON
  cJSON* json_object = cJSON_Parse(json_object_string);
  if (json_object == NULL) {
    printf("Erro: Falha ao fazer parse da string do objeto JSON: %s\n", json_object_string);
    return -3;
  }

  // Adiciona id ao objeto JSON
#ifdef _WIN32
  // Implementação para Windows usando RPC
  UUID uuid;
  RPC_CSTR uuid_str_rpc;
  char uuid_str[37];

  // Gera um UUID aleatório
  UuidCreate(&uuid);

  // Converte o UUID para string
  UuidToStringA(&uuid, &uuid_str_rpc);

  // Copia a string
  strcpy(uuid_str, (char*)uuid_str_rpc);

  // Libera a string RPC
  RpcStringFreeA(&uuid_str_rpc);

  // Adiciona o UUID ao objeto JSON
  cJSON_AddStringToObject(json_object, "id", uuid_str);
#else
  // Implementação para Linux/macOS usando libuuid
  uuid_t binuuid;
  char uuid_str[37];

  // Gera um UUID aleatório
  uuid_generate(binuuid);

  // Converte o UUID para string
  uuid_unparse_lower(binuuid, uuid_str);

  // Adiciona o UUID ao objeto JSON
  cJSON_AddStringToObject(json_object, "id", uuid_str);
#endif

  // Anexa o objeto JSON ao array JSON
  cJSON_AddItemToArray(json_array, json_object);


  // Abre o arquivo em modo de escrita
  file = fopen(generate_json_filename(entity), "w");
  if (file == NULL) {
    printf("Erro: Falha ao abrir arquivo: %s\n", entity);
    return -4;
  }

  // Escreve o array JSON no arquivo
  char* json_string = cJSON_Print(json_array);
  fwrite(json_string, 1, strlen(json_string), file);
  free(json_string);
  cJSON_Delete(json_array);

  fclose(file);
  return 0;
}

__declspec(dllexport) char* find_all(const char* entity) {
  FILE* file = NULL;
  file = fopen(generate_json_filename(entity), "r");

  if (file == NULL) {
    printf("Erro: Falha ao abrir arquivo: %s\n", entity);
    return NULL;
  }

  // Obtém JSON da entidade
  cJSON* json_array = get_json(file);

  if (json_array == NULL) {
    printf("Erro: Falha ao obter array JSON do arquivo: %s\n", entity);
    return NULL;
  }

  // Retorna o array JSON
  return cJSON_Print(json_array);
}


__declspec(dllexport) char* find_by_id(const char* entity, const char* id) {
  FILE* file = NULL;
  file = fopen(generate_json_filename(entity), "r");

  if (file == NULL) {
    printf("Erro: Falha ao abrir arquivo: %s\n", entity);
    return NULL;
  }

  // Obtém JSON da entidade
  cJSON* json_array = get_json(file);

  if (json_array == NULL) {
    printf("Erro: Falha ao obter array JSON do arquivo: %s\n", entity);
    return NULL;
  }

  // Encontra o objeto com o id fornecido
  cJSON* current_object = json_array->child;
  while (current_object != NULL) {
    if (strcmp(cJSON_GetStringValue(cJSON_GetObjectItem(current_object, "id")), id) == 0) {
      fclose(file);

      return cJSON_Print(current_object);
    }
  }

  return NULL;
}

__declspec(dllexport) int delete_by_id(const char* entity, const char* id) {
  FILE* file = NULL;
  file = fopen(generate_json_filename(entity), "r");

  if (file == NULL) {
    printf("Erro: Falha ao abrir arquivo: %s\n", entity);
    return -1;
  }

  // Obtém JSON da entidade
  cJSON* json_array = get_json(file);

  if (json_array == NULL) {
    printf("Erro: Falha ao obter array JSON do arquivo: %s\n", entity);
    return -2;
  }

  // Deleta o objeto com o id fornecido
  cJSON* current_object = json_array->child;
  int index = 0;
  while (current_object != NULL) {
    if (strcmp(cJSON_GetStringValue(cJSON_GetObjectItem(current_object, "id")), id) == 0) {
      cJSON_DeleteItemFromArray(json_array, index);
      break;
    }
    index++;
    current_object = current_object->next;
  }

  // Abre o arquivo em modo de escrita
  file = fopen(generate_json_filename(entity), "w");
  if (file == NULL) {
    printf("Erro: Falha ao abrir arquivo: %s\n", entity);
    return -3;
  }

  // Escreve o array JSON no arquivo
  char* json_string = cJSON_Print(json_array);
  fwrite(json_string, 1, strlen(json_string), file);
  free(json_string);
  cJSON_Delete(json_array);

  fclose(file);
  return 0;
}

__declspec(dllexport) int update_by_id(const char* entity, const char* id, const char* json_object_string) {
  FILE* file = NULL;
  file = fopen(generate_json_filename(entity), "r");

  if (file == NULL) {
    printf("Erro: Falha ao abrir arquivo: %s\n", entity);
    return -1;
  }

  // Obtém JSON da entidade
  cJSON* json_array = get_json(file);

  if (json_array == NULL) {
    printf("Erro: Falha ao obter array JSON do arquivo: %s\n", entity);
    return -2;
  }

  // Atualiza o objeto com o id fornecido
  cJSON* current_object = json_array->child;
  while (current_object != NULL) {

    if (strcmp(cJSON_GetStringValue(cJSON_GetObjectItem(current_object, "id")), id) == 0) {
      // Adiciona id à string do objeto json
      cJSON* new_json_object = cJSON_Parse(json_object_string);

      if (new_json_object == NULL) {
        printf("Erro: Falha ao fazer parse da string do objeto JSON: %s\n", json_object_string);
        return -3;
      }

      // Substitui o objeto atual pelo novo objeto json
      cJSON_ReplaceItemViaPointer(json_array, current_object, new_json_object);
      break;
    }
    current_object = current_object->next;
  }

  // Abre o arquivo em modo de escrita
  file = fopen(generate_json_filename(entity), "w");
  if (file == NULL) {
    printf("Erro: Falha ao abrir arquivo: %s\n", entity);
    return -3;
  }

  // Escreve o array JSON no arquivo
  char* json_string = cJSON_Print(json_array);
  fwrite(json_string, 1, strlen(json_string), file);
  free(json_string);
  cJSON_Delete(json_array);

  fclose(file);
  return 0;
}