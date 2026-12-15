from conversions import hex_bin, case_switch

def helper(text):
    raw = hex_bin.hex_dec(text)
    raw = hex_bin.bin_dec(raw)
    raw = case_switch.to_upper(raw)
    raw = case_switch.to_lower(raw)
    raw = case_switch.to_title(raw)
    raw = case_switch.to_upper_nth_time(raw)
    return raw.strip()