# --- Compilador ---
CC = x86_64-w64-mingw32-gcc

# --- Flags de Compilação ---
BASE_CFLAGS = -shared -Wall -O2 -I.

# --- Flags específicas por sistema ---
ifeq ($(OS),Windows_NT)
    TARGET = educanet_core.dll
    LDFLAGS = -lRpcrt4
else
    TARGET = educanet_core.so
    BASE_CFLAGS += -fPIC
    LDFLAGS =
endif

CFLAGS = $(BASE_CFLAGS)

# --- Fontes ---
SRCS = educanet_core.c cJSON.c

# --- Regra principal ---
all: $(TARGET)

# --- Regra de build ---
$(TARGET): $(SRCS)
	$(CC) $(CFLAGS) -o $(TARGET) $(SRCS) $(LDFLAGS)

# --- Clean ---
clean:
	rm -f $(TARGET) *.o
