def binary_to_ascii(binary_string):
    """
    Mengonversi string biner (bisa dengan atau tanpa spasi) ke teks ASCII.
    """
    try:
        processed_string = binary_string.replace(" ", "")
        if len(processed_string) % 8 != 0:
            return "Error: Panjang string biner tidak valid (harus kelipatan 8)."

        if not all(c in '01' for c in processed_string):
             raise ValueError("Input mengandung karakter selain 0 dan 1.")

        text = ""
        for i in range(0, len(processed_string), 8):
            byte = processed_string[i:i+8]
            decimal_value = int(byte, 2)
            text += chr(decimal_value)
        return text
    except ValueError:
        return "Error: Input mengandung karakter selain 0 dan 1."
    except Exception as e:
        return f"Terjadi error: {e}"

def ascii_to_binary(text_string):
    """
    Mengonversi teks ASCII ke string biner.
    """
    try:
        binary_result = " ".join(format(ord(char), '08b') for char in text_string)
        return binary_result
    except Exception as e:
        return f"Terjadi error: {e}"

def binary_shift_and_convert_detailed(binary_string):
    """
    FITUR YANG DISEMPURNAKAN: Memberikan rincian pergeseran untuk setiap karakter.
    """
    try:
        processed_string = binary_string.replace(" ", "")
        if len(processed_string) % 8 != 0:
            # Mengembalikan list yang berisi pesan error
            return ["Error: Panjang string biner tidak valid (harus kelipatan 8)."]

        if not all(c in '01' for c in processed_string):
             raise ValueError

        details = []
        for i in range(0, len(processed_string), 8):
            original_byte = processed_string[i:i+8]
            # 1. Cari tahu karakter aslinya
            original_char = chr(int(original_byte, 2))
            
            # 2. Lakukan pergeseran
            shifted_byte = original_byte[-1] + original_byte[:-1]

            # 3. Cari tahu karakter barunya
            new_char = chr(int(shifted_byte, 2))
            
            # Menangani karakter yang tidak bisa dicetak (seperti tombol enter, backspace, dll)
            printable_original = original_char if original_char.isprintable() else f'Kode({ord(original_char)})'
            printable_new = new_char if new_char.isprintable() else f'Kode({ord(new_char)})'

            # 4. Buat kalimat penjelasannya
            details.append(
                f"- Karakter asli '{printable_original}' ({original_byte}) -> digeser menjadi '{printable_new}' ({shifted_byte})"
            )
        
        return details

    except ValueError:
        return ["Error: Input mengandung karakter selain 0 dan 1."]
    except Exception as e:
        return [f"Terjadi error: {e}"]

def main():
    """
    Fungsi utama untuk menjalankan program konverter.
    """
    while True:
        print("\n--- Program Konverter Biner <-> ASCII ---")
        print("1. Biner ke ASCII")
        print("2. ASCII ke Biner")
        print("3. Geser Biner dan Konversi ke ASCII")
        print("4. Keluar")

        pilihan = input("Masukkan pilihan Anda (1/2/3/4): ")

        if pilihan == '1':
            input_biner = input("Masukkan string biner: ")
            hasil = binary_to_ascii(input_biner)
            print(f"Hasil ASCII: {hasil}")
        
        elif pilihan == '2':
            input_ascii = input("Masukkan teks ASCII: ")
            hasil = ascii_to_binary(input_ascii)
            print(f"Hasil Biner: {hasil}")
        
        elif pilihan == '3':
            input_biner = input("Masukkan string biner untuk digeser: ")
            # Memanggil fungsi baru yang detail
            hasil_detail = binary_shift_and_convert_detailed(input_biner)
            
            print("--- Hasil Pergeseran ---")
            # Cetak setiap baris dari hasil detail
            for baris in hasil_detail:
                print(baris)
            print("---------------------------------")

        elif pilihan == '4':
            print("Terima kasih telah menggunakan program ini. Sampai jumpa!")
            break
        
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")

if __name__ == "__main__":
    main()