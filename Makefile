CC = arm-none-eabi-gcc
BUG ?= 0
OPT ?= -O0

CFLAGS = -mcpu=cortex-m3 -mthumb $(OPT) -g \
         -ffreestanding -fno-builtin \
         -Wall -Wextra -DBUG=$(BUG)

all: fw.elf

fw.elf: startup.c main.c link.ld
	$(CC) $(CFLAGS) -nostdlib \
		-Wl,-T,link.ld -Wl,-Map=fw.map \
		startup.c main.c -o fw.elf

clean:
	rm -f fw.elf fw.map
