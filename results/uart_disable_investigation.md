# UART Disable Investigation

Date: 2026-12-02
Environment: QEMU 10.2.1, lm3s6965evb, ARM Cortex-M3
Compiler: arm-none-eabi-gcc 14.2.1
Optimization: -O0

## Objective

Investigate whether QEMU continues to emit serial output when the
UART control register is disabled.

## Method

Two temporary firmware builds were created outside the repository
in /tmp/qemu-uart-disable.

1. Enabled case: UART_CTL was initialized to 0x301.
2. Disabled case: the final UART_CTL assignment was changed to 0.

Both builds used the same startup code, linker script, firmware tests,
QEMU machine and execution command.

## Observations

Enabled case:
- BOOT received.
- TEST:uart:PASS received.
- The memory, state-machine, SysTick and HardFault tests reported PASS.
- DONE received.

Disabled case:
- BOOT received.
- TEST:uart:FAIL received.
- The memory, state-machine, SysTick and HardFault tests reported PASS.
- DONE received.

Serial output was still visible in QEMU after UART_CTL was set to zero.

## Interpretation

The firmware's register-based UART configuration check detected the
disabled UART configuration. However, QEMU still emitted serial output
through its emulated UART path.

This demonstrates that visible QEMU serial output alone does not prove
that the UART enable configuration is correct.

The experiment does not establish how physical Stellaris hardware
would behave. A physical-hardware comparison remains future work.

## Conclusion

The UART-disable configuration defect was detected by the current
firmware register check. QEMU nevertheless continued to display the
serial transcript with UART_CTL set to zero. These observations must
be distinguished when interpreting UART-based emulation results.
