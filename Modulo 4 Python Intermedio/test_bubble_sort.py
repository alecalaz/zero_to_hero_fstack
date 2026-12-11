import pytest
from random import randrange, randint
from tarea_algo_ordenamiento import bubble_sort

def test_bubble_sort_small_list():
    
    #Arrange(preparar)
    small_list = [5, 2, 8, 1]
    sorted_small_list = sorted(small_list)
    #Act(ejecutar)
    bubble_sort(small_list)
    #Assert(verificar)
    assert small_list == sorted_small_list


def test_bubble_sort_large_list():

    # Arrange
    large_list = list(range(101, 0, -1))

    sorted_large_list = sorted(large_list)

    # Act
    bubble_sort(large_list)

    # Assert
    assert large_list == sorted_large_list


def test_bubble_sort_empty_list():

    # Arrange
    empty_list = []

    # Act
    bubble_sort(empty_list)

    # Assert
    assert empty_list == []


def test_bubble_sort_not_list():

    # Arrange
    integer = 10

    # Act + Assert
    with pytest.raises(TypeError): #type error -> dato recibido no es valido. Value error -> tipo de dato es correcto pero su valor no es valido
        bubble_sort(integer)

