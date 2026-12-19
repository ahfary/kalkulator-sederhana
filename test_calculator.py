"""Unit tests untuk Aplikasi Kalkulator Sederhana."""

import unittest

from calculator import (
    add,
    divide,
    format_number,
    modulo,
    multiply,
    power,
    square_root,
    subtract,
)


class TestCalculatorOperations(unittest.TestCase):
    """Menguji seluruh fungsi operasi aritmetika dan utilitas format."""

    def test_add(self) -> None:
        self.assertEqual(add(10, 5), 15)
        self.assertAlmostEqual(add(-2.5, 4.0), 1.5)

    def test_subtract(self) -> None:
        self.assertEqual(subtract(10, 4), 6)
        self.assertEqual(subtract(3, 8), -5)

    def test_multiply(self) -> None:
        self.assertEqual(multiply(6, 7), 42)
        self.assertEqual(multiply(-3, 4), -12)

    def test_divide(self) -> None:
        self.assertEqual(divide(20, 4), 5)
        self.assertAlmostEqual(divide(7, 2), 3.5)

    def test_divide_by_zero(self) -> None:
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)

    def test_modulo(self) -> None:
        self.assertEqual(modulo(10, 3), 1)

    def test_modulo_by_zero(self) -> None:
        with self.assertRaises(ZeroDivisionError):
            modulo(10, 0)

    def test_power(self) -> None:
        self.assertEqual(power(2, 8), 256)
        self.assertEqual(power(9, 0.5), 3.0)

    def test_square_root(self) -> None:
        self.assertEqual(square_root(81), 9.0)
        self.assertEqual(square_root(0), 0.0)

    def test_square_root_negative(self) -> None:
        with self.assertRaises(ValueError):
            square_root(-9)

    def test_format_number(self) -> None:
        self.assertEqual(format_number(15.0), "15")
        self.assertEqual(format_number(-0.0), "0")
        self.assertEqual(format_number(3.5), "3.5")
        self.assertEqual(format_number(10 / 3), "3.333333")


if __name__ == "__main__":
    unittest.main()
