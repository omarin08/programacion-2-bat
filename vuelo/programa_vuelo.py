from vuelo import Vuelo
if __name__ == '__main__':
    v1 = Vuelo('Bolivia', 'China', '19-10', 'first class')
    v2 = Vuelo('Valencia', 'Paris', '09-04')
    v3 = Vuelo('Bolivia', 'China', '19-10', 'first class')

print(v1.imprimir())
print(v2.imprimir())
print(v1)
print(v1 == v2)
print(v1 == v3)
