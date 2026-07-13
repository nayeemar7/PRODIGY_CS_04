print("Type your text below.")
print("Type 'exit' to stop the program.\n")

log_file = open("typing_log.txt", "a")

while True:
    text = input("Enter text: ")

    if text.lower() == "exit":
        print("\nProgram stopped.")
        break

    log_file.write(text + "\n")
    print("Saved!\n")

log_file.close()

print("All entered text has been saved to typing_log.txt")