#!/usr/bin/env python3
"""
Script to continuously consume ALL available RAM on a Linux system
WARNING: This will make the system extremely unstable! Use with extreme caution.
"""

import psutil
import sys
import time

def consume_memory():
    """Continuously consume memory as it becomes available"""
    print("Starting CONTINUOUS memory consumption...")
    print("Press Ctrl+C to stop (releasing memory may take time)")
    
    # Get initial memory info
    initial_memory = psutil.virtual_memory()
    print(f"Total RAM: {initial_memory.total / (1024**3):.2f} GB")
    print(f"Initial available: {initial_memory.available / (1024**3):.2f} GB")
    
    # Create list to hold memory references
    memory_blocks = []
    allocated_mb = 0
    last_report = 0
    
    print("\nMonitoring and filling memory in real-time...")
    print("-" * 60)
    
    try:
        while True:
            # Get current available memory
            current_memory = psutil.virtual_memory()
            available = current_memory.available
            
            # === ТРЁХУРОВНЕВАЯ АДАПТАЦИЯ РАЗМЕРА ЧАНКА ===
            if available >= 100 * 1024 * 1024:  # 100 MiB
                chunk_size = 100 * 1024 * 1024
            elif available >= 10 * 1024 * 1024:   # 10 MiB
                chunk_size = 10 * 1024 * 1024
            elif available >= 1 * 1024 * 1024:    # 1 MiB
                chunk_size = 1 * 1024 * 1024
            else:
                # Wait if less than 1 MiB available
                if time.time() - last_report > 2:
                    print(f"⚠️  Waiting for memory... Available: {available / (1024**2):.2f} MiB")
                    last_report = time.time()
                time.sleep(0.5)
                continue
            
            # Try to allocate
            try:
                block = bytearray(chunk_size)
                memory_blocks.append(block)
                allocated_mb += chunk_size / (1024 * 1024)
                
                # Throttled progress reporting
                if time.time() - last_report > 1:
                    print(f"📊 Filled: {allocated_mb:.2f} MiB | "
                          f"Free: {psutil.virtual_memory().available / (1024**2):.2f} MiB | "
                          f"Chunk: {chunk_size/(1024**2):.2f} MiB")
                    last_report = time.time()
                    
            except MemoryError:
                time.sleep(0.1)
                continue
                
    except KeyboardInterrupt:
        print("\n" + "-" * 60)
        print("Releasing memory (this may take time)...")
    
    # Release memory in chunks
    total_blocks = len(memory_blocks)
    for i in range(0, len(memory_blocks), 100):
        del memory_blocks[:100]
        if i % 1000 == 0:
            print(f"🔄 Releasing: {i}/{total_blocks} blocks", end='\r')
    print(f"\n✅ Memory fully released. Freed: {allocated_mb:.2f} MiB")

if __name__ == "__main__":
    # Check if running on Linux
    if not sys.platform.startswith('linux'):
        print("This script is designed for Linux systems only!")
        sys.exit(1)
        
    # Critical warning with simple y/n confirmation
    print("\n" + "=" * 50)
    print("⚠️  WARNING: This will AGGRESSIVELY consume ALL RAM!")
    print("⚠️  System WILL become unresponsive. Data loss possible!")
    print("⚠️  Only run on test systems with no important processes.")
    print("=" * 50)
    
    response = input("\nDo you want to continue? (y/n): ").strip().lower()
    if response not in ['y', 'yes']:
        print("Operation cancelled")
        sys.exit(1)

    consume_memory()
