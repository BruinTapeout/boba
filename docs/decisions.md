# Decisions

Architecture decisions for boba. Each one is also an issue labelled `decision`. The chip lead answers them in the weekly decision hour; when one is decided, set its status to **Decided**, write the answer in the last column, and link the issue.

| ID | Decision | Needed by | Blocks | Status | Answer |
|---|---|---|---|---|---|
| D1 | ISA subset for Stage 1: which multiply/divide and CSR instructions | Dec 27 | FE-3, EX-2, EX-3, dv-core | Open | |
| D2 | Widths: fetch, dispatch, issue and retire | Dec 27 | core-be, core-ex, MEM-1, MEM-2 | Open | |
| D6 | Which interrupt sources Stage 1 supports, and their priorities | Dec 27 | EX-3, PER-1, PER-2 | Open | |
| D7 | JTAG Stage 1 scope: bus master only, or the full debug module | Dec 27 | PLAT-3, BE-4 | Open | |
| D8 | Boot source: memory loaded over JTAG, or a boot ROM loader | Dec 27 | PLAT-2 | Open | |
| D3 | BTB and BHT sizes and indexing, within the area budget | Jan 11 | FE-2 | Open | |
| D4 | Cache geometry, within the area budget | Jan 11 | FE-1, MEM-4 | Open | |
| D12 | Which performance events to count | Jan 11 | EX-4, every core and memory bundle | Open | |
| D13 | Which chicken bits and which observation registers Stage 1 has | Jan 11 | MEM-3, every unit with a switch | Open | |
| D14 | Target clock: the synthesis target and the slowest-corner frequency the chip must still meet | Jan 11 | every bundle, PD | Open | |
| D15 | Area budget per group, structure sizes (ROB, issue queue, register file, load and store queues), and whether to buy area beyond 5 mm² | Jan 11 | core-be, core-ex, MEM-1, MEM-2, PD | Open | |
| D5 | SRAM size and macro, and how JTAG reaches main memory; needs Muse's answer | Jan 15 | MEM-5, PLAT-3, PD | Open | |
| D9 | Clock source: external clock pad or PLL IP from Muse | Jan 15 | PLAT-2, PD | Open | |
| D11 | FPGA board, and what stands in for the SRAM macro on it | Jan 15 | CHIP-1 | Open | |
| D16 | D$ write policy, and how JTAG and DMA see data the D$ holds | Feb 1 | MEM-4, PLAT-3, OPT-9 | Open | |
| D10 | Research hook: on boba or a separate shuttle, and how it couples | Feb 12 | OPT-1, OPT-5, OPT-8, I12 | Open | |
| D17 | Scan chains, or no scan with a JTAG path to the trace buffer and observation registers that works when the bus is hung | Feb 26 | PLAT-3, EX-4, PD | Open | |

## How to raise a new decision

Open an issue with the **Decision** template: the question, the options, a recommendation and a needed-by date. Add it to this table with the next free ID.
