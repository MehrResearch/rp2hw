import os
from uctypes import BF_POS, BF_LEN

RP2350 = 'RP2350' in os.uname().machine


def offset(d):
    """Byte offset of a register descriptor in its layout, e.g. offset(DMA_CHANNEL_FIELDS['CTRL_TRIG'])."""
    return (d[0] if isinstance(d, tuple) else d) & ((1 << BF_POS) - 1)


def mask(d):
    """Bit mask of a field descriptor, e.g. mask(DMA_CTRL_FIELDS['BUSY']); 0xFFFFFFFF for a whole register."""
    n = d >> BF_LEN & 31
    return ((1 << n) - 1) << (d >> BF_POS & 31) if n else 0xFFFFFFFF


def pack(fields, **values):
    """A register word with the named fields set, e.g. pack(PIO_CTRL_FIELDS, SM_ENABLE=1, CLKDIV_RESTART=1)."""
    word = 0
    for name, value in values.items():
        d = fields[name]
        m = mask(d)
        v = value << (d >> BF_POS & 31) if m != 0xFFFFFFFF else value
        if v & ~m:
            raise ValueError('%s does not fit %s' % (value, name))
        word |= v
    return word
