import matplotlib.pyplot as plt
import numpy as np
import ShapeArabic as SA

def UTF8_HeadTailEncod(message):
    '''
    Encode UTF-8 message into binary stream.
    Each byte is converted to 8-bit binary.
    '''
    byte_stream = message.encode('utf-8')
    binary = ''.join(format(b, '08b') for b in byte_stream)
    return binary

def Encodemessage(binary):
    '''
    Encode binary stream using symbolic Heads and Tails blocks.
    '''
    Heads = ''.join(bin(ord(i)).replace('0b', '') for i in "Heads")
    Tails = ''.join(bin(ord(i)).replace('0b', '') for i in "Tails")
    encoded = ''.join(Heads if bit == '1' else Tails for bit in binary)
    return encoded

def Decodemessage(encoded):
    '''
    Decode symbolic Heads/Tails blocks back into binary stream,
    then decode binary stream into original UTF-8 message.
    '''
    Heads = ''.join(bin(ord(i)).replace('0b', '') for i in "Heads")
    block_size = len(Heads)

    # Step 1: Decode symbolic blocks
    binary = ""
    for i in range(0, len(encoded), block_size):
        block = encoded[i:i+block_size]
        binary += "1" if block == Heads else "0"

    # Step 2: Convert binary to byte array
    byte_array = bytearray()
    for i in range(0, len(binary), 8):
        byte = binary[i:i+8]
        if len(byte) < 8:
            continue
        byte_array.append(int(byte, 2))

    # Step 3: Decode UTF-8
    try:
        message = byte_array.decode('utf-8')
    except UnicodeDecodeError as e:
        print(f"⚠️ UTF-8 decoding error: {e}")
        message = byte_array.decode('utf-8', errors='replace')
    
    #print("✅ Decoded Message:", shape_arabic(message))
    return message

def drawmessage(binary):
    '''
    Visualize binary stream as RGB image.
    '''
    RGB = []
    Img = []
    for j in range(0, len(binary), 8):
        byte = binary[j:j+8]
        if len(byte) < 8:
            break
        RGB.append(int(byte, 2))
        if len(RGB) == 3:
            Img.append(RGB)
            RGB = []

    if RGB:
        while len(RGB) < 3:
            RGB.append(0)
        Img.append(RGB)

    total_pixels = len(Img)
    side = int(np.ceil(np.sqrt(total_pixels)))
    while len(Img) < side * side:
        Img.append([0, 0, 0])

    Img_Nump = np.array(Img, dtype=np.uint8).reshape((side, side, 3))
    plt.imshow(Img_Nump)
    plt.axis('off')
    plt.title("UTF-8 Encoded Message Visualization")
    plt.show()
    save_image(Img_Nump, "hidden_message_visual.png")
    return Img_Nump

def save_image(img_nump, filename="decoded_image.png"):
    from PIL import Image
    img = Image.fromarray(img_nump)
    img.save(filename)
    print(f"✅ Image saved as {filename}")



def image_to_binary_stream(image_path):
    from PIL import Image
    img = Image.open(image_path).convert('RGB')
    
    img_nump = np.array(img)
    flat_pixels = img_nump.reshape(-1, 3).tolist()

    # Remove trailing [0, 0, 0] padding
    while flat_pixels and flat_pixels[-1] == [0, 0, 0]:
        flat_pixels.pop()

    binary_stream = ""
    for rgb in flat_pixels:
        for channel in rgb:
            binary_stream += f"{channel:08b}"  # 8-bit binary per channel

    print("✅ Reconstructed Binary Stream Length:", len(binary_stream))
    #print(binary_stream)
    return binary_stream

# Example usage
if __name__ == "__main__":
    
    testmessage = '\n' + "هذا البرنامج هو تطبيق ويب مجاني وحديث مرادف لبرنامج الرسام القديم يحول الحروف العربية إلى حروف ممكن إستخدامها في البرامج الغير"
    testmessage = testmessage + '\n'+ " داعمة للعربية. يمكنكم كتابة النص العربي في هذا البرنامج وسيتم تحويله إلى حروف لاتينية تشبه الحروف العربية من حيث الشكل."
    testmessage = testmessage + '\n'+ " يمكنكم نسخ النص الناتج ولصقه في أي برنامج لا يدعم العربية مثل برامج التصميم أو الألعاب أو غيرها."
    testmessage = testmessage + '\n'+ " ملاحظة: النص الناتج هو نص لاتيني وليس نص عربي حقيقي، لذا لا يمكن البحث فيه أو تصحيحه إملائياً."
    testmessage = testmessage + '\n'+ " هذا البرنامج لا يحول الحروف إلى رموز أو صور، بل إلى حروف لاتينية تشبه الحروف العربية من حيث الشكل."
    testmessage = testmessage + '\n'+ " يمكنكم استخدام هذا البرنامج لكتابة النصوص العربية في أي مكان لا يدعم العربية."
    testmessage = testmessage + '\n'+ " مثال: كتابة تعليق على صورة في موقع لا يدعم العربية، أو كتابة اسم مستخدم عربي في لعبة لا تدعم العربية."
    testmessage = testmessage + '\n'+ " أتمنى أن يكون هذا البرنامج مفيداً لكم ، وأرحب    بأي اقتراحات أو ملاحظات لتحسينه."
    testmessage = testmessage + '\n'+ " شكراً لاستخدامكم هذا البرنامج!" 
    #testmessage = "salam سلام"
    print(testmessage)
    binary = UTF8_HeadTailEncod(testmessage)
    encoded = Encodemessage(binary)
    decoded = Decodemessage(encoded)
    img_nump = drawmessage(encoded)

    # Reconstruct from image
    encoded = (image_to_binary_stream("hidden_message_visual.png"))
    decoded = Decodemessage(encoded)
    shaped = SA.shape_arabic(decoded)
    # rtl_output = '\u200F' + shaped
    print("✅ RTL Arabic:")
    print(shaped)