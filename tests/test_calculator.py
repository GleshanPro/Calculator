import pytest
from src.calculate import calculate
from src.calc_error import CalcError

class TestCalculator:
    """Тесты для калькулятора"""

    @pytest.mark.parametrize("expression", [
        '',
        '   ',
        '\t\n',
    ])
    def test_empty_input(self, expression):
        """Тест пустого ввода"""
        with pytest.raises(CalcError, match="Пустой ввод"):
            calculate(expression)

    @pytest.mark.parametrize("expression", [
        '5/0',
        '10/(5-5)',
        '(3+2)/(2-2)',
        '5%0',
        '5//0'
    ])
    def test_division_by_zero(self, expression):
        """Тест деления на ноль"""
        with pytest.raises(CalcError, match="Деление на ноль"):
            calculate(expression)

    @pytest.mark.parametrize("expression", [
        '0**-1'
    ])
    def test_zero_in_negative_power(self, expression):
        """Тест возведения нуля в отрицательную степень"""
        with pytest.raises(CalcError, match="Ноль не может быть возвёден в отрицательную степень"):
            calculate(expression)

    @pytest.mark.parametrize("expression", [
        '-1**0.5',
        '-1**2**-1',
        '-1**(1/2)'
    ])
    def test_complex(self, expression):
        """Тест комплексных чисел"""
        with pytest.raises(CalcError, match="Нет решений в действительных числах"):
            calculate(expression)

    @pytest.mark.parametrize("expression", [
        '5.5//2',
        '3.2%2',
        '2.1//1.5',
        '4.2%1.2',
    ])
    def test_integer_operators_with_floats(self, expression):
        """Тест целочисленных операторов с вещественными числами"""
        with pytest.raises(CalcError, match="Использование операторов '//' или '%' допустимо только для целых"):
            calculate(expression)

    @pytest.mark.parametrize("expression", [
        '2@3',
        '5#2',
        'abc',
        '2 + abc',
    ])
    def test_invalid_characters(self, expression):
        """Тест некорректных символов"""
        with pytest.raises(CalcError, match="Некорректный ввод около:"):
            calculate(expression)

    # ----
    @pytest.mark.parametrize("expression", [
        ')(2+3)',
        '((2+)3))'
    ])
    def test_open_parenthesis_errors(self, expression):
        """Тест не открытых скобочных выражений"""
        with pytest.raises(CalcError, match="Вы не открыли скобочное выражение"):
            calculate(expression)
            
    @pytest.mark.parametrize("expression", [
        '((2+3)',
        '(2*(3+4)',
        '((1+1'
    ])
    def test_close_parenthesis_errors(self, expression):
        """Тест не закрытых скобочных выражений"""
        with pytest.raises(CalcError, match="Вы не закрыли скобочное выражение"):
            calculate(expression)
            
    # ----

    @pytest.mark.parametrize("expression", [
        '2**3**',
        '5*/2',
        '2***3',
        '2///7'
    ])
    def test_invalid_operator_sequences(self, expression):
        """Тест недопустимых последовательностей операторов"""
        with pytest.raises(CalcError):
            calculate(expression)

    @pytest.mark.parametrize("expression", [
        '999999999999999999999999999999999999999999999999**999999999999999999999999999999999999999999999999',
        '1000000000000000000000**100000000000000000000'
    ])
    def test_overflow(self, expression):
        """Тест переполнения"""
        with pytest.raises(OverflowError):
            calculate(expression)


    # Тесты корректных выражений
    @pytest.mark.parametrize("expression,expected", [
        ('2+3', 5),
        ('2*3', 6),
        ('5-3', 2),
        ('6/2', 3.0),
        ('7//2', 3),
        ('7%2', 1),
        ('2**3', 8),
        ('2+3*4', 14),
        ('(2+3)*4', 20),
        ('-5', -5),
        ('--5', 5),
        ('2.5+3.5', 6.0),
        ('(-1**1)/2', -0.5),
        ('1+(1+(1+(1)))', 4),
        ('+-+-+-+7', -7),
        ('+-+-+-+-7', 7),
        ('(' * 100 + '1+1' + ')' * 100, 2)
    ])
    def test_valid_expressions(self, expression, expected):
        """Тест корректных выражений"""
        assert calculate(expression) == expected
