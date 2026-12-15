from conversions import hex_bin, case_switch

def helper(text):
    raw = hex_bin.hex_dec(text.strip())
    raw = hex_bin.bin_dec(raw.strip())
    raw = case_switch.to_upper(raw.strip())
    raw = case_switch.to_lower(raw.strip())
    raw = case_switch.to_title(raw.strip())
    return raw