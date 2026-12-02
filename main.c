#include <stdint.h>
#ifndef BUG
#define BUG 0
#endif

#define REG32(addr) (*(volatile uint32_t *)(addr))

#define UART_DR       REG32(0x4000C000)
#define UART_FR       REG32(0x4000C018)
#define UART_IBRD     REG32(0x4000C024)
#define UART_FBRD     REG32(0x4000C028)
#define UART_LCRH     REG32(0x4000C02C)
#define UART_CTL      REG32(0x4000C030)

#define SYSCTL_RCGC1  REG32(0x400FE104)
#define SYSCTL_RCGC2  REG32(0x400FE108)

#define GPIO_AFSEL    REG32(0x40004420)
#define GPIO_DEN      REG32(0x4000451C)
#define GPIO_PCTL     REG32(0x4000452C)

#define STK_CTRL      REG32(0xE000E010)
#define STK_LOAD      REG32(0xE000E014)
#define STK_VAL       REG32(0xE000E018)

#define SCB_CFSR      REG32(0xE000ED28)
#define SCB_HFSR      REG32(0xE000ED2C)


volatile uint32_t ticks = 0;
static void print(const char *s);

static void print_hex(const char *label, uint32_t value)
{
    static const char digits[] = "0123456789ABCDEF";
    print(label);

    for (int shift = 28; shift >= 0; shift -= 4) {
        char out[2] = { digits[(value >> shift) & 0xFU], '\0' };
        print(out);
    }

    print("\n");
}



void SysTick_Handler(void)
{
    ticks++;
}
void HardFault_Handler(void)
{
    uint32_t cfsr = SCB_CFSR;
    uint32_t hfsr = SCB_HFSR;

    print_hex("CFSR=0x", cfsr);
    print_hex("HFSR=0x", hfsr);

    int fault_ok =
        ((cfsr & (1U << 16)) != 0U) &&
        ((hfsr & (1U << 30)) != 0U);

    if (fault_ok) {
        print("TEST:hardfault:PASS\n");
    } else {
        print("TEST:hardfault:FAIL\n");
    }

    print("DONE\n");

    while (1) {}
}


static void uart_init(void)
{
    SYSCTL_RCGC1 |= 1U;
    SYSCTL_RCGC2 |= 1U;

    volatile uint32_t delay = SYSCTL_RCGC2;
    (void)delay;

    GPIO_AFSEL |= 0x03U;
    GPIO_DEN |= 0x03U;
    GPIO_PCTL = (GPIO_PCTL & ~0xFFU) | 0x11U;

    UART_CTL = 0;
    UART_IBRD = 6;
    UART_FBRD = 33;
    UART_LCRH = 0x60;
    UART_CTL = 0x301;
}

static void uart_putc(char c)
{
    while (UART_FR & (1U << 5)) {}
    UART_DR = (uint32_t)c;
}

static void print(const char *s)
{
    while (*s) {
        if (*s == '\n')
            uart_putc('\r');
        uart_putc(*s++);
    }
}

static void report(const char *name, int pass)
{
    print("TEST:");
    print(name);
    print(pass ? ":PASS\n" : ":FAIL\n");
}

int main(void)
{
    uart_init();
    print("BOOT\n");

    int uart_ok =
        ((SYSCTL_RCGC1 & 0x01U) == 0x01U) &&
        ((SYSCTL_RCGC2 & 0x01U) == 0x01U) &&
        ((GPIO_AFSEL & 0x03U) == 0x03U) &&
        ((GPIO_DEN & 0x03U) == 0x03U) &&
        ((UART_CTL & 0x301U) == 0x301U) &&
        (UART_IBRD == 6U) &&
        (UART_FBRD == 33U) &&
        (UART_LCRH == 0x60U);
    report("uart", uart_ok);

volatile uint32_t memory[4];
int memory_ok = 1;

/* Initialize all memory locations with a marker */
for (int i = 0; i < 4; i++) {
    memory[i] = 0xFFFFFFFFU;
}

/* BUG 1: Skip writing the last memory location */
for (int i = 0; i < (BUG == 1 ? 3 : 4); i++) {
    memory[i] = (uint32_t)(i + 1);
}

/* Verify all memory locations */
for (int i = 0; i < 4; i++) {
    if (memory[i] != (uint32_t)(i + 1)) {
        memory_ok = 0;
    }
}

report("memory", memory_ok);

int state = 0;
int state_ok = 1;

/* Transition 1: IDLE (0) -> STARTED (1) */
if (state == 0) {
    state = 1;
} else {
    state_ok = 0;
}

/* Transition 2: STARTED (1) -> PROCESSING (2) */
/* BUG 2: Introduce an incorrect state transition */
if (state == 1) {
    state = (BUG == 2) ? 0 : 2;
} else {
    state_ok = 0;
}

/* Transition 3: PROCESSING (2) -> COMPLETE (3) */
if (state == 2) {
    state = 3;
} else {
    state_ok = 0;
}

report("statemachine", state_ok && state == 3);



    ticks = 0;

/* BUG 4: Set an excessively long SysTick reload period */
STK_LOAD = (BUG == 4) ? 0xFFFFFF : 12000 - 1;

    STK_VAL = 0;


/* BUG 3: Disable SysTick interrupt */
STK_CTRL = (BUG == 3) ? 5 : 7;

    for (volatile uint32_t i = 0; i < 1000000 && ticks < 2; i++) {}

    STK_CTRL = 0;
    report("systick", ticks >= 2);

/* Trigger an undefined instruction */
/* BUG 5: Skip the undefined instruction that triggers HardFault */
#if BUG != 5
__asm volatile ("udf #0");
#endif
report("hardfault", 0);
print("DONE\n");
while(1){}
}
