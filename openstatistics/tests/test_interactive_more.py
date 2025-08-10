from openstatistics.visualization.interactive import bin_values


def test_bin_values_edge_cases():
    assert bin_values([], bins=3) == [0, 0, 0]
    assert bin_values([1, 1, 1], bins=3) == [0, 0, 3]
    # bins <= 0 falls back to default 10
    counts = bin_values([0, 1], bins=0)
    assert len(counts) == 10


