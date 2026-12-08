from rp2040hw.util import RP2350

SRAM_BASE = 0x20000000
SRAM_END = 0x20082000 if RP2350 else 0x20042000

# Added to a peripheral register's address, these select its atomic XOR, SET and CLEAR aliases
REG_ALIAS_XOR_BITS = 0x1000
REG_ALIAS_SET_BITS = 0x2000
REG_ALIAS_CLR_BITS = 0x3000
