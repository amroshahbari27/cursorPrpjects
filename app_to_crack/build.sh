#!/bin/bash

echo "Building Password Guessing Game..."

# Compile the password game
g++ -std=c++11 -O2 -o password_game password_game.cpp

if [ $? -eq 0 ]; then
    echo "Build successful! Executable created: password_game"
    echo "You can now run: ./password_game"
else
    echo "Build failed!"
    exit 1
fi
