import subprocess
import sys
import os
from time import sleep
from tqdm import tqdm

# print("Test Ex00")
# print("")
# print("Apprendre les différentes façon de créer des listes")
# print("")
# print("    List = liste ordonnée et modifiable --- Tuple = liste non modifiable")
# print("    Set = ensemble non ordonnée et sans doublons --- Dict = un dictionnaire clé / valeur")
# print("")
# script_path = os.path.join(os.path.dirname(__file__), "day00", "ex00", "Hello.py")
# subprocess.run([sys.executable, script_path])

# print("----------")
# print("Test Ex01")
# print("")
# print("Apprendre comment formater")
# print("")
# script_path = os.path.join(os.path.dirname(__file__), "day00", "ex01", "format_ft_time.py")
# subprocess.run([sys.executable, script_path])

# print("----------")
# print("Test Ex02")
# print("")
# print("Apprendre que tout est considéré comme un objet")
# print("")
# print("-isinstance- permet de vérifier si un objet est bien du type qu'on souhaite")
# print("")
# sys.path.append(os.path.join(os.path.dirname(__file__), "day00", "ex02"))
# from find_ft_type import all_thing_is_obj

# ft_list = ["Hello", "tata!"]
# ft_tuple = ("Hello", "toto!")
# ft_set = {"Hello", "tutu!"}
# ft_dict = {"Hello" : "titi!"}

# all_thing_is_obj(ft_list)
# all_thing_is_obj(ft_tuple)
# all_thing_is_obj(ft_set)
# all_thing_is_obj(ft_dict)
# all_thing_is_obj("Brian")
# all_thing_is_obj("Toto")
# print(all_thing_is_obj(10))

# script_path = os.path.join(os.path.dirname(__file__), "day00", "ex02", "find_ft_type.py")
# subprocess.run([sys.executable, script_path])

# print("")
# print("TEST SANS RIEN")
# sys.path.append(os.path.join(os.path.dirname(__file__), "day00", "ex02"))
# script_path = os.path.join(os.path.dirname(__file__), "day00", "ex02", "find_ft_type.py")
# subprocess.run([sys.executable, script_path])
# print("TEST FINI")

# print("----------")
# print("Test Ex03")
# print("")
# print("Découvrir les différentes sortes de -NULL-")
# print("")
# sys.path.append(os.path.join(os.path.dirname(__file__), "day00", "ex03"))

# from NULL_not_found import NULL_not_found

# Nothing = None
# Garlic = float("NaN")
# Zero = 0
# Empty = ''
# Fake = False


# NULL_not_found(Nothing)
# NULL_not_found(Garlic)
# NULL_not_found(Zero)
# NULL_not_found(Empty)
# NULL_not_found(Fake)
# print(NULL_not_found("Brian"))
# script_path = os.path.join(os.path.dirname(__file__), "day00", "ex03", "NULL_not_found.py")
# subprocess.run([sys.executable, script_path])

# print("")
# print("TEST SANS RIEN")
# sys.path.append(os.path.join(os.path.dirname(__file__), "day00", "ex03"))
# script_path = os.path.join(os.path.dirname(__file__), "day00", "ex03", "NULL_not_found.py")
# subprocess.run([sys.executable, script_path])
# print("TEST FINI")

# print("----------")
# print("Test Ex04")
# print("")
# print("Premier script, gestion des erreurs, try/catch")
# print("")
# script_path = os.path.join("day00", "ex04", "whatis.py")
# tests = [
#     ["14"],
#     ["-5"],
#     [],
#     ["0"],
#     ["Hi!"],
#     ["13", "5"],
#     ["199999"],
# ]

# for args in tests:
# 	cmd = [sys.executable, script_path] + args
# 	result = subprocess.run(cmd, capture_output=True, text=True)

# 	if result.stdout.strip():
# 		print(result.stdout.strip())
		
# 	if result.stderr.strip():
# 		print(result.stderr.strip())
		
# 	if result.returncode != 0:
# 		pass

# print("----------")
# print("Test Ex05")
# print("")
# print("Compter les lettres, espaces, chiffres et ponctuations dans une chaîne")
# print("")

# script_path = os.path.join(os.path.dirname(__file__), "day00", "ex05", "building.py")

# cmd = [sys.executable, script_path, "Python 3.0, released in 2008, was a major revision that is not completely backward-compatible with earlier versions. Python 2 was discontinued with version 2.7.18 in 2020."]
# result = subprocess.run(cmd, capture_output=True, text=True)

# print("Test avec argument:")
# print(result.stdout.strip())
# if result.stderr.strip():
#     print("Erreur:", result.stderr.strip())

# cmd = [sys.executable, script_path]
# result = subprocess.run(cmd, input="Hello World!\n", capture_output=True, text=True)

# print("\nTest avec stdin:")
# print(result.stdout.strip())
# if result.stderr.strip():
#     print("Erreur:", result.stderr.strip())


# print("----------")
# print("Test Ex06")
# print("")
# print("Filtrer les mots plus longs que n")
# print("")

# script_path = os.path.join(os.path.dirname(__file__), "day00", "ex06", "filterstring.py")
# tests = [
#     ["Hello World from Python", "3"],
#     ["Short words only", "5"],
#     ["Mixed123 text OK", "2"],
# ]

# for args in tests:
#     cmd = [sys.executable, script_path] + args
#     result = subprocess.run(cmd, capture_output=True, text=True)
#     print(f"Test args={args}:")
#     print(result.stdout.strip())
#     if result.stderr.strip():
#         print("Erreur:", result.stderr.strip())
#     print("")

# bad_tests = [
#     [],
#     ["Hello world"],
#     ["Hello world", "NaN"],
#     ["Hello, world!", "3"],
# ]

# for args in bad_tests:
#     cmd = [sys.executable, script_path] + args
#     result = subprocess.run(cmd, capture_output=True, text=True)
#     print(f"Test args={args} (ERREUR ATTENDUE):")
#     if result.stdout.strip():
#         print(result.stdout.strip())
#     if result.stderr.strip():
#         print("Erreur:", result.stderr.strip())
#     print("")

# print("----------")
# print("Test Ex07")
# print("")
# print("Créer un traducteur en morse. Apprendre à faire un dictionnaire")
# print("")
# script_path = os.path.join(os.path.dirname(__file__), "day00", "ex07", "sos.py")
# tests = [
#     ["coucou"],
#     ["sos"],
#     ["j aime pas les harengs"],
#     ["$alut"],
#     ["xXcamarchepasXx", "oOtoutnulOo"],
# ]

# for args in tests:
#     cmd = [sys.executable, script_path] + args
#     result = subprocess.run(cmd, capture_output=True, text=True)
#     print(f"Test args={args}:")
#     print(result.stdout.strip())
#     if result.stderr.strip():
#         print("Erreur:", result.stderr.strip())
#     print("")
    

# print("----------")
# print("Test Ex08")
# print("")
# print("Créer une barre de progression. Découverte de Yield")
# print("")
# sys.path.append(os.path.join(os.path.dirname(__file__), "day00", "ex08"))
# from Loading import ft_tqdm
# for elem in ft_tqdm(range(333)):
# 	sleep(0.005)
# print()
# for elem in tqdm(range(333)):
# 	sleep(0.005)
# print()
    
print("----------")
print("Test Ex09")
print("")
print("Créer et installer un package avec pip")
print("")
ex09_path = os.path.join(os.path.dirname(__file__), "day00", "ex09")
subprocess.run([sys.executable, "-m", "build"], cwd=ex09_path)
package_tar = os.path.join(ex09_path, "dist", "ft_package-0.0.1.tar.gz")
subprocess.run([sys.executable, "-m", "pip", "install", "--force-reinstall", package_tar])
from ft_package import count_in_list
print(count_in_list(["toto", "tata", "toto"], "toto"))
print(count_in_list(["toto", "tata", "toto"], "tutu"))
print("\nInfos package ft_package :")
subprocess.run([sys.executable, "-m", "pip", "show", "-v", "ft_package"])
