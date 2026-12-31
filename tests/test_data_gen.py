from matcher.data_gen import generate_dataset, save_dataset


def test_same_seed_same_data():
    assert generate_dataset(seed=42) == generate_dataset(seed=42)


def test_files_are_byte_identical(tmp_path):
    save_dataset(generate_dataset(seed=42), tmp_path / "a")
    save_dataset(generate_dataset(seed=42), tmp_path / "b")
    for name in ["candidates", "jobs", "outcomes"]:
        file = f"{name}.jsonl"
        assert (tmp_path / "a" / file).read_bytes() == (tmp_path / "b" / file).read_bytes()


def test_row_counts():
    data = generate_dataset(seed=42)
    assert [len(data[k]) for k in ("candidates", "jobs", "outcomes")] == [300, 60, 1200]
