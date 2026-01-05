import threading
import time
import random

# --- Shared Memory & Semaphores ---
BUFFER_SIZE = 100
buffer = [] # The "particle buffer" [cite: 135]

# Semaphores
# 'spaces' tracks empty slots (initially 100) [cite: 127]
spaces = threading.Semaphore(BUFFER_SIZE) 

# 'items' tracks filled slots (initially 0)
items = threading.Semaphore(0)

# 'mutex' protects critical sections for atomic pair insertion/removal
mutex = threading.Lock() 

def producer(id):
    while True:
        # Simulate producing a pair
        p1 = f"P{id}-A"
        p2 = f"P{id}-B"
        time.sleep(random.uniform(0.1, 0.5))
        
        # 1. Wait for 2 empty spaces
        # We acquire spaces BEFORE mutex to prevent deadlock (Hold & Wait) [cite: 130]
        spaces.acquire()
        spaces.acquire()
        
        # 2. Enter Critical Section
        mutex.acquire()
        try:
            # Place pair in consecutive locations [cite: 126]
            buffer.append(p1)
            buffer.append(p2)
            print(f"Producer {id} added: {p1}, {p2} | Buffer: {len(buffer)}")
        finally:
            mutex.release()
            
        # 3. Signal that 2 items are available
        items.release()
        items.release()

def consumer():
    while True:
        # 1. Wait for 2 items to be available [cite: 128]
        items.acquire()
        items.acquire()
        
        # 2. Enter Critical Section
        mutex.acquire()
        try:
            # Fetch pair (FIFO)
            p1 = buffer.pop(0)
            p2 = buffer.pop(0)
            print(f"Consumer packaged: {p1}, {p2}")
        finally:
            mutex.release()
            
        # 3. Signal that 2 spaces are free
        spaces.release()
        spaces.release()
        
        time.sleep(random.uniform(0.2, 0.6))

# --- Execution ---
if __name__ == "__main__":
    # Create multiple producers and one consumer [cite: 119, 122]
    t1 = threading.Thread(target=producer, args=(1,))
    t2 = threading.Thread(target=producer, args=(2,))
    cons = threading.Thread(target=consumer)

    t1.start()
    t2.start()
    cons.start()