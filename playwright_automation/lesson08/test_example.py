from smart_assertions import soft_assert,verify_expectations
class TestExample:

    def test_verify_voting(self):
        soft_assert( 5==5,"FIVE IS NOT EQUAL TO GIVE")
        soft_assert( 5==4,"FIVE IS NOT EQUAL TO FOUR")
        soft_assert( 5==3,"FIVE IS NOT EQUAL TO THREE")
        verify_expectations()   