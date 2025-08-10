from openstatistics.data.processing import standardize
from openstatistics.data.pipelines import apply_pipeline
from openstatistics.data.streaming import OnlineMean
from openstatistics.data.validation import assert_same_length


def test_data_modules():
    xs = [1.0, 2.0, 3.0]
    zs = standardize(xs)
    assert len(zs) == len(xs)

    result = apply_pipeline(xs, [lambda v: (t * 2 for t in v)])
    assert result == [2.0, 4.0, 6.0]

    om = OnlineMean()
    for v in xs:
        om.update(v)
    assert om.count == 3 and om.mean == sum(xs) / len(xs)

    assert_same_length([1, 2], ["a", "b"])  # no error


