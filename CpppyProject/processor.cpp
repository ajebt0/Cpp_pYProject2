// Обработчик заданий на C++.
// Читает tasks.txt, вычисляет каждую строку и дописывает ответы в answers.txt.

#include <iostream>
#include <fstream>
#include <string>
#include <sstream>
#include <cmath>
#include <iomanip>

bool calculate(const std::string& line, double& result) {
    std::istringstream input(line);
    double a, b;
    char op;

    if (!(input >> a >> op >> b)) {
        return false;
    }

    switch (op) {
        case '+': result = a + b; return true;
        case '-': result = a - b; return true;
        case '*': result = a * b; return true;
        case '/':
            if (b == 0) return false;
            result = a / b;
            return true;
        case '^': // Возведение в степень
            result = std::pow(a, b);
            return true;
        default: return false;
    }
}

int main() {
    std::ifstream tasks("tasks.txt");
    if (!tasks.is_open()) {
        std::cerr << "Не удалось открыть tasks.txt. Сначала запустите postavshchik.py\n";
        return 1;
    }

    std::ofstream answers("answers.txt", std::ios::app);
    if (!answers.is_open()) {
        std::cerr << "Не удалось открыть answers.txt\n";
        return 1;
    }

    std::string line;
    int count = 0;

    while (std::getline(tasks, line)) {
        if (line.empty()) continue;

        double result = 0;
        answers << line << " = ";

        if (calculate(line, result)) {
            answers << std::setprecision(12) << result << "\n";
        } else {
            answers << "ОШИБКА: неверное выражение\n";
        }
        ++count;
    }

    std::cout << "Обработано заданий: " << count << "\n";
    std::cout << "Ответы добавлены в answers.txt\n";
    return 0;
}
