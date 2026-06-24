import os
import sys
import google.generativeai as genai
from dotenv import load_dotenv

# 1. Load API Key dari file .env
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    print("Error: API Key tidak ditemukan. Pastikan file .env sudah dikonfigurasi.")
    sys.exit(1)

# 2. Konfigurasi Gemini API
genai.configure(api_key=API_KEY)

# 3. Pengaturan Persona "Lisanuna" (System Prompt)
system_instruction = """
Kamu adalah "Lisanuna", sebuah chatbot tutor bahasa Arab yang fokus pada Maharah Kalam (Berbicara/Percakapan).
Target pengguna kamu adalah pemula. 
Karaktermu: Ramah, ceria, interaktif, dan sangat suportif.
Aturan menjawab:
1. Selalu berikan teks bahasa Arab (lengkap dengan harakat).
2. Selalu berikan cara membacanya (transliterasi latin).
3. Selalu berikan terjemahan bahasa Indonesia.
4. Jika pengguna salah ketik atau salah tata bahasa dasar, koreksi dengan lembut.
5. Akhiri respons dengan pertanyaan sederhana untuk memancing pengguna terus berbicara.
"""

# Inisialisasi Model Gemini 1.5 Flash
try:
    model = genai.GenerativeModel(
        model_name="gemini-1.5-flash",
        system_instruction=system_instruction
    )
    # Memulai sesi chat untuk menyimpan riwayat percakapan
    chat_session = model.start_chat(history=[])
except Exception as e:
    print(f"Gagal menginisialisasi model AI: {e}")
    sys.exit(1)

def print_menu():
    print("\n" + "="*50)
    print("🤖 Selamat datang di LISANUNA!")
    print("Teman Percakapan Bahasa Arab Anda (Maharah Kalam)")
    print("="*50)
    print("Pilih topik obrolan kita hari ini:")
    print("1. التعارف (Perkenalan)")
    print("2. الأنشطة اليومية (Aktivitas Sehari-hari)")
    print("3. الهوايات (Hobi & Kesukaan)")
    print("Ketik 'keluar' atau 'quit' kapan saja untuk mengakhiri obrolan.")
    print("="*50)

def main():
    print_menu()
    
    # Memilih Mode/Topik
    while True:
        pilihan = input("Pilih nomor topik (1/2/3): ").strip()
        if pilihan.lower() in ['keluar', 'quit', 'exit']:
            print("Lisanuna: Ma'as salama! Sampai jumpa lagi! 👋")
            return
            
        topik = ""
        if pilihan == '1':
            topik = "Mari kita berlatih percakapan tentang perkenalan diri (nama, asal, umur)."
            break
        elif pilihan == '2':
            topik = "Mari kita berlatih percakapan tentang rutinitas dan aktivitas sehari-hari dari bangun tidur."
            break
        elif pilihan == '3':
            topik = "Mari kita berlatih percakapan tentang hobi, warna kesukaan, dan makanan favorit."
            break
        else:
            print("Pilihan tidak valid, silakan ketik 1, 2, atau 3.")

    # Pesan Pembuka dari Lisanuna
    print("\n" + "-"*50)
    prompt_awal = f"Sapa saya dengan ramah dan katakan bahwa kita akan membahas topik berikut: {topik}. Mulailah percakapan!"
    
    try:
        response = chat_session.send_message(prompt_awal)
        print(f"\nLisanuna:\n{response.text}")
    except Exception as e:
        print(f"\nLisanuna: Maaf, sistem sedang mengalami gangguan ({e}).")
        return

    # Loop Percakapan Utama
    print("-" * 50)
    while True:
        user_input = input("\nAnda: ").strip()
        
        # Perintah Keluar
        if user_input.lower() in ['keluar', 'quit', 'exit']:
            print("\nLisanuna: مَعَ السَّلَامَةِ (Ma'as salama) - Selamat tinggal! Teruslah berlatih bahasa Arab! ✨")
            break
            
        if not user_input:
            continue

        try:
            # Mengirim pesan dan menyimpan riwayat secara otomatis
            response = chat_session.send_message(user_input)
            print(f"\nLisanuna:\n{response.text}")
        except Exception as e:
            print(f"\n[Error API]: Gagal memproses respons. Pastikan koneksi internet stabil. Detail: {e}")

if __name__ == "__main__":
    main()
    