import pytest


class TestPytestExample:

    @pytest.fixture(autouse=True,scope="class")
    def setup(self):
        print("\nThis is a setup")
        yield
        print("\nThis is a teardown")

    def test_01(self):
        print("\nThis is test01")

    def test_02(self):
        print("\nThis is test02")