import pytest
from busqueda import busqueda_lineal, busqueda_binaria_iterativa, busqueda_binaria_recursiva

def test_busqueda_lineal():
    lista1 = [3, 5, 7, 9, 11]
    lista2 = []
    lista3 = [10, 20, 30, 40]
    assert busqueda_lineal(lista1, 7) == 2
    assert busqueda_lineal(lista2, 5) == -1
    assert busqueda_lineal(lista3, 40) == 3

def test_busqueda_binaria_iterativa():
    lista1 = [1, 3, 5, 7, 9, 11]
    lista2 = [2, 4, 6, 8, 10]
    lista3 = [0, 10, 20, 30, 40, 50]
    assert busqueda_binaria_iterativa(lista1, 7) == 3
    assert busqueda_binaria_iterativa(lista2, 5) == -1
    assert busqueda_binaria_iterativa(lista3, 50) == 5

def test_busqueda_binaria_recursiva():
    lista1 = [2, 4, 6, 8, 10, 12]
    lista2 = [1, 2, 3, 4, 5]
    lista3 = [5, 10, 15, 20, 25]
    assert busqueda_binaria_recursiva(lista1, 8) == 3
    assert busqueda_binaria_recursiva(lista2, 6) == -1
    assert busqueda_binaria_recursiva(lista3, 25) == 4
