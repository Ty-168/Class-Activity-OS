import threading
import time

class Account:
    def __init__(self, id, balance):
        self.id = id
        self.balance = balance
        # The 'lock' array from the image corresponds to this semaphore
        self.lock = threading.Semaphore(1) 

    def __repr__(self):
        return f"Account(id={self.id})"

def transfer(account1, account2, amount):
    # Logic from your image: Determine order using min/max
    # int a = min(account1, account2)
    # int b = max(account1, account2)
    
    # In Python, we compare the unique IDs of the account objects
    if account1.id < account2.id:
        acc_a = account1
        acc_b = account2
    else:
        acc_a = account2
        acc_b = account1

    t_name = threading.current_thread().name

    # wait(lock[a]) - As shown in the image, lock the 'min' account first
    print(f"[{t_name}] Requesting lock for MIN account: {acc_a.id}")
    acc_a.lock.acquire()
    print(f"[{t_name}] ACQUIRED lock for: {acc_a.id}")

    # --- Force Context Switch (Simulation Only) ---
    # Even if we sleep here, deadlock is impossible because 
    # the other thread cannot hold 'b' while waiting for 'a'.
    time.sleep(1) 
    # ----------------------------------------------

    # wait(lock[b]) - Lock the 'max' account second
    print(f"[{t_name}] Requesting lock for MAX account: {acc_b.id}")
    acc_b.lock.acquire()
    print(f"[{t_name}] ACQUIRED lock for: {acc_b.id}")

    # --- CRITICAL SECTION (The Transfer) ---
    print(f"[{t_name}] Transferring ${amount} from {account1.id} to {account2.id}...")
    account1.balance -= amount
    account2.balance += amount
    # ---------------------------------------

    # signal(lock[b]) - Release in reverse order
    acc_b.lock.release()
    
    # signal(lock[a])
    acc_a.lock.release()
    
    print(f"[{t_name}] Transfer Complete. Locks released.")

# 1. Setup Resources with IDs
# The IDs are crucial for the min/max logic to work
acc_obj1 = Account(id=10, balance=1000)
acc_obj2 = Account(id=20, balance=1000)

# 2. Create Threads with Opposing Directions
# Thread-1 tries to transfer 10 -> 20
t1 = threading.Thread(target=transfer, args=(acc_obj1, acc_obj2, 100), name="Thread-1")

# Thread-2 tries to transfer 20 -> 10
# Without the min/max logic, this would deadlock.
t2 = threading.Thread(target=transfer, args=(acc_obj2, acc_obj1, 100), name="Thread-2")

print("--- Starting Simulation based on Image Logic ---")
t1.start()
t2.start()

t1.join()
t2.join()
print("--- Finished (Deadlock Prevented) ---")