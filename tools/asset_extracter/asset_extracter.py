'''
ToDo:
* Break down the assets
* Specify the ROM to extract
'''

###############
### IMPORTS ###
###############

import os
import zlib
import json
from enum import IntEnum, auto
from pathlib import Path
from math import floor

import dialog_parsor

#################
### CONSTANTS ###
#################

ASSET_TABLE_START_INDEX:int = 0x5188
EXTERNAL_LEVEL_TEXTURES_START_INDEX:int = 0xCD60
EXTERNAL_LEVEL_TEXTURES_ASSET_ID_START:int = 0x1EF6
ASSET_START_ADDRESS:int = 0x12B24
ASSET_TABLE_ASSET_BYTE_LENGTH:int = 4

BASE_ROM_FILE_PATH:str = Path(__file__).resolve().parent.parent.parent / "baserom.us.z64"
ASSETS_FILE_PATH:str = Path(__file__).resolve().parent.parent.parent / "assets"

class AssetTypes(IntEnum):
    ASSET_TYPE_0_MODEL = 0
    ASSET_TYPE_1_UNUSED = auto()
    ASSET_TYPE_2_UI_HUD_IMAGES = auto()
    ASSET_TYPE_3_DIALOG = auto()
    ASSET_TYPE_4_BLANK = auto()
    ASSET_TYPE_5_UNUSED = auto()
    ASSET_TYPE_6_ANIMATIONS = auto()
    ASSET_TYPE_7_SPRITE = auto()
    ASSET_TYPE_8_UNKNOWN = auto()
    ASSET_TYPE_9_MUSIC = auto()
    ASSET_TYPE_A_MAP_SETUP = auto()
    ASSET_TYPE_B_UNUSED = auto()
    ASSET_TYPE_C_UNUSED = auto()
    ASSET_TYPE_D_UNUSED = auto()
    ASSET_TYPE_E_UNUSED = auto()
    ASSET_TYPE_F_UNUSED = auto()

INPUT_KEY_LENGTH:int = 0x10
CIC_VALUE_LENGTH:int = 0x10
INPUT_KEY_NIBBLE_LENGTH:int = 0x20
CIC_RESPONSE_LENGTH:int = 0x20

########################
### GLOBAL_VARIABLES ###
########################

base_rom:bytearray = bytearray(BASE_ROM_FILE_PATH.read_bytes())

#################
### FUNCTIONS ###
#################

def set_up_folders(remove_old_files:bool=True):
    print("Making Asset Folders...")
    for asset_type in AssetTypes:
        folder_path:str = f"{ASSETS_FILE_PATH}/{asset_type.name}/"
        os.makedirs(folder_path, exist_ok=True)
        if(remove_old_files):
            for file in Path(folder_path).iterdir():
                file.unlink()
    folder_path:str = f"{ASSETS_FILE_PATH}/EXTERNAL_LEVEL_TEXTURES/"
    os.makedirs(folder_path, exist_ok=True)
    if(remove_old_files):
        for file in Path(folder_path).iterdir():
            file.unlink()

def read_file_bytearray(start_index:int, byte_count:int):
    return base_rom[start_index : start_index + byte_count]

def read_file_bytes_as_int(start_index:int, byte_count:int, signed:bool=False):
    return int.from_bytes(base_rom[start_index : start_index + byte_count], byteorder="big", signed=signed)

def convert_int_to_hex_str(int_val:int, byte_count:int):
    return f"0x{hex(int_val)[2:].upper().zfill(byte_count * 2)}"

def get_asset_header_info(unpacking_address:int):
    asset_offset:int = read_file_bytes_as_int(unpacking_address, 3) << 2
    next_asset_offset:int = read_file_bytes_as_int(unpacking_address + 4, 3) << 2
    asset_length:int = next_asset_offset - asset_offset
    asset_flags:int = read_file_bytes_as_int(unpacking_address + 3, 1)
    compression_flag:int = asset_flags & 0b111111110000
    asset_type:AssetTypes = AssetTypes(asset_flags & 0b1111)
    asset_rom_address:int = asset_offset + ASSET_START_ADDRESS
    return asset_rom_address, asset_length, compression_flag, asset_type

def n64_cic_nus_6105(input_key_nibbles:list, length:int):
    lut0 = [0x4, 0x7, 0xA, 0x7, 0xE, 0x5, 0xE, 0x1,
            0xC, 0xF, 0x8, 0xF, 0x6, 0x3, 0x6, 0x9]
    lut1 = [0x4, 0x1, 0xA, 0x7, 0xE, 0x5, 0xE, 0x1,
            0xC, 0x9, 0x8, 0x5, 0x6, 0x3, 0xC, 0x9]
    response = [0] * CIC_RESPONSE_LENGTH
    key = 0xB
    lut = lut0
    for i in range(length):
        response[i] = (key + 5 * input_key_nibbles[i]) & 0xF
        key = lut[response[i]]
        if(response[i] in (0x0, 0x2, 0x3, 0x5, 0x6, 0x8)
          or (response[i] in (0xB, 0xE) and lut == lut0)
          or (response[i] in (0x1, 0x9) and lut == lut1)):
            lut = lut1
        else:
            lut = lut0
    return response

def decrypt_map_setup(file_bytes:bytearray, asset_id:int, asset_length:int):
    decrypted_bytes:list = []
    input_key:list = [0] * INPUT_KEY_LENGTH
    cic_value:list = [0] * CIC_VALUE_LENGTH
    input_key_nibbles:list = [0] * INPUT_KEY_NIBBLE_LENGTH
    key:int = asset_id - 0x955

    for i in range(0, INPUT_KEY_LENGTH, 2):
        key_entry = (key >> i) | (key << (0x10 - i))
        input_key[i] = key_entry & 0xFF
        input_key[i+1] = (key_entry & 0xFF00) & 0xFF

    input_key[0xE] = 0x0
    input_key[0xF] = 0x2
    for x in range(INPUT_KEY_NIBBLE_LENGTH):
        if(x % 2):
            input_key_nibbles[x] = input_key[floor(x/2)] & 0xF
        else:
            input_key_nibbles[x] = (input_key[floor(x/2)] >> 4) & 0xF

    rsp = n64_cic_nus_6105(input_key_nibbles, 0x1E)
    rsp[0x1E] = rsp[0x1F] = 0
    for x in range(0, 0x20, 2):
        cic_value[floor(x/2)] = (rsp[(x)] << 4) | rsp[(x+1)]

    for index in range(asset_length):
        decrypted_bytes.append(file_bytes[index] ^ cic_value[index % 0xE])

    return bytes(decrypted_bytes)

def extract_asset(asset_id:int, unpacking_address:int):
    asset_rom_address, asset_length, compression_flag, asset_type = get_asset_header_info(unpacking_address)
    if(asset_length == 0):
        return
    file_bytes:bytearray = read_file_bytearray(asset_rom_address, asset_length)
    try:
        if(compression_flag != 0):
            if(asset_type == AssetTypes.ASSET_TYPE_A_MAP_SETUP):
                file_bytes:bytearray = decrypt_map_setup(file_bytes, asset_id, asset_length)
            file_bytes:bytearray = zlib.decompress(file_bytes[2:], -15, 100)
    except zlib.error as err:
        print(f"Asset ROM Address: {convert_int_to_hex_str(asset_rom_address, 3)}")
        print(f"Asset Length: {asset_length}")
        print(f"Compression Flag: {compression_flag}")
        print(f"Asset Type: {asset_type.name}")
        raise err
    if(len(file_bytes) == 0):
        return
    file_path:str = \
        f"{ASSETS_FILE_PATH}/{asset_type.name}/" + \
        f"{convert_int_to_hex_str(asset_id, 2)[2:]}.bin"
    if(asset_id >= EXTERNAL_LEVEL_TEXTURES_ASSET_ID_START):
        file_path:str = \
            f"{ASSETS_FILE_PATH}/EXTERNAL_LEVEL_TEXTURES/" + \
            f"{convert_int_to_hex_str(asset_id, 2)[2:]}.bin"
    print(f"Writing file to '{file_path}'")
    with open(file_path, "wb+") as asset_file:
        asset_file.write(file_bytes)
    if(asset_id >= EXTERNAL_LEVEL_TEXTURES_ASSET_ID_START):
        return
    if(asset_type == AssetTypes.ASSET_TYPE_3_DIALOG):
        parse_dialog_file(file_bytes, asset_id)

def parse_dialog_file(file_bytes:bytearray, asset_id:int):
    print("\tParsing Dialog File")
    try:
        # if(0x1C30 <= asset_id and asset_id <= 0x1C6B):
        #     # Tower Of Tragedy
        #     pass
        # elif(0x1C30 <= asset_id and asset_id <= 0x1C6B):
        #     # Tower Of Tragedy
        #     pass
        # else:
        dialog:dict = dialog_parsor.parse_from_bytes(file_bytes)
        file_path:str = \
            f"{ASSETS_FILE_PATH}/ASSET_TYPE_3_DIALOG/" + \
            f"{convert_int_to_hex_str(asset_id, 2)[2:]}.json"
        with open(file_path, "w+") as asset_file:
            json.dump(dialog, asset_file, indent=4)
    except TypeError as err:
        pass
    except IndexError as err:
        pass
    except KeyError as err:
        with open("unknown_portrait_ids.txt", "a+") as my_file:
            my_file.write(f"{convert_int_to_hex_str(asset_id, 2)[2:]},{err}\n")
    except Exception as err:
        pass

############
### MAIN ###
############

def main():
    set_up_folders()
    total_files:int = (ASSET_START_ADDRESS - ASSET_TABLE_START_INDEX) // 4
    for asset_id, unpacking_address in enumerate(range(ASSET_TABLE_START_INDEX, ASSET_START_ADDRESS, ASSET_TABLE_ASSET_BYTE_LENGTH)):
        if(asset_id % 100 == 0):
            print(f"File {asset_id} / {total_files}")
        extract_asset(asset_id, unpacking_address)

if __name__ == '__main__':
    main()