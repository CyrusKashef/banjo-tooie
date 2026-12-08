###############
### IMPORTS ###
###############

from pathlib import Path

#################
### CONSTANTS ###
#################

from dialog_enums import DialogEnums, PortraitEnums, SpecialCharEnums

########################
### GLOBAL VARIABLES ###
########################

file_bytes:bytearray = None

#################
### FUNCTIONS ###
#################

def read_file_bytes_as_int(start_index:int, byte_count:int, signed:bool=False):
    return int.from_bytes(file_bytes[start_index : start_index + byte_count], byteorder="big", signed=signed)

def convert_int_to_hex_str(int_val:int, byte_count:int):
    return f"0x{hex(int_val)[2:].upper().zfill(byte_count * 2)}"

def check_file_header():
    # Check For 01 03 00
    if(read_file_bytes_as_int(0, 3) != 0x010300):
        raise TypeError("File is not a dialog file?")

def parse_section(start_index:int):
    dialog_section:dict = {}
    dialog_count:int = read_file_bytes_as_int(start_index, 1)
    start_index += 1
    current_count:int = 0
    while(current_count < dialog_count):
        special_id = None
        portrait_id:int = read_file_bytes_as_int(start_index, 1)
        if(portrait_id == PortraitEnums.SPECIAL_03_UNK):
            special_id = PortraitEnums(portrait_id).name
            start_index += 1
            portrait_id:int = read_file_bytes_as_int(start_index, 1)
        if(portrait_id in PortraitEnums):
            portrait_id:str = PortraitEnums(portrait_id).name
        else:
            portrait_id:str = convert_int_to_hex_str(portrait_id, 1)
            # raise KeyError(f"Unknown Portrait Id '{portrait_id}'")
        start_index += 1
        character_count:int = read_file_bytes_as_int(start_index, 1)
        start_index += 1
        current_char_count:int = 0
        dialog_line:str = ""
        while(current_char_count < character_count - 1):
            ascii_hex:int = read_file_bytes_as_int(start_index + current_char_count, 1)
            if(portrait_id == "SPECIAL_03_UNK"):
                next_char:str = convert_int_to_hex_str(ascii_hex, 1)
            else:
                next_char:str = chr(ascii_hex)
                if(next_char in SpecialCharEnums):
                    next_char:str = f"<{SpecialCharEnums(next_char).name}>"
            dialog_line += next_char
            current_char_count += 1
        if(read_file_bytes_as_int(start_index + current_char_count, 1) != 0x00):
            raise IndexError("Dialog line does not end in 0x00?")
        dialog_section[current_count] = {
            DialogEnums.SPECIAL_ID: special_id,
            DialogEnums.PORTRAIT_ID: portrait_id,
            DialogEnums.DIALOG_LINE: dialog_line,
        }
        start_index += character_count
        current_count += 1
    return start_index, dialog_section

def is_end_of_file(end_of_file_index):
    return end_of_file_index == len(file_bytes)

############
### MAIN ###
############

def parse_from_bytes(these_bytes:bytearray) -> dict:
    global file_bytes
    file_bytes = these_bytes
    check_file_header()
    dialog:dict = {}
    bottom_dialog_start_index:int = 0x3
    top_dialog_start_index, dialog_bottom_section = parse_section(bottom_dialog_start_index)
    dialog[DialogEnums.BOTTOM_DIALOG] = dialog_bottom_section
    if(is_end_of_file(top_dialog_start_index)):
        return dialog
    end_of_file_index, dialog_top_section = parse_section(top_dialog_start_index)
    dialog[DialogEnums.TOP_DIALOG] = dialog_top_section
    if(is_end_of_file(end_of_file_index)):
        return dialog
    raise IndexError("File did not end where expected?")

def parse_from_file(asset_id:int):
    file_path:str = Path(__file__).resolve().parent.parent.parent / f"assets/ASSET_TYPE_3_DIALOG/{convert_int_to_hex_str(asset_id, 2)[2:]}.bin"
    these_bytes:bytearray = bytearray(file_path.read_bytes())
    dialog:dict = parse_from_bytes(these_bytes)
    print(dialog)

if __name__ == '__main__':
    # parse_from_file(0x0CE2)
    parse_from_file(0x1518)