#include <iostream>
#include <string>

int main() {
    const std::string SECRET_PASSWORD = "yyyyy";
    std::string userGuess;
    
    std::getline(std::cin, userGuess);
    
    if (userGuess == SECRET_PASSWORD) {
        std::cout << "password is:" << SECRET_PASSWORD << std::endl;
    }
    
    return 0;
}
