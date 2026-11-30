// Wonde CSV import validator
// Build: g++ -std=c++20 -O2 -Wall -Wextra -pedantic csv_import_validator.cpp -o csv_import_validator
// Run:   ./csv_import_validator learners.csv
// Validates import structure without printing learner values or persisting records.
#include <cctype>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
#include <unordered_map>
#include <algorithm>

static std::vector<std::string> parseCsvRow(const std::string& line) {
    std::vector<std::string> fields;
    std::string field;
    bool quoted = false;
    for (std::size_t i = 0; i < line.size(); ++i) {
        const char ch = line[i];
        if (ch == '"') {
            if (quoted && i + 1 < line.size() && line[i + 1] == '"') {
                field += '"'; ++i;
            } else quoted = !quoted;
        } else if (ch == ',' && !quoted) {
            fields.push_back(field); field.clear();
        } else field += ch;
    }
    fields.push_back(field);
    return fields;
}

static std::string normalize(std::string value) {
    std::transform(value.begin(), value.end(), value.begin(),
        [](unsigned char c) { return static_cast<char>(std::tolower(c)); });
    value.erase(std::remove_if(value.begin(), value.end(),
        [](unsigned char c) { return c == ' ' || c == '-' || c == '_'; }), value.end());
    return value;
}

int main(int argc, char** argv) {
    if (argc != 2) {
        std::cerr << "Usage: csv_import_validator <learners.csv>\n";
        return 2;
    }
    std::ifstream input(argv[1]);
    if (!input) { std::cerr << "Cannot open input file\n"; return 2; }

    std::string line;
    if (!std::getline(input, line)) { std::cerr << "CSV is empty\n"; return 2; }
    const auto headers = parseCsvRow(line);
    std::unordered_map<std::string, std::size_t> columns;
    for (std::size_t i = 0; i < headers.size(); ++i) columns[normalize(headers[i])] = i;

    const std::vector<std::string> required = {"studentid", "firstname", "lastname", "schoolcode"};
    bool schemaOk = true;
    for (const auto& name : required) {
        if (!columns.contains(name)) {
            std::cout << "Missing required column: " << name << '\n';
            schemaOk = false;
        }
    }
    if (!schemaOk) return 1;

    std::size_t rowNumber = 1, validRows = 0, invalidRows = 0;
    while (std::getline(input, line)) {
        ++rowNumber;
        if (line.empty()) continue;
        const auto fields = parseCsvRow(line);
        bool valid = fields.size() == headers.size();
        for (const auto& name : required) {
            const auto index = columns.at(name);
            if (index >= fields.size() || fields[index].find_first_not_of(" \t\r") == std::string::npos)
                valid = false;
        }
        if (valid) ++validRows;
        else { ++invalidRows; std::cout << "Invalid row structure: " << rowNumber << '\n'; }
    }
    std::cout << "Rows checked: " << (validRows + invalidRows)
              << "\nValid rows: " << validRows << "\nInvalid rows: " << invalidRows << '\n';
    return invalidRows == 0 ? 0 : 1;
}
