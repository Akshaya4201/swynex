import csv

input_file = "working_data.csv"

with open(input_file, "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        reset = int(row["reset"])
        enable = int(row["enable"])
        a = int(row["input_a"])
        b = int(row["input_b"])
        expected = int(row["expected_output"])

        observed = (1 - reset) * enable * a * b

        if observed == expected:
            result = "PASS"
        else:
            result = "FAIL"

        print(row["case_id"], result,
              "Expected:", expected,
              "Observed:", observed)