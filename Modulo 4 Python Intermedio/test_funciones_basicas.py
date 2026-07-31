import pytest
import funciones_basicas
###
#sum_list_cases
###
def test_sum_list_case1():
    # Arrange
    list_1 = [1, 2, 3, 4, 5]
    sum_list1 = sum(list_1)
    #Act
    total = funciones_basicas.sum_list(list_1)

    # Assert
    assert total == sum_list1

def test_sum_list_case2():
    # Arrange
    list_2 = [-1, -100, -50, -40]
    sum_list2 = sum(list_2)

    # Act
    total2 = funciones_basicas.sum_list(list_2)

    # Assert
    assert total2 == sum_list2

def test_sum_list_case3():
    # Arrange
    list_3 = [-1, -100, -50, 800, 50]
    sum_list3 = sum(list_3)

    # Act
    total3 = funciones_basicas.sum_list(list_3)

    # Assert
    assert total3 == sum_list3

###
#string_reverse cases
###


def test_string_reverse_case1():
    # Arrange
    input_string1 = "Hello"
    
    # Act
    reverse_string1 = funciones_basicas.string_reverse(input_string1)

    # Assert
    assert reverse_string1 == 'olleH'

def test_string_reverse_case2():
    # Arrange
    input_string2 = "Hello world"
        
    # Act
    reverse_string2 = funciones_basicas.string_reverse(input_string2)
    
    # Assert
    assert reverse_string2 == 'dlrow olleH'

def test_string_reverse_case3():
    # Arrange
    input_string3 = "Python123!"
        
    # Act
    reverse_string3 = funciones_basicas.string_reverse(input_string3)
    
    # Assert
    assert reverse_string3 == '!321nohtyP'

def test_upper_lower_case1():
    # Arrange
    input_string1 = "python"
    expected = "There are 0 upper cases and 6 lower cases"
    # Act
    result = funciones_basicas.upper_lower(input_string1)

    # Assert
    assert result == expected

def test_upper_lower_case2():
    # Arrange
    input_string2 = "PyThOn"
    expected = "There are 3 upper cases and 3 lower cases"
    # Act
    result = funciones_basicas.upper_lower(input_string2)

    # Assert
    assert result == expected

def test_upper_lower_case3():
    # Arrange
    input_string3 = "123456"
    expected = "There are 0 upper cases and 0 lower cases"
    # Act
    result = funciones_basicas.upper_lower(input_string3)

    # Assert
    assert result == expected


def test_order_string_case1():
    # Arrange
    words = "zebra-arbol-casa"
    expected = "arbol-casa-zebra"
    # Act
    ordered_words = funciones_basicas.order_string(words)

    #Assert
    assert ordered_words == expected

def test_order_string_case2():
    # Arrange
    words = "banano-manzana-zanahoria"
    expected = "banano-manzana-zanahoria" #verifica que tambien funcione con palabras ya ordenadas
    # Act
    ordered_words = funciones_basicas.order_string(words)

    #Assert
    assert ordered_words == expected

def test_order_string_case3():
    # Arrange
    words = "monitor-a-computadora"
    expected = "a-computadora-monitor"
    # Act
    ordered_words = funciones_basicas.order_string(words)

    #Assert
    assert ordered_words == expected


def test_is_prime_case1():
    # Arrange
    number = 7
    expected = True

    # Act
    result = funciones_basicas.is_prime(number)
    # Assert
    assert result == expected

def test_is_prime_case2():
    # Arrange
    number = 9
    expected = False

    # Act
    result = funciones_basicas.is_prime(number)
    # Assert
    assert result == expected

def test_is_prime_case3():
    # Arrange
    number = 1
    expected = False

    # Act
    result = funciones_basicas.is_prime(number)
    # Assert
    assert result == expected

def test_prime_list_case1():
    # Arrange
    input_list = [1, 4, 7, 9, 11]
    expected = [7, 11]

    # Act
    result = funciones_basicas.prime_list(input_list)

    # Assert
    assert result == expected

def test_prime_list_case2():
    # Arrange
    input_list = [2, 3, 5, 7]
    expected = [2, 3, 5, 7]

    # Act
    result = funciones_basicas.prime_list(input_list)

    # Assert
    assert result == expected

def test_prime_list_case3():
    # Arrange
    input_list = [1, 4, 6, 8, 9]
    expected = []

    # Act
    result = funciones_basicas.prime_list(input_list)

    # Assert
    assert result == expected