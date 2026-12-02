def hanoi(n, source, target, helper, moves):
    """Move n disks from source to target, using helper.
    Every move is recorded in the list 'moves'."""

    # Base case: no disks left, nothing to do (this stops the recursion)
    if n == 0:
        return

    # Step 1: move the top n-1 disks out of the way (source -> helper)
    hanoi(n - 1, source, helper, target, moves)

    # Step 2: move the biggest disk (disk number n) to the target
    moves.append((n, source, target))

    # Step 3: move the n-1 disks from the helper onto the target
    hanoi(n - 1, helper, target, source, moves)


# ---------- RUN THE PROGRAM ----------
n = int(input("Enter the number of disks: "))

moves = []
hanoi(n, "A", "C", "B", moves)

print()
for number, (disk, source, target) in enumerate(moves, start=1):
    print(f"Move {number}: Disk {disk} from {source} to {target}")

print()
print("Total moves:", len(moves))