# Métodos en Python

# Parte 1: 14 métodos comunes de cadenas (ejemplos y comentarios a la derecha)
s = "  Hola Mundo 123  "            # cadena de ejemplo
print(s.upper())        # 1. upper(): convierte a MAYÚSCULAS
print(s.lower())        # 2. lower(): convierte a minúsculas
print(s.capitalize())   # 3. capitalize(): primera letra en mayúscula
print(s.title())        # 4. title(): cada palabra con inicial en mayúscula
print(s.strip())        # 5. strip(): elimina espacios al inicio y final
print(s.lstrip())       # 6. lstrip(): elimina espacios a la izquierda
print(s.split())        # 7. split(): divide por espacios en lista
print("-".join(["a","b","c"]))  # 8. join(): une elementos con separador
print(s.replace("123","ABC"))  # 9. replace(): reemplaza subcadenas
print(s.find("Mundo"))  # 10. find(): índice de la primera aparición o -1
print(s.index("Mundo")) # 11. index(): índice (lanza error si no existe)
print(s.startswith("  H"))  # 12. startswith(): True si empieza con...
print(s.endswith("  "))     # 13. endswith(): True si termina con...
print(s.count("o"))     # 14. count(): cuenta ocurrencias de una subcadena

# Parte 2: 14 métodos/operaciones comunes con listas (ejemplos y comentarios a la derecha)
lst = [3, 1, 4, 1]            # lista de ejemplo
lst.append(9)                 # 1. append(x): añade un elemento al final
print("append ->", lst)       # mostrar lista tras append
lst.extend([5,6])             # 2. extend(iterable): añade varios elementos
print("extend ->", lst)       # mostrar lista tras extend
lst.insert(1, 7)              # 3. insert(i, x): inserta x en la posición i
print("insert ->", lst)       # mostrar lista tras insert
lst.remove(1)                 # 4. remove(x): elimina la primera ocurrencia de x
print("remove ->", lst)       # mostrar lista tras remove
val = lst.pop()               # 5. pop(): elimina y devuelve el último elemento
print("pop ->", val, lst)     # mostrar valor devuelto y lista
print("index de 7 ->", lst.index(7))  # 6. index(x): índice de la primera ocurrencia
print("count de 1 ->", lst.count(1))  # 7. count(x): cuenta cuántas veces aparece x
lst.sort()                    # 8. sort(): ordena la lista in-place
print("sort ->", lst)         # mostrar lista ordenada
lst.reverse()                 # 9. reverse(): invierte el orden in-place
print("reverse ->", lst)      # mostrar lista invertida
copia = lst.copy()            # 10. copy(): copia superficial de la lista
print("copy ->", copia)       # mostrar copia
lst.clear()                   # 11. clear(): elimina todos los elementos
print("clear ->", lst)        # mostrar lista vacía
print("len(lista) ->", len(copia))     # 12. len(): longitud (operación muy usada)
print("sorted(copia) ->", sorted(copia)) # 13. sorted(): función que devuelve lista ordenada (no in-place)
print("list(reversed(copia)) ->", list(reversed(copia))) # 14. reversed(): devuelve iterator en orden inverso