from conversions import hex_bin

def helper(text):
    raw = hex_bin.hex_dec(text.strip())
    raw = hex_bin.bin_dec(raw.strip())
    return raw