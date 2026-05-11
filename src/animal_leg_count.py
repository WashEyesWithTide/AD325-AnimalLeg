FOUR_LEGGED_ANIMALS = frozenset(['lion', 'deer', 'elephant', 'horse', 'dog', 'cat'])

def animal_leg_count(animals: list[str]) -> int:
    return sum(1 for animal in animals if animal.lower() in FOUR_LEGGED_ANIMALS)

if __name__ == "__main__":
    animals = ['Lion', 'Deer', 'Elephant', 'Horse', 'Dog', 'Cat', 'Bird', 'Fish']
    print(f"Animals with four legs: {animal_leg_count(animals)}")