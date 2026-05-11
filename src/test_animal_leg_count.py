import unittest
from animal_leg_count import animal_leg_count

class TestCases(unittest.TestCase):
    def test_example_1(self):
        animals = ['lion', 'monkey', 'deer', 'snake', 'elephant']
        self.assertEqual(animal_leg_count(animals), 3)

    def test_example_2(self):
        animals = ['frog', 'horse', 'spider', 'ant']
        self.assertEqual(animal_leg_count(animals), 1)
    def test_none(self):
        self.assertEqual(animal_leg_count([]), 0)
    def test_case_sensitive(self):
        animals = ['Lion', 'DEEr', 'ElepHant', 'HorSe', 'Dog', 'cAt']
        self.assertEqual(animal_leg_count(animals), 6)
    def test_not_in_list(self):
        animals = ['paperclip', 'spoon', 'fork']
        self.assertEqual(animal_leg_count(animals), 0)
    def test_no_four_legged(self):
        animals = ['bird', 'fish', 'snake', 'centipede']
        self.assertEqual(animal_leg_count(animals), 0)

if __name__ == '__main__':
    unittest.main()