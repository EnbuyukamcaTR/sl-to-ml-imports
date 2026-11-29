
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdbool.h>
#include <time.h>
#include <stdint.h>
#ifdef _WIN32
#include <windows.h>
#else
#include <sys/types.h>
#endif

#define DEFAULT_BRUTEFORCE_CHARSET "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

char *alphabetical_bruteforce(
    const char *target,
    bool print_attempts,
    size_t length,
    const char *charset
) {
    size_t charset_len = strlen(charset);

    if (charset_len == 0 || length == 0) {
        return NULL;
    }

    char *current = malloc(length + 1);

    if (current == NULL) {
        perror("Memory allocation failed");
        exit(EXIT_FAILURE);
    }

    // Initialize the first combination.
    for (size_t i = 0; i < length; i++) {
        current[i] = charset[0];
    }
    current[length] = '\0';

    while (true) {

        while (true) {

            if (print_attempts) {
                printf("Trying: %s\n", current);
            }

            if (strcmp(current, target) == 0) {
                printf("Found!\n");
                return current;
            }

            // Generate the next combination.
            size_t position = length;

            while (position > 0) {
                position--;

                size_t index = 0;

                while (index < charset_len &&
                       charset[index] != current[position]) {
                    index++;
                }

                if (index + 1 < charset_len) {
                    current[position] = charset[index + 1];
                    break;
                }

                current[position] = charset[0];
            }

            // All combinations for this length exhausted.
            if (position == 0 &&
                current[0] == charset[0]) {
                break;
            }
        }

        if (print_attempts) {
            length++;
            printf("Length increased to: %zu\n", length);
        } else {
            printf("Length increased to: %zu\n", length);
            length++;
        }

        char *new_current = realloc(current, length + 1);

        if (new_current == NULL) {
            free(current);
            perror("Memory allocation failed");
            exit(EXIT_FAILURE);
        }

        current = new_current;

        for (size_t i = 0; i < length; i++) {
            current[i] = charset[0];
        }

        current[length] = '\0';
    }
}

int main(void) {

    char target_input[4096];
    char *target = target_input;

    char *answer = NULL;

    bool print_attempts = false;
    size_t length = 1;

    const char *charset = DEFAULT_BRUTEFORCE_CHARSET;

    printf("Enter target word: ");

    if (fgets(target_input, sizeof(target_input), stdin) == NULL) {
        return EXIT_FAILURE;
    }

    target[strcspn(target, "\n")] = '\0';

    char input[32];

    while (true) {
        printf("Print attempts? (True/False, case sensitive): ");

        if (fgets(input, sizeof(input), stdin) == NULL) {
            return EXIT_FAILURE;
        }

        input[strcspn(input, "\n")] = '\0';

        if (strcmp(input, "True") == 0) {
            print_attempts = true;
            break;
        }

        if (strcmp(input, "False") == 0) {
            print_attempts = false;
            break;
        }
    }

#ifdef _WIN32
    LARGE_INTEGER frequency, start, end;
    QueryPerformanceFrequency(&frequency);
    QueryPerformanceCounter(&start);
#else
    struct timespec start, end;
    clock_gettime(CLOCK_MONOTONIC, &start);
#endif

    answer = alphabetical_bruteforce(
        target,
        print_attempts,
        length,
        charset
    );

#ifdef _WIN32
    QueryPerformanceCounter(&end);
    double elapsed = (double)(end.QuadPart - start.QuadPart) /
                     (double)frequency.QuadPart;
#else
    clock_gettime(CLOCK_MONOTONIC, &end);

    double elapsed =
        (end.tv_sec - start.tv_sec) +
        (end.tv_nsec - start.tv_nsec) / 1000000000.0;
#endif

    printf("Time elapsed: %ld (%f)\n",
           (long)elapsed, elapsed);

    free(answer);

    printf("Press Enter to exit...");
    getchar();

    return 0;
}