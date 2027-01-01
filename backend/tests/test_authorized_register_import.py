import pytest
from scripts.import_authorized_register import load_rows

def test_load_rows_preserves_registration_number_as_text(tmp_path):
    path=tmp_path/"students.csv"
    path.write_text("register_number,full_name,department_code\n0012345678901234,Demo Student,AIML\n",encoding="utf-8")
    rows=load_rows(path)
    assert rows[0]["register_number"] == "0012345678901234"

@pytest.mark.parametrize("bad", ["2.40392E+15", "2.40392E15", "2.40392e-15"])
def test_rejects_scientific_notation(tmp_path,bad):
    path=tmp_path/"students.csv"
    path.write_text(f"register_number,full_name,department_code\n{bad},Demo Student,AIML\n",encoding="utf-8")
    with pytest.raises(ValueError, match="scientific notation"):
        load_rows(path)

def test_rejects_duplicate_register_numbers(tmp_path):
    path=tmp_path/"students.csv"
    path.write_text("register_number,full_name,department_code\n001,One,AIML\n001,Two,AIML\n",encoding="utf-8")
    with pytest.raises(ValueError, match="duplicate"):
        load_rows(path)

def test_rejects_missing_required_column(tmp_path):
    path=tmp_path/"students.csv"
    path.write_text("register_number,full_name\n001,One\n",encoding="utf-8")
    with pytest.raises(ValueError, match="must contain"):
        load_rows(path)
