# demo-soc

Customer "demo": open designs for Tapeout's live connector and workspace runs (PRD v0.95 §16).

- `hazard3/hdl/`: Hazard3's RTL (https://github.com/Wren6991/Hazard3, Apache-2.0, `hazard3/LICENSE`) at commit
  8af992930f71a69b0e06c38734c1094f41a05ca0, every file verbatim (each checked against upstream's bytes on 20 Dec 2026).
- `hazard3/design.toml`, `tapeout-coverage.yaml`: how Tapeout reads the design and what a change to it must pass (Tapeout's
  review gate and its pull-request review): `dv/alu.yaml`, a cocotb regression of the ALU against the RV32I semantics
  (`dv/test_alu.py`, `dv/test_alu_quick.py`, written by Tapeout from the RISC-V Unprivileged ISA, not from the RTL), and
  `fv/barrel.sby`, Hazard3's own barrel-shifter assertions (`HAZARD3_ASSERTIONS`) under SymbiYosys at one step.
- Pull requests whose title starts with SYNTHETIC plant a bug on purpose for Tapeout's live tests; main never holds one.

A note for the review test.
