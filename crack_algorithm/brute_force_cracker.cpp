#include <iostream>
#include <string>
#include <chrono>
#include <cstdlib>

int main() {
    const std::string charset = "daburiy";
    
    // Calculate total possible passwords: charset_length^password_length
    const int passwordLength = 5;
    long long totalPasswords = 1;
    for (int i = 0; i < passwordLength; i++) {
        totalPasswords *= charset.length();
    }
    
    auto start = std::chrono::high_resolution_clock::now();
    
    // Start with first character of charset repeated
    std::string current(passwordLength, charset[0]);
    long long attempts = 0;
    
    std::cout << "Starting brute force attack..." << std::endl;
    std::cout << "Charset: " << charset << std::endl;
    std::cout << "Password length: " << passwordLength << std::endl;
    std::cout << "Total possible passwords: " << totalPasswords << std::endl;
    std::cout << "================================================" << std::endl;
    
    while (attempts < totalPasswords) {
        attempts++;
        
        // Print progress every 1000 passwords
        if (attempts % 1000 == 0) {
            std::cout << "Passed " << attempts << " passwords (out of " << totalPasswords << " total)" << std::endl;
        }
        
        // Create a simple input file with the current password
        std::string cmd = "echo '" + current + "' | ../app_to_crack/password_game > temp_output.txt 2>&1";
        int result = system(cmd.c_str());
        
        // Check if the password was correct by looking for "password is:" in output
        cmd = "grep -q 'password is:' temp_output.txt";
        result = system(cmd.c_str());
        
        if (result == 0) {
            // Password found! Extract it from the output
            std::string extractCmd = "grep 'password is:' temp_output.txt | sed 's/password is://'";
            FILE* pipe = popen(extractCmd.c_str(), "r");
            char buffer[128];
            std::string foundPassword;
            if (pipe) {
                while (fgets(buffer, sizeof(buffer), pipe) != NULL) {
                    foundPassword += buffer;
                }
                pclose(pipe);
            }
            
            // Remove newline and trim
            if (!foundPassword.empty() && foundPassword.back() == '\n') {
                foundPassword.pop_back();
            }
            
            auto end = std::chrono::high_resolution_clock::now();
            auto duration = std::chrono::duration_cast<std::chrono::milliseconds>(end - start);
            
            std::cout << "Password found: " << foundPassword << std::endl;
            std::cout << "Attempts: " << attempts << std::endl;
            std::cout << "Time taken: " << (duration.count() / 1000.0) << " seconds" << std::endl;
            
            // Clean up
            system("rm -f temp_output.txt");
            break;
        }
        
        // Generate next password
        for (int i = passwordLength - 1; i >= 0; i--) {
            size_t pos = charset.find(current[i]);
            if (pos == charset.length() - 1) {
                current[i] = charset[0];
            } else {
                current[i] = charset[pos + 1];
                break;
            }
        }
    }
    
    return 0;
}
