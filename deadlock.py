import threading
import time

# 1. Create Shared Resources Class
class Account:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
        # Using Semaphore(1) creates a binary semaphore (acts like a lock)
        self.lock = threading.Semaphore(1)

# 2. Transfer Function with Critical Section (matches your image logic)
def transfer(from_acc, to_acc, amount):
    t_name = threading.current_thread().name
    
    print(f"[{t_name}] Requesting lock for: {from_acc.name}")
    
    # wait(lock[account1]) - Acquire the first lock
    from_acc.lock.acquire()
    print(f"[{t_name}] ACQUIRED lock: {from_acc.name}")
    
    # --- ARTIFICIAL DELAY TO FORCE DEADLOCK ---
    # We sleep here to ensure the other thread has time to grab ITS first lock.
    # Without this, one thread might be fast enough to finish before the other starts.
    time.sleep(1) 
    # ------------------------------------------

    print(f"[{t_name}] Requesting lock for: {to_acc.name}")
    
    # wait(lock[account2]) - Try to acquire the second lock
    # This line will BLOCK FOREVER if the other thread holds this lock
    to_acc.lock.acquire()
    
    # --- CRITICAL SECTION ---
    print(f"[{t_name}] ACQUIRED lock: {to_acc.name}")
    print(f"[{t_name}] Transferring ${amount}...")
    from_acc.balance -= amount
    to_acc.balance += amount
    # ------------------------

    # signal(lock[account2])
    to_acc.lock.release()
    
    # signal(lock[account1])
    from_acc.lock.release()
    
    print(f"[{t_name}] Transfer Complete.")

# 3. Create Shared Resources
account1 = Account("Account A", 1000)
account2 = Account("Account B", 1000)

# 4. Create 2 Threads with opposing directions
# Thread 1: Locks A, then waits for B
t1 = threading.Thread(target=transfer, args=(account1, account2, 100), name="Thread-1")

# Thread 2: Locks B, then waits for A
t2 = threading.Thread(target=transfer, args=(account2, account1, 100), name="Thread-2")

print("--- Starting Simulation ---")
t1.start()
t2.start()

# Join threads (The program will hang here indefinitely)
t1.join()
t2.join()