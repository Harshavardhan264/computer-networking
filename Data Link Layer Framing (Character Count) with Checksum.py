def ones_complement_addition(a, b, block_size):
    total = a + b
    carry = total >> block_size
    total = (total & ((1 << block_size) - 1)) + carry
    return total

def calculate_checksum(data, block_size):
    
    blocks = []
    # Padding last block with zeros if needed
    for i in range(0, len(data), block_size):
        block = data[i:i+block_size]
        if len(block) < block_size:
            block = block.ljust(block_size, '0')
        blocks.append(block)

    total = 0
    for block in blocks:
        total = ones_complement_addition(total, int(block, 2), block_size)

    # One's complement of the total sum
    checksum = (~total) & ((1 << block_size) - 1)
    return format(checksum, f'0{block_size}b')

def verify_checksum(received_data, block_size):
   
    blocks = []
    for i in range(0, len(received_data), block_size):
        block = received_data[i:i+block_size]
        if len(block) < block_size:
            block = block.ljust(block_size, '0')
        blocks.append(block)

    total = 0
    for block in blocks:
        total = ones_complement_addition(total, int(block, 2), block_size)
    return total == (1 << block_size) - 1


data = input("Enter binary data: ")
block_size = int(input("Enter block size (8 or 16): "))

# Sender side
checksum = calculate_checksum(data, block_size)
print("\n--- Sender Side ---")
print("Original Data:", data)
print("Checksum:", checksum)
transmitted_data = data + checksum

# Receiver side
print("\n--- Receiver Side ---")
print("Received Data (data + checksum):", transmitted_data)

if verify_checksum(transmitted_data, block_size):
    print("Checksum valid. Data received correctly!")
else:
    print("Checksum invalid. Data corrupted!")
