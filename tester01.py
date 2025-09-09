import subprocess
import sys
import os
import importlib

print("Test Ex00")
print("")
print("Découvrir le calcul de l’IMC et appliquer une limite")
print("")
sys.path.append(os.path.join(os.path.dirname(__file__), "day01", "ex00"))
from give_bmi import give_bmi, apply_limit

print("")
print("Tests unitaires directs sur les fonctions")
print("")

# Cas normal
height = [2.71, 1.15]
weight = [165.3, 38.4]
bmi = give_bmi(height, weight)
print(bmi, type(bmi))
print("Apply limit 26:", apply_limit(bmi, 26))

# Cas d’erreur : listes de tailles différentes
try:
    give_bmi([1.8, 1.7], [70])
except Exception as e:
    print("Erreur attendue (tailles différentes):", e)

# Cas d’erreur : mauvais type dans height
try:
    give_bmi([1.8, "chips"], [70, 80])
except Exception as e:
    print("Erreur attendue (mauvais type):", e)

# Cas d’erreur : mauvais type dans limit
try:
    apply_limit([20.5, 25.3], "limite-limite")
except Exception as e:
    print("Erreur attendue (limit mauvais type):", e)
    
print("----------")
print("Test Ex01")
print("")
print("Manipuler une matrice 2D avec slice")
print("")
sys.path.append(os.path.join(os.path.dirname(__file__), "day01", "ex01"))
from array2D import slice_me

print("")
print("Tests unitaires directs sur slice_me")
print("")

family = [
    [1.80, 78.4],
    [2.15, 102.7],
    [2.10, 98.5],
    [1.88, 75.2]
]

print(slice_me(family, 0, 2))
print(slice_me(family, 1, -2))

# Cas d’erreur : une ligne n’est pas une liste
try:
    slice_me([1.80, [2.15, 102.7]], 0, 1)
except Exception as e:
    print("Erreur attendue (ligne pas une liste):", e)

# Cas d’erreur : longueurs inégales
try:
    slice_me([[1.80, 78.4], [2.15]], 0, 1)
except Exception as e:
    print("Erreur attendue (longueurs différentes):", e)
    
# Cas d’erreur : family n’est pas une liste
try:
    slice_me("not a list", 0, 1)
except Exception as e:
    print("Erreur attendue (family pas une liste):", e)
    
print("----------")
print("Test Ex02")
print("")
print("Tester ft_load pour JPEG et PNG")
print("")
sys.path.append(os.path.join(os.path.dirname(__file__), "day01", "ex02"))
from load_image import ft_load

print("")
print("Tests unitaires directs sur ft_load")
print("")

# Cas normal : JPEG
jpeg_path = os.path.join(os.path.dirname(__file__), "day01", "ex02", "landscape.jpg")
data_jpeg = ft_load(jpeg_path)
if data_jpeg is not None:
    print("Retour test : JPEG loaded, shape:", data_jpeg.shape)

# Cas normal : PNG
png_path = os.path.join(os.path.dirname(__file__), "day01", "ex02", "landspace.png")
data_png = ft_load(png_path)
if data_png is not None:
    print("Retour test : PNG loaded, shape:", data_png.shape)

# Cas d’erreur : fichier inexistant
data_missing = ft_load("file_does_not_exist.jpg")

# Cas d’erreur : format non supporté
txt_path = os.path.join(os.path.dirname(__file__), "day01", "ex02", "jesuisla.txt")
data_txt = ft_load(txt_path)

print("----------")
print("Test Ex03")
print("")
print("Tester ft_load et ft_zoom sur des images JPEG")
print("")

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "day01", "ex03"))
import load_image
importlib.reload(load_image)
from load_image import ft_load

print("")
print("Tests unitaires directs sur ft_load + ft_zoom")
print("")

# Cas normal : fichier JPEG valide
jpeg_path = os.path.join(os.path.dirname(__file__), "day01", "ex03", "animal.jpeg")
zoomed_image = ft_load(jpeg_path, (400, 400))
if zoomed_image is not None:
    print("Zoomed image shape:", zoomed_image.shape)
print("--- CAS D'ERREUR ---")
# Cas d’erreur : fichier inexistant
missing_path = os.path.join(os.path.dirname(__file__), "day01", "ex03", "missing.jpeg")
ft_load(missing_path, (400, 400))

# Cas d’erreur : format non supporté (PNG ou txt)
txt_path = os.path.join(os.path.dirname(__file__), "day01", "ex03", "jesuisla.txt")
ft_load(txt_path, (400, 400))

print("----------")
print("Test Ex04")
print("")
print("Tester ft_load et ft_rotate sur des images JPEG")
print("")

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "day01", "ex04"))
import load_image
importlib.reload(load_image)
from load_image import ft_load

print("")
print("Tests unitaires directs sur ft_load + ft_rotate")
print("")

# Cas normal : fichier JPEG valide
jpeg_path = os.path.join(os.path.dirname(__file__), "day01", "ex03", "animal.jpeg")
rotate_image = ft_load(jpeg_path, (400, 400))
if rotate_image is not None:
    print("Rotate image shape:", rotate_image.shape)
print("--- CAS D'ERREUR ---")
# Cas d’erreur : fichier inexistant
missing_path = os.path.join(os.path.dirname(__file__), "day01", "ex03", "missing.jpeg")
ft_load(missing_path, (400, 400))

# Cas d’erreur : format non supporté (PNG ou txt)
txt_path = os.path.join(os.path.dirname(__file__), "day01", "ex03", "jesuisla.txt")
ft_load(txt_path, (400, 400))

print("----------")
print("Test Ex05")
print("")
print("Tester ft_load + filtres d'image (invert, red, green, blue, grey)")
print("")

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "day01", "ex05"))
import load_image
importlib.reload(load_image)
from load_image import ft_load
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "day01", "ex04"))
import pimp_image
importlib.reload(pimp_image)
from pimp_image import ft_invert, ft_red, ft_green, ft_blue, ft_grey

print("")
print("Tests unitaires directs sur ft_load + filtres")
print("")

# Charger l'image
image_path = os.path.join(os.path.dirname(__file__), "day01", "ex05", "landscape.jpg")
array = ft_load(image_path)

# Appliquer les filtres
if array is not None:
    print("Applying invert filter")
    ft_invert(array)

    print("Applying red filter")
    ft_red(array)

    print("Applying green filter")
    ft_green(array)

    print("Applying blue filter")
    ft_blue(array)

    print("Applying grey filter")
    ft_grey(array)

# Cas d’erreur : fichier inexistant
missing_path = os.path.join(os.path.dirname(__file__), "day01", "ex05", "missing.jpg")
ft_load(missing_path)