def convert_to_hex(txt):
    # a.encode('ascii') -> converts character to byte  e.g.'h' -> b'\x68'
    # .hex() -> converts bytes to hex string  e.g. b'\x68' -> '68'
    # " ".join(...) -> joins all hex values with a space between them
        return " ".join(a.encode('ascii').hex() for a in txt)
# = return " ".join(format(ord(a), 'x') for a int txt)
        
txt = input()
print(convert_to_hex(txt))