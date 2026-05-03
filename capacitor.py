from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex1.factories import HealingCreatureFactory as HF
from ex1.factories import TransformCreatureFactory as TF
from ex1.capabilities import HealCapability, TransformCapability


def test_healing(factory: HF) -> None:
    print("Testing Creature with healing capability")
    base = factory.create_base()
    print("base:")
    print(base.describe())
    print(base.attack())
    if isinstance(base, HealCapability):
        print(base.heal())
    evolved = factory.create_evolved()
    print("evolved:")
    print(evolved.describe())
    print(evolved.attack())
    if isinstance(evolved, HealCapability):
        print(evolved.heal())


def test_transform(factory: TF) -> None:
    print("Testing Creature with transform capability")
    base = factory.create_base()
    print("base:")
    print(base.describe())
    print(base.attack())
    if isinstance(base, TransformCapability):
        print(base.transform())
        print(base.attack())
        print(base.revert())
    evolved = factory.create_evolved()
    print("evolved:")
    print(evolved.describe())
    print(evolved.attack())
    if isinstance(evolved, TransformCapability):
        print(evolved.transform())
        print(evolved.attack())
        print(evolved.revert())


if __name__ == "__main__":
    healing_factory = HealingCreatureFactory()
    transform_factory = TransformCreatureFactory()
    test_healing(healing_factory)
    test_transform(transform_factory)
