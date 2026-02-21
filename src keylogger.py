import curses
import datetime

LOG_FILE = "keystrokes.log"

def main(stdscr):
    curses.echo()
    stdscr.clear()
    stdscr.addstr("Keystroke Capture Demo (Press ESC to exit)\n")
    stdscr.addstr("Keys pressed here will be logged locally.\n\n")

    with open(LOG_FILE, "a") as f:
        f.write(f"\n--- Session started: {datetime.datetime.now()} ---\n")

        while True:
            key = stdscr.getch()

            # ESC key to exit
            if key == 27:
                stdscr.addstr("\nExiting...\n")
                break

            try:
                char = chr(key)
            except:
                char = f"[{key}]"

            f.write(char)
            f.flush()

            stdscr.addstr(char)

if __name__ == "__main__":
    curses.wrapper(main)