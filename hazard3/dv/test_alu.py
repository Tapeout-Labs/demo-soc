"""hazard3_alu against the RV32I base ALU semantics (RISC-V Unprivileged ISA 20240411, ch. 2.4.1-2.4.2): random and edge operands."""

import random

import cocotb
from cocotb.triggers import Timer

M = 0xFFFF_FFFF
EDGE = [0, 1, 2, 0x7FFF_FFFF, 0x8000_0000, 0x8000_0001, M, M - 1, 0x0000_FFFF, 0xFFFF_0000, 31, 32]


def s32(x):
    return x - (1 << 32) if x & 0x8000_0000 else x


def ref(op, a, b):
    sh = b & 31
    return {
        "ADD": (a + b) & M,
        "SUB": (a - b) & M,
        "AND": a & b,
        "OR": a | b,
        "XOR": a ^ b,
        "SLL": (a << sh) & M,
        "SRL": a >> sh,
        "SRA": (s32(a) >> sh) & M,
        "LT": int(s32(a) < s32(b)),
        "LTU": int(a < b),
    }[op]


# hazard3_ops.vh
ALUOP = {"ADD": 0x00, "SUB": 0x01, "LT": 0x02, "LTU": 0x04, "AND": 0x06, "OR": 0x07, "XOR": 0x08, "SRL": 0x09, "SRA": 0x0A, "SLL": 0x0B}


@cocotb.test()
async def alu_matches_rv32i(dut):
    rng = random.Random(20261219)
    pairs = [(a, b) for a in EDGE for b in EDGE] + [(rng.getrandbits(32), rng.getrandbits(32)) for _ in range(1500)]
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
