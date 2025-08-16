#!/bin/bash

echo "Building Brute Force Password Cracker..."

# Compile the password cracker
g++ -std=c++11 -O2 -o brute_force_cracker brute_force_cracker.cpp -lm

if [ $? -eq 0 ]; then
    echo "Build successful! Executable created: brute_force_cracker"
    echo "You can now run: ./brute_force_cracker"
else
    echo "Build failed!"
    exit 1
fi
