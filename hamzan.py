
def main():
  angka = 0
  totalGenap = 0
  totalGanjil = 0
  totalInput = 0

  ulang = "y"
  while ulang == "y":
    angka = int(input("Masukkan angka: "))
    if angka < 0:
      print("Angka yang kamu masukkan adalah NEGATIF.")
    else:
       print("Angka yang kamu masukkan adalah POSITIF")
    
    if angka % 2 == 0:
      print("Angka yang Anda masukkan adalah angka GENAP")
      totalGenap += 1
    else:    
      print("Angka yang Anda masukkan adalah angka GANJIL")
      totalGanjil += 1
    
    totalInput += 1
      
    ulang = input("\nApakah Anda ingin memasukkan angka lagi? (y/n): ")
    if ulang.lower() != "y":
      print("\n=== Terima kasih telah menggunakan program ini. Sampai jumpa! ===")

  print(f"Total angka genap \t: {totalGenap}")
  print(f"Total angka ganjil \t: {totalGanjil}")
  print(f"Total input \t\t: {totalInput}")


if __name__ == "__main__":
    main()
