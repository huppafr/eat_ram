#!/usr/bin/env python3
"""
Script to consume all available RAM on a Linux system
WARNING: This will severely impact system performance and may cause system instability!
"""

import psutil
import sys
import time
import os

def get_available_memory():
    """Get available memory in bytes"""
    try:
        # Use psutil to get available memory
        available = psutil.virtual_memory().available
        return available
    except Exception as e:
        print(f"Error getting memory info: {e}")
        return 0

def consume_memory():
    """Consume memory until system runs out"""
    print("Starting memory consumption...")
    print("Press Ctrl+C to stop")
    
    # Get initial memory info
    initial_memory = psutil.virtual_memory()
    print(f"Initial RAM: {initial_memory.total / (1024**3):.2f} GB")
    print(f"Available RAM: {initial_memory.available / (1024**3):.2f} GB")
    
    # Create list to hold memory references
    memory_blocks = []
    allocated_mb = 0
    
    try:
        while True:
            # Allocate 100MB chunks
            chunk_size = 100 * 1024 * 1024  # 100MB in bytes
            
            # Check available memory before allocation
            available = psutil.virtual_memory().available
            if available < chunk_size:
                print(f"Available memory low: {available / (1024**2):.2f} MB")
                break
                
            # Allocate memory
            try:
                # Create a bytearray of specified size
                block = bytearray(chunk_size)
                memory_blocks.append(block)
                allocated_mb += 100
                
                # Print progress every 100MB
                if allocated_mb % 100 == 0:
                    current_memory = psutil.virtual_memory()
                    print(f"Allocated: {allocated_mb} MB | "
                          f"Available: {current_memory.available / (1024**2):.2f} MB")
                    
            except MemoryError:
                print("Memory allocation failed - system may be running out of memory")
                break
                
    except KeyboardInterrupt:
        print("\nInterrupted by user")
    
    print(f"Total memory consumed: {allocated_mb} MB")
    print("Press Enter to release memory...")
    input()
    
    # Release memory
    memory_blocks.clear()
    print("Memory released")

if __name__ == "__main__":
    # Check if running on Linux
    if not sys.platform.startswith('linux'):
        print("This script is designed for Linux systems only!")
        sys.exit(1)
        
    # Confirm before proceeding
    print("WARNING: This script will consume ALL available RAM!")
    print("This may make your system unresponsive and could cause data loss.")
    response = input("Do you want to continue? (yes/no): ")
    
    if response.lower() in ['yes', 'y']:
        consume_memory()
    else:
        print("Operation cancelled")
