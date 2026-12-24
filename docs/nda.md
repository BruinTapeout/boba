# NDA Boundary

boba is fabricated on TSMC's 180nm process through Muse Semiconductor. Everyone who works with TSMC's process design kit (PDK) signs a non-disclosure agreement, and this repository is public. So the line is simple:

!!! danger "The Rule"
    Anything that came from the TSMC PDK, or from running boba through the TSMC flow, stays on the UCLA server. It never goes in this repository, in Discord, or in an AI assistant.

## What Stays on the Server

| Kind | Examples |
|---|---|
| PDK files | Standard-cell, I/O and SRAM libraries (`.lib`, `.db`, `.lef`, `.gds`, `.cdl`), technology files, rule decks |
| Names from the PDK | Cell, macro and library names |
| Results of the TSMC flow | Gate-level netlists, `.def`, `.sdf`, `.spef`, and timing, power, DRC or LVS reports |
| Documents | Anything from TSMC or Muse: datasheets, design manuals, rule documentation |

## What Belongs Here

- RTL, testbenches and test programs
- Behavioral models we write ourselves, including stand-ins for SRAM macros
- Scripts for open-source tools that never touch the PDK
- Summary numbers, such as total area, once the PD lead confirms they can be shared

## How It's Checked

Two checks catch mistakes before they spread:

- **On the UCLA server:** a pre-commit check, which the server admin turns on for every account, refuses any commit containing PDK file types or known PDK markers. That's where the PDK lives, so that's where it matters most: anything pushed to a public repository is public at once, even on a branch.
- **On GitHub:** every pull request runs the same NDA guard. Neither check catches every mistake, so The Rule above is what counts.

## If Something Slips Through

1. Tell the PD lead and the chip lead right away.
2. Don't just delete it in a new commit: it would still be in the history. The PD lead removes it from the history and asks GitHub to clear any cached copies.
