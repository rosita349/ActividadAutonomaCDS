import pytest
from ordenamiento import burbuja, seleccion, insercion, ordenamiento_mezcla, ordenamiento_rapido


listas = [
    [3, 1, 4, 2],
    [10, 5, 8, 1, 7],
    [2, 3, 2, 1, 0]
]

def test_burbuja():
    assert burbuja(list(listas[0])) == sorted(listas[0])
    assert burbuja(list(listas[1])) == sorted(listas[1])
    assert burbuja(list(listas[2])) == sorted(listas[2])

def test_seleccion():
    assert seleccion(list(listas[0])) == sorted(listas[0])
    assert seleccion(list(listas[1])) == sorted(listas[1])
    assert seleccion(list(listas[2])) == sorted(listas[2])

def test_insercion():
    assert insercion(list(listas[0])) == sorted(listas[0])
    assert insercion(list(listas[1])) == sorted(listas[1])
    assert insercion(list(listas[2])) == sorted(listas[2])

def test_merge_sort():
    assert ordenamiento_mezcla(list(listas[0])) == sorted(listas[0])
    assert ordenamiento_mezcla(list(listas[1])) == sorted(listas[1])
    assert ordenamiento_mezcla(list(listas[2])) == sorted(listas[2])

def test_quick_sort():
    assert ordenamiento_rapido(list(listas[0])) == sorted(listas[0])
    assert ordenamiento_rapido(list(listas[1])) == sorted(listas[1])
    assert ordenamiento_rapido(list(listas[2])) == sorted(listas[2])
