import threading
import sys

# --- Semaphores with Initial Values [cite: 171] ---
# Semaphore 'a' = 1 allows Process 1 to start immediately
sem_a = threading.Semaphore(1)

# Semaphore 'b' = 0 forces Process 2 to wait for P1
sem_b = threading.Semaphore(0)

# Semaphore 'c' = 0 forces Process 3 to wait for P2
sem_c = threading.Semaphore(0)

def process_1():
    while True:
        # Loop1:
        sem_a.acquire()      # Consumes the only 'a' token. (Value becomes 0)
        sys.stdout.write("H")
        sys.stdout.write("E")
        sys.stdout.flush()
        
        sem_b.release()      # Allow P2 to run once
        sem_b.release()      # Allow P2 to run a second time
        
        # In a real infinite loop, this would wait for 'a' again.
        # Since 'a' is never released elsewhere, P1 blocks here forever.

def process_2():
    while True:
        # Loop2: [cite: 179]
        sem_b.acquire()      # Wait for permission from P1
        sys.stdout.write("L")
        sys.stdout.flush()
        
        sem_c.release()      # Signal P3 that an 'L' is done
        
        # Loops back to wait for the second 'L' permission

def process_3():
    while True:
        # Loop3: [cite: 183]
        # We need two signals on 'c' (two Ls) before we print O
        sem_c.acquire()
        sem_c.acquire()
        
        sys.stdout.write("O")
        sys.stdout.flush()
        
        # Exit after printing to keep the output clean for the user
        # (The problem implies a loop, but logically it stops here for "HELLO")
        print("\nDone.") 
        return

# --- Execution ---
if __name__ == "__main__":
    t1 = threading.Thread(target=process_1)
    t2 = threading.Thread(target=process_2)
    t3 = threading.Thread(target=process_3, daemon=False)

    t1.daemon = True # Allow script to exit when P3 finishes
    t2.daemon = True

    t1.start()
    t2.start()
    t3.start()
    
    t3.join() # Wait for "O" to be printed