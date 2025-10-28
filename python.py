#Danica Lacuesta and Samara Vassell
#"I pledge my honor that I have abided by the stevens honor system"
import os
# Set working directory to .py file location
os.chdir(os.path.abspath(os.path.join(os.path.dirname(__file__), '')))
#open assembly file
with open('assembly_file.txt', 'r', encoding='utf-8') as file:
    assembly_lines = file.readlines()
#initialize output
output = ["v3.0 hex words addressed\n"]
address_count = 0
line_output = ""
#converts decimal to binary
def dec_to_bin(value, bits):
    binary_digits = []
    value = int(value)
    if value == 0:
        return '0' * bits
    # Convert to binary
    while value > 0:
        binary_digits.append(str(value % 2))
        value //= 2
    # Reverse to get correct binary representation
    binary_string = ''.join(reversed(binary_digits))
    # Pad with leading zeros to match the bit length
    if len(binary_string) < bits:
        binary_string = '0' * (bits - len(binary_string)) + binary_string
    return binary_string  
# convert binary to hex
def bin_to_hex(binary_str):
    decimal_value = int(binary_str, 2)
    # Convert integer to hexadecimal and return as a zero padded string
    hex_value = hex(decimal_value)[2:]  #Remove "0x"
    # Ensure it is 4 characters long by padding with zeros
    while len(hex_value) < 4:
        hex_value = "0" + hex_value
    return hex_value
#process assembly instructions
for line in assembly_lines:
    line = line.split("//")[0].strip() #splits string, resulting into list, where first element is part of string, and select first element 
    if not line:
        continue
    parts= line.split() #split instruction string into elements in array
    instruction = parts[0] #instruction type
     
    if instruction == "ADD":
        rd= int(parts[1][1:].strip(","))
        rn= int(parts[2][1:].strip(","))
        rm= int(parts[3][1:].strip(","))
        binary_instruction = (
            "000" + dec_to_bin(rn, 2) + dec_to_bin(rm, 2) + dec_to_bin(rd, 2) + "0" + "1" + "00100"
        )
    elif instruction == "SUB":
        rd= int(parts[1][1:].strip(","))
        rn= int(parts[2][1:].strip(","))
        rm= int(parts[3][1:].strip(","))
        binary_instruction = (
            "100" + dec_to_bin(rn, 2) + dec_to_bin(rm, 2) + dec_to_bin(rd, 2) + "0" + "1" + "00100"
        )
    elif instruction == "LDR":
        rt = int(parts[1].lstrip("X").rstrip(",")) #remove leading 'X' and trailing ','
        rn = int(parts[2].lstrip("[X").rstrip(",")) #remove leading '[X' and trailing ','
        imm= int(parts[3].strip('[]').strip(",")) #remove brackets and trailing ,
        binary_instruction = (
            "010" + dec_to_bin(rn, 2) + "01" + dec_to_bin(rt, 2) + "1" + "0" + dec_to_bin(imm, 5)
        )
    elif instruction == "STR":
        rt = int(parts[1].lstrip("X").rstrip(","))  
        rn = int(parts[2].lstrip("[X").rstrip(","))  
        imm = int(parts[3].strip("[]").rstrip(","))  
        binary_instruction = (
            "001" + dec_to_bin(rn, 2) + "01" + dec_to_bin(rt, 2) + "1" + "0" + dec_to_bin(imm, 5)
        )
    else:
        continue

    #convert binary instruction to hex
    hex_instruction= bin_to_hex(binary_instruction)
    if address_count % 16 == 0:
        if line_output:
            output.append(line_output.strip() + "\n")
        address_hex = hex(address_count)[2:]  #convert to hex and remove '0x'
        if len(address_hex) < 2:
            address_hex = "0" + address_hex  # add leading zeroes if necessary
        line_output = address_hex + ": "
    line_output += hex_instruction + " "
    if address_count % 16 == 15:
        output.append(line_output.strip() + "\n")
        line_output = ""
    address_count += 1
#if not complete, handle last line of output
if line_output:
    output.append(line_output.strip() + "\n")
#pad remaining addresses up to 256
for padding_count in range (address_count, 256):
    if address_count % 16 == 0:
        if line_output:
            output.append(line_output.strip() + "\n")
        address_hex = hex(address_count)[2:]
        if len(address_hex) < 2:
            address_hex = "0" + address_hex
        line_output = address_hex + ": "
    line_output += "00 "
    if address_count % 16 == 15:
        output.append(line_output.strip() + "\n")
        line_output = ""
# write to output file
with open("image", "w") as output_file:
    output_file.writelines(output)





