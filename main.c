#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

int main() {
    // only expecting this to be run in linux -- Windows doesn't need this?
    chdir("../");
    system("python3 convert.py");

    return 0;
}