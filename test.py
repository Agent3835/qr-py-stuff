import qrcode

mitexto = input("INGRESE SU TEXTO: ")
img=qrcode.make(mitexto)
miimage= input("INGRESE EL NOMBRE DE SU IMAGEN (con extension .png): ")
img.save(miimage)