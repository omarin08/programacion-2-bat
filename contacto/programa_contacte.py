from contacte import Contacte
c1 = Contacte('Ana', '60938372', 'analolwtf@gmail.com')
print(c1.imprimir())
Contacte.cambiar_idioma('cs')
print(Contacte.idioma)

print(c1.validarCuentaCorreo(c1.cuenta_correo))
print(c1.validarCuentaCorreo('juanito lechero'))