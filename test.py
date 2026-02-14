file1_path = 'input/donnees.db'
file1 = open(file1_path, 'r')

#file1.write('\n{"name": "loic", "prenom":"lo", "age": 22}\n')
liste = file1.readlines()
print(liste[1])


file1.close
