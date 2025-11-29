def get_grade(percent):
    if percent >= 90:
        return "A+"
    elif percent >= 80:
        return "A"
    elif percent >= 70:
        return "B"
    elif percent >= 60:
        return "C"
    else:
        return "D"

def main():
    name = input("Enter student name: ")
    marks = []

    for i in range(5):
        marks.append(int(input(f"Enter marks for subject {i+1}: ")))

    total = sum(marks)
    percent = total / 5
    grade = get_grade(percent)

    print("\n--- RESULT ---")
    print(f"Name: {name}")
    print(f"Total: {total}")
    print(f"Percentage: {percent}%")
    print(f"Grade: {grade}")

    # Save to file
    data_folder = Path("data")
    data_folder.mkdir(exist_ok=True)

    with open(data_folder / "results.txt", "a") as f:
        f.write(f"{name}, {total}, {percent}, {grade}\n")

if __name__ == "__main__":
    main()
