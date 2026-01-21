"""
QR CODE – PIPELINE COMPLET D'ENCODAGE ET DE ROBUSTESSE
Auteur : Sophonie (usage pédagogique / scientifique)

Prérequis :
pip install qrcode[pil] reedsolo numpy matplotlib
"""

import qrcode
import numpy as np
from reedsolo import RSCodec
import matplotlib.pyplot as plt


# ======================================================
# 1. DONNÉE D'ENTRÉE
# ======================================================
data = "Bonjour, QR Code scientifique !"
print("1) Donnée originale :")
print(data)


# ======================================================
# 2. ENCODAGE EN BYTES (UTF-8)
# ======================================================
data_bytes = data.encode("utf-8")
print("\n2) Encodage UTF-8 (bytes) :")
print(list(data_bytes))


# ======================================================
# 3. CONVERSION EN BITS
# ======================================================
bitstream = "".join(format(byte, "08b") for byte in data_bytes)
print("\n3) Flux binaire :")
print(bitstream)


# ======================================================
# 4. DÉCOUPAGE EN MOTS DE CODE (8 bits)
# ======================================================
codewords = [int(bitstream[i:i+8], 2) for i in range(0, len(bitstream), 8)]
print("\n4) Mots de code (data) :")
print(codewords)


# ======================================================
# 5. AJOUT DE LA CORRECTION D’ERREURS (REED–SOLOMON)
# ======================================================
ECC_SYMBOLS = 10  # nombre de symboles de correction
rsc = RSCodec(ECC_SYMBOLS)

encoded = rsc.encode(bytes(codewords))
data_part = encoded[:-ECC_SYMBOLS]
ecc_part = encoded[-ECC_SYMBOLS:]

print("\n5) Reed–Solomon :")
print("Data :", list(data_part))
print("ECC  :", list(ecc_part))


# ======================================================
# 6. SIMULATION DE CORRUPTION DES DONNÉES
# ======================================================
corrupted = bytearray(encoded)
corrupted[2] = 0
corrupted[6] = 255
corrupted[9] = 123

print("\n6) Données corrompues :")
print(list(corrupted))


# ======================================================
# 7. RÉCUPÉRATION DES DONNÉES
# ======================================================
decoded, _, _ = rsc.decode(corrupted)
decoded_text = decoded.decode("utf-8")

print("\n7) Décodage après correction :")
print(decoded_text)


# ======================================================
# 8. GÉNÉRATION DU QR CODE FINAL
# ======================================================
qr = qrcode.QRCode(
    version=2,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4
)

qr.add_data(data)
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
img.save("qr_pipeline.png")

print("\n8) QR Code généré : qr_pipeline.png")


# ======================================================
# 9. VISUALISATION DE LA MATRICE BINAIRE DU QR CODE
# ======================================================
matrix = np.array(qr.get_matrix())

plt.figure(figsize=(6, 6))
plt.imshow(matrix, cmap="gray")
plt.title("Matrice binaire du QR Code")
plt.axis("off")
plt.show()


# ======================================================
# FIN
# ======================================================
print("\nPipeline terminé avec succès.")