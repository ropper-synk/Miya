from gui import PCControlGUI
import tkinter as tk
import logging
import os

def setup_logging():
    log_file = os.path.join(os.path.dirname(__file__), 'app.log')
    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    logging.info("Application started.")

def main():
    setup_logging()
    
    root = tk.Tk()
    # Apply global styles if any
    app = PCControlGUI(root)
    
    try:
        root.mainloop()
    except KeyboardInterrupt:
        logging.info("Application closed by user.")
    except Exception as e:
        logging.error(f"Critical error: {e}")
        print(f"A critical error occurred. Check app.log for details.")

if __name__ == "__main__":
    main()
