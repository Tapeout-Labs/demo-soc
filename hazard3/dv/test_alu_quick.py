"""hazard3_alu against RV32I (test_alu.py's reference) on every pair of its edge operands and 40 random pairs: the short
regression the review-gate tests rerun on every change. The edge set alone separates SRA from SRL (0x80000000 >> 1)."""

import random

import cocotb
from cocotb.triggers import Timer

from test_alu import ALUOP, EDGE, ref


@cocotb.test()
async def alu_matches_rv32i_quick(dut):
    rng = random.Random(20261220)
    pairs = [(a, b) for a in EDGE for b in EDGE] + [(rng.getrandbits(32), rng.getrandbits(32)) for _ in range(40)]
    dut.funct7_32b.value = 0
    dut.funct3_32b.value = 0
    for op, code in ALUOP.items():
        for a, b in pairs:
            dut.aluop.value = code
            dut.op_a.value = a
            dut.op_b.value = b
            await Timer(1, unit="step")
            got = int(dut.result.value)
            assert got == ref(op, a, b), f"{op} a={a:#010x} b={b:#010x}: result {got:#010x}, RV32I says {ref(op, a, b):#010x}"
