# Test CSV Suite

valid_with_class.csv

Purpose:
Tests validation with the optional Class column.

Expected Result:
Validation should PASS.

valid_without_class.csv

Purpose:
Tests validation without the optional Class column.

Expected Result:
Validation should PASS.

missing_column.csv

Purpose:
Tests validation when V14 is missing.

Expected Result:
Validation should FAIL.

wrong_order.csv

Purpose:
Tests validation when V4 and V5 are swapped.

Expected Result:
Validation should FAIL.

missing_values.csv

Purpose:
Tests validation when missing values are present.

Expected Result:
Validation should FAIL.

empty.csv

Purpose:
Tests validation for an empty dataset with only headers.

Expected Result:
Validation should FAIL.

extra_columns.csv

Purpose:
Tests validation when an extra CustomerID column is present.

Expected Result:
Validation should FAIL.

duplicate_columns.csv

Purpose:
Tests validation when duplicate V10 columns exist.

Expected Result:
Validation should FAIL.

corrupt.csv

Purpose:
Tests validation for a deliberately invalid CSV file.

Expected Result:
Validation should FAIL.

large_dataset.csv

Purpose:
Tests performance on a large sampled dataset.

Expected Result:
Validation should PASS.

full_dataset.csv

Purpose:
Tests performance on the full original dataset.

Expected Result:
Validation should PASS.
