#include <stdio.h>      // For printf() and perror()
#include <stdlib.h>     // For exit()
#include <fcntl.h>      // For open() and file flags (O_RDONLY, O_WRONLY, etc.)
#include <unistd.h>     // For read(), write(), and close()
#include <sys/stat.h>   // For file mode constants (S_IRUSR, etc.)
#include <sys/types.h>  // For ssize_t

// Define a buffer size for reading chunks of data
#define BUFFER_SIZE 4096

int main() {
    int source_fd;      // File descriptor for the source file
    int dest_fd;        // File descriptor for the destination file
    ssize_t bytes_read;   // Number of bytes read from source
    ssize_t bytes_written; // Number of bytes written to destination
    char buffer[BUFFER_SIZE]; // Temporary storage for data

    // --- 1. Open the source file ---
    source_fd = open("result.txt", O_RDONLY);
    
    // Check for errors opening the source file
    if (source_fd == -1) {
        perror("Error opening source file (result.txt)");
        exit(EXIT_FAILURE); // Exit with a failure code
    }

    // --- 2. Open/Create the destination file ---
    dest_fd = open("copyresult.txt", O_WRONLY | O_CREAT | O_TRUNC, 0644);

    // Check for errors opening/creating the destination file
    if (dest_fd == -1) {
        perror("Error opening/creating destination file (copyresult.txt)");
        close(source_fd); // Clean up by closing the already-open source file
        exit(EXIT_FAILURE);
    }

    // --- 3. Read from source and write to destination ---
    printf("Copying 'result.txt' to 'copyresult.txt'...\n");

    // Loop as long as read() returns a positive number (meaning bytes were read)
    while ((bytes_read = read(source_fd, buffer, BUFFER_SIZE)) > 0) {
        
        // Write the exact number of bytes that were just read
        bytes_written = write(dest_fd, buffer, bytes_read);

        // Check for write errors
        // This also catches "partial writes" where not all bytes were written
        if (bytes_written != bytes_read) {
            perror("Error writing to destination file");
            close(source_fd);
        // This also catches "partial writes" where not all bytes were written
            close(dest_fd);
            exit(EXIT_FAILURE);
        }
    }

    // After the loop, check if read() failed
    if (bytes_read == -1) {
        perror("Error reading from source file");
        close(source_fd);
        close(dest_fd);
        exit(EXIT_FAILURE);
    }

    // --- 4. Close both files ---
    // It's good practice to check for close errors, though they are rare.
    if (close(source_fd) == -1) {
        perror("Error closing source file");
        // Continue to close dest_fd, but still report failure
        close(dest_fd); 
        exit(EXIT_FAILURE);
    }

    if (close(dest_fd) == -1) {
        perror("Error closing destination file");
        exit(EXIT_FAILURE);
    }

    // If we get here, everything was successful
    printf("Successfully copied 'result.txt' to 'copyresult.txt'.\n");
    return EXIT_SUCCESS; // Exit with a success code
}
