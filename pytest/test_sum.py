import pytest

class TestSum():

    @pytest.mark.parametrize("test_param,result_value", [
        ([4,2,3,1], 10),
        ([True,2,False,3,4, 2], 12),
        ([5, -10, 1 , -1], -5),
        ([10, 0], 10)
    ], ids=["positive", "boolean", "negative", "with zero"])
    def test_sum_list(self, test_param, result_value):
        assert result_value == sum(test_param)

    def test_sum_list_fail(self):
        test_param = [5, 2, 3, 4]
        assert 10 != sum(test_param)

    def test_sum_tuple(self):
        test_param = (4, 2, 3, 1)
        assert 10 == sum(test_param)

    def test_sum_dict(self):
        test_param = {3, 2, 4, 1}
        assert 10 == sum(test_param)