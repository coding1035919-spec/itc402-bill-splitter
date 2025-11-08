# bill_splitter.py

def read_positive_float(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
            if value <= 0:
                print("Please enter a positive number.")
                continue
            return value
        except ValueError:
            print("Invalid number. Try again.")

def read_nonempty(prompt):
    while True:
        s = input(prompt).strip()
        if s:
            return s
        print("Cannot be empty. Try again.")

def yes_no(prompt):
    while True:
        s = input(prompt + " [y/n]: ").strip().lower()
        if s in ("y", "n"):
            return s == "y"
        print("Enter y or n.")

def split_equal(total, n_people):
    return round(total / n_people, 2)

def split_weighted(total, weights):
    wsum = sum(weights)
    return [round((w / wsum) * total, 2) for w in weights]

def collect_people():
    people = []
    print("\nEnter roommate names (type 'done' to finish):")
    while True:
        name = input("Name: ").strip()
        if name.lower() == "done":
            break
        if name:
            people.append(name)
    if len(people) < 1:
        print("You need at least one person. Adding 'You'.")
        people = ["You"]
    return people

def collect_bill():
    print("\nAdd a bill:")
    btype = read_nonempty("Bill type (e.g., rent, electricity, internet): ")
    amount = read_positive_float("Bill amount ($): ")

    late_fee = 0.0
    if yes_no("Any late fee?"):
        late_fee = read_positive_float("Late fee ($): ")

    discount = 0.0
    if yes_no("Any discount/coupon?"):
        discount = read_positive_float("Discount amount ($): ")

    total = max(0.0, amount + late_fee - discount)
    return {"type": btype, "base": amount, "late_fee": late_fee, "discount": discount, "total": total}

def choose_split_mode(people):
    print("\nSplit mode:")
    print("1) Equal")
    print("2) Weighted (e.g., bigger room pays more)")
    while True:
        choice = input("Choose 1 or 2: ").strip()
        if choice in ("1", "2"):
            break
        print("Invalid choice.")
    if choice == "1":
        return ("equal", None)
    weights = []
    print("\nEnter weights (any positive numbers) corresponding to:")
    for p in people:
        w = read_positive_float(f"Weight for {p}: ")
        weights.append(w)
    return ("weighted", weights)

def allocate(total, mode, people, weights=None):
    if mode == "equal":
        share = split_equal(total, len(people))
        return {p: share for p in people}
    portions = split_weighted(total, weights)
    return {p: portions[i] for i, p in enumerate(people)}

def print_summary(all_bills, allocations_per_bill, grand_due_per_person):
    print("\n==== SUMMARY ====")
    total_sum = 0.0
    for i, bill in enumerate(all_bills, start=1):
        print(f"\n[{i}] {bill['type'].title()}  Base:${bill['base']:.2f}  Late:${bill['late_fee']:.2f}  Disc:${bill['discount']:.2f}  Total:${bill['total']:.2f}")
        total_sum += bill["total"]
        alloc = allocations_per_bill[i - 1]
        for person, amt in alloc.items():
            print(f"  - {person}: ${amt:.2f}")
    print(f"\nTOTAL of all bills: ${total_sum:.2f}")
    print("\n=== Amount Due per Person ===")
    for person, amt in grand_due_per_person.items():
        print(f"  {person}: ${amt:.2f}")
    print("=============================\n")

def main():
    print("=== Bill & Rent Splitter ===")
    people = collect_people()
    all_bills = []
    allocations_per_bill = []
    grand_due = {p: 0.0 for p in people}

    while True:
        if not yes_no("\nAdd a new bill?"):
            break
        bill = collect_bill()
        all_bills.append(bill)

        mode, weights = choose_split_mode(people)
        alloc = allocate(bill["total"], mode, people, weights)
        allocations_per_bill.append(alloc)

        for p, amt in alloc.items():
            grand_due[p] += amt

    if not all_bills:
        print("\nNo bills entered. Exiting.")
        return
    print_summary(all_bills, allocations_per_bill, grand_due)

if __name__ == "__main__":
    main()
