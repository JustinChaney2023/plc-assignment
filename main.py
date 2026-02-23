# Theory Assignment

import re
from typing import Set, Dict, List, Tuple, Optional


# ==================== Q1: REGULAR EXPRESSION RECOGNITION ====================

def validate_regex_a_star_b_plus(s: str) -> bool:
    """
    Validate against: a*b+
    - Zero or more 'a's followed by one or more 'b's
    """
    pattern = r'^a*b+$'
    return bool(re.match(pattern, s))


def validate_regex_a_ab_star_b(s: str) -> bool:
    """
    Validate against: a(ab)*b
    - Starts with 'a', followed by zero or more 'ab', ends with 'b'
    """
    pattern = r'^a(ab)*b$'
    return bool(re.match(pattern, s))


def validate_regex_a_or_ba_star_1_star(s: str) -> bool:
    """
    Validate against: (a+ba)*1*
    - Zero or more repetitions of 'a' or 'ba', followed by zero or more '1's
    """
    pattern = r'^(a|ba)*1*$'
    return bool(re.match(pattern, s))


def run_q1():
    """Run Question 1: Regular Expression Recognition"""
    print("=" * 60)
    print("Q1: REGULAR EXPRESSION RECOGNITION")
    print("=" * 60)
    print("\nPatterns to check:")
    print("  1. a*b+       (zero or more 'a's followed by one or more 'b's)")
    print("  2. a(ab)*b    (starts with 'a', zero or more 'ab', ends with 'b')")
    print("  3. (a+ba)*1*  (zero or more ('a' or 'ba'), followed by zero or more '1's)")
    print()
    
    user_input = input("Enter a string to validate: ").strip()
    
    print("\n" + "-" * 40)
    print(f"Results for string: '{user_input}'")
    print("-" * 40)
    
    result1 = validate_regex_a_star_b_plus(user_input)
    result2 = validate_regex_a_ab_star_b(user_input)
    result3 = validate_regex_a_or_ba_star_1_star(user_input)
    
    print(f"Pattern a*b+       : {'[OK] MATCH' if result1 else '[X] NO MATCH'}")
    print(f"Pattern a(ab)*b    : {'[OK] MATCH' if result2 else '[X] NO MATCH'}")
    print(f"Pattern (a+ba)*1*  : {'[OK] MATCH' if result3 else '[X] NO MATCH'}")
    print()


# ==================== Q2: DFA IMPLEMENTATION ====================

class DFA:
    """Deterministic Finite Automaton implementation"""
    
    def __init__(self):
        self.alphabet: Set[str] = set()
        self.states: Set[str] = set()
        self.initial_state: Optional[str] = None
        self.final_states: Set[str] = set()
        self.transitions: Dict[Tuple[str, str], str] = {}  # (state, symbol) -> next_state
        self.transition_table: Dict[str, Dict[str, str]] = {}  # state -> {symbol: next_state}
    
    def get_user_input(self):
        """Get DFA configuration from user"""
        print("\n" + "=" * 60)
        print("DFA CONFIGURATION INPUT")
        print("=" * 60)
        
        # Get alphabet set (limited to 'a', 'b' or '0', '1')
        print("\n1. ALPHABET SET (SIGMA)")
        print("   Choose alphabet:")
        print("   1. {a, b}")
        print("   2. {0, 1}")
        choice = input("   Select (1/2): ").strip()
        
        if choice == "1":
            self.alphabet = {"a", "b"}
        elif choice == "2":
            self.alphabet = {"0", "1"}
        else:
            print("   Invalid choice, defaulting to {a, b}")
            self.alphabet = {"a", "b"}
        
        print(f"   Selected alphabet: {self.alphabet}")
        
        # Get number of states
        print("\n2. STATES")
        while True:
            try:
                num_states = int(input("   Enter number of states: ").strip())
                if num_states > 0:
                    break
                print("   Number of states must be positive!")
            except ValueError:
                print("   Please enter a valid integer!")
        
        # Name the states
        print("   Choose naming convention:")
        print("   1. q0, q1, q2, ...")
        print("   2. A, B, C, ...")
        print("   3. 0, 1, 2, ...")
        name_choice = input("   Select (1/2/3): ").strip()
        
        if name_choice == "2":
            self.states = {chr(65 + i) for i in range(num_states)}
        elif name_choice == "3":
            self.states = {str(i) for i in range(num_states)}
        else:
            self.states = {f"q{i}" for i in range(num_states)}
        
        print(f"   States: {sorted(self.states)}")
        
        # Get initial state
        print("\n3. INITIAL STATE")
        while True:
            initial = input(f"   Enter initial state {sorted(self.states)}: ").strip()
            if initial in self.states:
                self.initial_state = initial
                break
            print(f"   Invalid state! Must be one of {sorted(self.states)}")
        
        # Get final states
        print("\n4. FINAL STATE(S)")
        print("   Enter final states separated by spaces")
        while True:
            finals = input(f"   Enter final states from {sorted(self.states)}: ").strip().split()
            valid = all(f in self.states for f in finals)
            if valid and finals:
                self.final_states = set(finals)
                break
            print(f"   Invalid! All states must be from {sorted(self.states)}")
        
        # Get transition table
        print("\n5. TRANSITION TABLE")
        print("   For each state and symbol, enter the next state")
        print("   (Press Enter to leave blank for no transition)")
        
        for state in sorted(self.states):
            self.transition_table[state] = {}
            print(f"\n   State {state}:")
            for symbol in sorted(self.alphabet):
                while True:
                    next_state = input(f"      delta({state}, {symbol}) = ").strip()
                    if next_state == "":
                        # No transition defined
                        break
                    if next_state in self.states:
                        self.transition_table[state][symbol] = next_state
                        self.transitions[(state, symbol)] = next_state
                        break
                    print(f"      Invalid state! Must be one of {sorted(self.states)}")
    
    def validate(self) -> Tuple[bool, str]:
        """
        Validate the DFA configuration
        Returns: (is_valid, message)
        """
        # Check required components are set
        if not self.alphabet:
            return False, "Alphabet set is empty"
        
        if not self.states:
            return False, "States set is empty"
        
        if self.initial_state is None:
            return False, "Initial state not defined"
        
        if self.initial_state not in self.states:
            return False, f"Initial state '{self.initial_state}' not in states"
        
        if not self.final_states.issubset(self.states):
            invalid = self.final_states - self.states
            return False, f"Final states {invalid} not in states"
        
        # Check transition function is total (complete DFA)
        # Every state must have exactly one transition for each symbol
        for state in self.states:
            if state not in self.transition_table:
                return False, f"State '{state}' has no transitions defined"
            
            for symbol in self.alphabet:
                if symbol not in self.transition_table[state]:
                    return False, f"Transition delta({state}, {symbol}) is not defined"
                
                next_state = self.transition_table[state][symbol]
                if next_state not in self.states:
                    return False, f"Transition delta({state}, {symbol}) = '{next_state}' is not a valid state"
        
        # Check for invalid symbols in transitions
        for state, transitions in self.transition_table.items():
            for symbol in transitions.keys():
                if symbol not in self.alphabet:
                    return False, f"Invalid symbol '{symbol}' in transition from state '{state}'"
        
        return True, "Valid DFA"
    
    def process_string(self, input_string: str) -> Tuple[bool, List[str], str]:
        """
        Process a string through the DFA
        Returns: (is_accepted, path, message)
        """
        # Validate input string uses only alphabet symbols
        for char in input_string:
            if char not in self.alphabet:
                return False, [], f"Invalid character '{char}' in input string"
        
        current_state = self.initial_state
        path = [current_state]
        
        for char in input_string:
            if (current_state, char) not in self.transitions:
                return False, path, f"No transition defined for delta({current_state}, {char})"
            current_state = self.transitions[(current_state, char)]
            path.append(current_state)
        
        is_accepted = current_state in self.final_states
        return is_accepted, path, "Processing complete"
    
    def display_transition_table(self):
        """Display the transition table in a formatted way"""
        print("\n" + "-" * 50)
        print("TRANSITION TABLE")
        print("-" * 50)
        
        # Header
        header = "State  |"
        for symbol in sorted(self.alphabet):
            header += f"  {symbol}  |"
        print(header)
        print("-" * len(header))
        
        # Rows
        for state in sorted(self.states):
            row = f"  {state}   |"
            for symbol in sorted(self.alphabet):
                next_state = self.transition_table.get(state, {}).get(symbol, "-")
                row += f" {next_state}  |"
            print(row)
        
        print("-" * 50)
        print(f"Initial State: {self.initial_state}")
        print(f"Final States:  {sorted(self.final_states)}")
        print("-" * 50)
    
    def draw_dfa_ascii(self):
        """Draw a simple ASCII representation of the DFA"""
        print("\n" + "=" * 60)
        print("DFA ASCII REPRESENTATION")
        print("=" * 60)
        
        print("\nStates:")
        for state in sorted(self.states):
            marker = ""
            if state == self.initial_state:
                marker += " (INITIAL)"
            if state in self.final_states:
                marker += " [FINAL]"
            print(f"  [{state}]{marker}")
        
        print("\nTransitions:")
        for (state, symbol), next_state in sorted(self.transitions.items()):
            print(f"  delta({state}, {symbol}) -> {next_state}")
        
        print("\n" + "-" * 40)
        print("State Diagram (simplified):")
        print("-" * 40)
        
        # Group transitions for cleaner output
        for state in sorted(self.states):
            outgoing = {}
            for symbol in sorted(self.alphabet):
                if symbol in self.transition_table.get(state, {}):
                    next_s = self.transition_table[state][symbol]
                    if next_s not in outgoing:
                        outgoing[next_s] = []
                    outgoing[next_s].append(symbol)
            
            for next_state, symbols in sorted(outgoing.items()):
                sym_str = ",".join(symbols)
                if state == next_state:
                    print(f"  {state} --[{sym_str}]--> {next_state}  (self-loop)")
                else:
                    print(f"  {state} --[{sym_str}]--> {next_state}")


def run_q2():
    """Run Question 2: DFA Implementation"""
    print("=" * 60)
    print("Q2: DFA IMPLEMENTATION")
    print("=" * 60)
    
    dfa = DFA()
    dfa.get_user_input()
    
    # Validate the DFA
    print("\n" + "=" * 60)
    print("DFA VALIDATION")
    print("=" * 60)
    
    is_valid, message = dfa.validate()
    
    if not is_valid:
        print(f"\n[X] INVALID DFA: {message}")
        print("The given data can't be used to create a DFA")
        return
    
    print(f"\n[OK] VALID DFA: {message}")
    
    # Display transition table
    dfa.display_transition_table()
    
    # Draw ASCII representation
    dfa.draw_dfa_ascii()
    
    # String acceptance testing
    print("\n" + "=" * 60)
    print("STRING ACCEPTANCE TESTING")
    print("=" * 60)
    print(f"Alphabet: {sorted(dfa.alphabet)}")
    print("Enter strings to test (or 'quit' to exit, 'menu' to return):")
    
    while True:
        test_string = input("\nEnter string: ").strip()
        
        if test_string.lower() == 'quit':
            break
        
        if test_string.lower() == 'menu':
            return
        
        is_accepted, path, msg = dfa.process_string(test_string)
        
        print(f"  Path: {' -> '.join(path)}")
        if is_accepted:
            print(f"  Result: [ACCEPTED]")
        else:
            if "Invalid" in msg:
                print(f"  Result: [NOT ACCEPTED] - {msg}")
            else:
                print(f"  Result: [NOT ACCEPTED]")


# ==================== BONUS: GUI IMPLEMENTATION ====================

def run_bonus_gui():
    """
    Bonus: GUI Implementation using tkinter
    Draws transition table and DFA visualization
    """
    try:
        import tkinter as tk
        from tkinter import ttk, messagebox
        import tkinter.font as tkfont
    except ImportError:
        print("\n[ERROR] tkinter not available. Cannot run GUI.")
        print("   Install tkinter or use the CLI version.")
        return
    
    class DFA_GUI:
        def __init__(self, root):
            self.root = root
            self.root.title("DFA Simulator - GUI")
            self.root.geometry("900x700")
            
            self.dfa = DFA()
            self.dfa_created = False
            
            self.setup_ui()
        
        def setup_ui(self):
            # Title
            title = tk.Label(self.root, text="DFA Simulator", font=("Arial", 20, "bold"))
            title.pack(pady=10)
            
            # Notebook for tabs
            notebook = ttk.Notebook(self.root)
            notebook.pack(fill='both', expand=True, padx=10, pady=10)
            
            # Tab 1: DFA Setup
            setup_frame = ttk.Frame(notebook)
            notebook.add(setup_frame, text="DFA Setup")
            self.setup_dfa_tab(setup_frame)
            
            # Tab 2: Transition Table
            self.table_frame = ttk.Frame(notebook)
            notebook.add(self.table_frame, text="Transition Table")
            
            # Tab 3: DFA Diagram
            self.diagram_frame = ttk.Frame(notebook)
            notebook.add(self.diagram_frame, text="DFA Diagram")
            
            # Tab 4: Test Strings
            test_frame = ttk.Frame(notebook)
            notebook.add(test_frame, text="Test Strings")
            self.setup_test_tab(test_frame)
        
        def setup_dfa_tab(self, frame):
            # Scrollable frame
            canvas = tk.Canvas(frame)
            scrollbar = ttk.Scrollbar(frame, orient="vertical", command=canvas.yview)
            scroll_frame = ttk.Frame(canvas)
            
            scroll_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
            canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
            canvas.configure(yscrollcommand=scrollbar.set)
            
            canvas.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")
            
            # Alphabet
            ttk.Label(scroll_frame, text="Alphabet:", font=("Arial", 12, "bold")).pack(anchor="w", pady=(10, 0))
            self.alphabet_var = tk.StringVar(value="a,b")
            ttk.Entry(scroll_frame, textvariable=self.alphabet_var, width=20).pack(anchor="w")
            
            # States
            ttk.Label(scroll_frame, text="States (comma-separated):", font=("Arial", 12, "bold")).pack(anchor="w", pady=(10, 0))
            self.states_var = tk.StringVar(value="q0,q1,q2")
            ttk.Entry(scroll_frame, textvariable=self.states_var, width=40).pack(anchor="w")
            
            # Initial State
            ttk.Label(scroll_frame, text="Initial State:", font=("Arial", 12, "bold")).pack(anchor="w", pady=(10, 0))
            self.initial_var = tk.StringVar(value="q0")
            ttk.Entry(scroll_frame, textvariable=self.initial_var, width=20).pack(anchor="w")
            
            # Final States
            ttk.Label(scroll_frame, text="Final States (comma-separated):", font=("Arial", 12, "bold")).pack(anchor="w", pady=(10, 0))
            self.final_var = tk.StringVar(value="q2")
            ttk.Entry(scroll_frame, textvariable=self.final_var, width=40).pack(anchor="w")
            
            # Transition Table Input
            ttk.Label(scroll_frame, text="Transition Table:", font=("Arial", 12, "bold")).pack(anchor="w", pady=(15, 5))
            
            self.transitions_frame = ttk.Frame(scroll_frame)
            self.transitions_frame.pack(anchor="w", fill="x")
            
            ttk.Button(scroll_frame, text="Update Transitions Table", command=self.update_transitions_ui).pack(pady=10)
            
            self.transition_entries = {}
            self.update_transitions_ui()
            
            # Create DFA Button
            ttk.Button(scroll_frame, text="Create DFA", command=self.create_dfa_from_gui).pack(pady=20)
        
        def update_transitions_ui(self):
            # Clear existing
            for widget in self.transitions_frame.winfo_children():
                widget.destroy()
            self.transition_entries = {}
            
            states = [s.strip() for s in self.states_var.get().split(",") if s.strip()]
            alphabet = [a.strip() for a in self.alphabet_var.get().split(",") if a.strip()]
            
            # Header
            ttk.Label(self.transitions_frame, text="State", width=10).grid(row=0, column=0, padx=5)
            for i, sym in enumerate(alphabet):
                ttk.Label(self.transitions_frame, text=f"Symbol '{sym}'", width=12).grid(row=0, column=i+1, padx=5)
            
            # Rows
            for row, state in enumerate(states, 1):
                ttk.Label(self.transitions_frame, text=state, width=10).grid(row=row, column=0, padx=5)
                self.transition_entries[state] = {}
                for i, sym in enumerate(alphabet):
                    var = tk.StringVar()
                    ttk.Entry(self.transitions_frame, textvariable=var, width=12).grid(row=row, column=i+1, padx=5)
                    self.transition_entries[state][sym] = var
        
        def create_dfa_from_gui(self):
            try:
                # Parse inputs
                alphabet = set(a.strip() for a in self.alphabet_var.get().split(",") if a.strip())
                states = set(s.strip() for s in self.states_var.get().split(",") if s.strip())
                initial = self.initial_var.get().strip()
                finals = set(f.strip() for f in self.final_var.get().split(",") if f.strip())
                
                # Build transitions
                transitions = {}
                transition_table = {}
                
                for state in states:
                    transition_table[state] = {}
                    for sym in alphabet:
                        if state in self.transition_entries and sym in self.transition_entries[state]:
                            next_state = self.transition_entries[state][sym].get().strip()
                            if next_state:
                                transitions[(state, sym)] = next_state
                                transition_table[state][sym] = next_state
                
                # Set DFA
                self.dfa.alphabet = alphabet
                self.dfa.states = states
                self.dfa.initial_state = initial
                self.dfa.final_states = finals
                self.dfa.transitions = transitions
                self.dfa.transition_table = transition_table
                
                # Validate
                is_valid, msg = self.dfa.validate()
                
                if is_valid:
                    self.dfa_created = True
                    messagebox.showinfo("Success", f"DFA created successfully!\n\n{msg}")
                    self.update_table_view()
                    self.update_diagram_view()
                else:
                    messagebox.showerror("Invalid DFA", f"DFA validation failed:\n{msg}")
                    
            except Exception as e:
                messagebox.showerror("Error", f"Error creating DFA: {str(e)}")
        
        def update_table_view(self):
            for widget in self.table_frame.winfo_children():
                widget.destroy()
            
            ttk.Label(self.table_frame, text="Transition Table", font=("Arial", 16, "bold")).pack(pady=10)
            
            # Create treeview
            columns = ["State"] + sorted(self.dfa.alphabet)
            tree = ttk.Treeview(self.table_frame, columns=columns, show="headings", height=10)
            
            for col in columns:
                tree.heading(col, text=col)
                tree.column(col, width=100, anchor="center")
            
            for state in sorted(self.dfa.states):
                row = [state]
                for sym in sorted(self.dfa.alphabet):
                    val = self.dfa.transition_table.get(state, {}).get(sym, "-")
                    row.append(val)
                
                # Highlight final states
                if state in self.dfa.final_states:
                    tree.insert("", "end", values=row, tags=("final",))
                else:
                    tree.insert("", "end", values=row)
            
            tree.tag_configure("final", background="#90EE90")
            tree.pack(pady=10)
            
            info = f"Initial State: {self.dfa.initial_state}"
            ttk.Label(self.table_frame, text=info, font=("Arial", 12)).pack(pady=5)
            
            info2 = f"Final States: {sorted(self.dfa.final_states)}"
            ttk.Label(self.table_frame, text=info2, font=("Arial", 12)).pack(pady=5)
        
        def update_diagram_view(self):
            for widget in self.diagram_frame.winfo_children():
                widget.destroy()
            
            ttk.Label(self.diagram_frame, text="DFA State Diagram", font=("Arial", 16, "bold")).pack(pady=10)
            
            canvas = tk.Canvas(self.diagram_frame, bg="white", width=800, height=500)
            canvas.pack(fill="both", expand=True, padx=10, pady=10)
            
            # Calculate positions for states in a circle
            import math
            states_list = sorted(self.dfa.states)
            n = len(states_list)
            center_x, center_y = 400, 250
            radius = 150
            
            positions = {}
            for i, state in enumerate(states_list):
                angle = 2 * math.pi * i / n - math.pi / 2
                x = center_x + radius * math.cos(angle)
                y = center_y + radius * math.sin(angle)
                positions[state] = (x, y)
            
            # Draw transitions
            drawn = set()
            for (state, symbol), next_state in self.dfa.transitions.items():
                if state != next_state:
                    x1, y1 = positions[state]
                    x2, y2 = positions[next_state]
                    
                    # Draw arrow
                    self.draw_arrow(canvas, x1, y1, x2, y2, symbol)
                else:
                    # Self-loop
                    x, y = positions[state]
                    self.draw_self_loop(canvas, x, y, symbol)
            
            # Draw states
            for state, (x, y) in positions.items():
                # Outer circle
                color = "lightgreen" if state in self.dfa.final_states else "lightblue"
                if state == self.dfa.initial_state:
                    # Double circle for initial
                    canvas.create_oval(x-32, y-32, x+32, y+32, fill="white", outline="black", width=2)
                
                canvas.create_oval(x-25, y-25, x+25, y+25, fill=color, outline="black", width=2)
                canvas.create_text(x, y, text=state, font=("Arial", 14, "bold"))
                
                if state == self.dfa.initial_state:
                    # Draw initial arrow
                    canvas.create_line(x-60, y, x-32, y, arrow=tk.LAST, width=2)
                    canvas.create_text(x-50, y-10, text="start", font=("Arial", 10))
        
        def draw_arrow(self, canvas, x1, y1, x2, y2, label):
            import math
            # Offset start and end to not overlap with circles
            angle = math.atan2(y2 - y1, x2 - x1)
            offset = 30
            
            sx = x1 + offset * math.cos(angle)
            sy = y1 + offset * math.sin(angle)
            ex = x2 - offset * math.cos(angle)
            ey = y2 - offset * math.sin(angle)
            
            canvas.create_line(sx, sy, ex, ey, arrow=tk.LAST, width=2)
            
            # Label
            mid_x = (sx + ex) / 2
            mid_y = (sy + ey) / 2
            canvas.create_text(mid_x, mid_y - 10, text=label, font=("Arial", 10, "bold"), fill="red")
        
        def draw_self_loop(self, canvas, x, y, label):
            import math
            canvas.create_arc(x-15, y-45, x+15, y-15, start=0, extent=180, style="arc", width=2)
            canvas.create_line(x+14, y-30, x+20, y-35, width=2)
            canvas.create_line(x+14, y-30, x+18, y-22, width=2)
            canvas.create_text(x, y-55, text=label, font=("Arial", 10, "bold"), fill="red")
        
        def setup_test_tab(self, frame):
            ttk.Label(frame, text="Test String Acceptance", font=("Arial", 16, "bold")).pack(pady=10)
            
            input_frame = ttk.Frame(frame)
            input_frame.pack(pady=10)
            
            ttk.Label(input_frame, text="Enter string:").pack(side=tk.LEFT, padx=5)
            self.test_var = tk.StringVar()
            ttk.Entry(input_frame, textvariable=self.test_var, width=30).pack(side=tk.LEFT, padx=5)
            ttk.Button(input_frame, text="Test", command=self.test_string).pack(side=tk.LEFT, padx=5)
            
            self.result_label = ttk.Label(frame, text="", font=("Arial", 14))
            self.result_label.pack(pady=20)
            
            self.path_label = ttk.Label(frame, text="", font=("Arial", 12))
            self.path_label.pack(pady=10)
        
        def test_string(self):
            if not self.dfa_created:
                messagebox.showwarning("No DFA", "Please create a DFA first!")
                return
            
            test_str = self.test_var.get()
            is_accepted, path, msg = self.dfa.process_string(test_str)
            
            if is_accepted:
                self.result_label.config(text="[ACCEPTED]", foreground="green")
            else:
                self.result_label.config(text="[NOT ACCEPTED]", foreground="red")
            
            self.path_label.config(text=f"Path: {' -> '.join(path)}")
    
    root = tk.Tk()
    app = DFA_GUI(root)
    root.mainloop()


# ==================== MAIN MENU ====================

def print_menu():
    """Print main menu"""
    print("\n" + "=" * 60)
    print("AUTOMATA THEORY ASSIGNMENT")
    print("=" * 60)
    print("1. Q1: Regular Expression Recognition")
    print("2. Q2: DFA Implementation")
    print("3. Bonus: DFA with GUI (requires tkinter)")
    print("4. Run All Examples")
    print("5. Exit")
    print("=" * 60)


def run_examples():
    """Run example demonstrations"""
    print("\n" + "=" * 60)
    print("EXAMPLE DEMONSTRATIONS")
    print("=" * 60)
    
    # Q1 Examples
    print("\n--- Q1: Regex Examples ---")
    test_strings = ["", "a", "b", "ab", "aaabbb", "aab", "aba", "ba", "a1", "ba1", "aba1"]
    
    print(f"\n{'String':<12} {'a*b+':<8} {'a(ab)*b':<10} {'(a+ba)*1*':<12}")
    print("-" * 45)
    for s in test_strings:
        s_display = s if s else "(empty)"
        r1 = "[OK]" if validate_regex_a_star_b_plus(s) else "[X]"
        r2 = "[OK]" if validate_regex_a_ab_star_b(s) else "[X]"
        r3 = "[OK]" if validate_regex_a_or_ba_star_1_star(s) else "[X]"
        print(f"{s_display:<12} {r1:<8} {r2:<10} {r3:<12}")
    
    # Q2 Example DFA - accepts strings ending with 'b'
    print("\n--- Q2: Example DFA (accepts strings ending with 'b') ---")
    dfa = DFA()
    dfa.alphabet = {"a", "b"}
    dfa.states = {"q0", "q1"}
    dfa.initial_state = "q0"
    dfa.final_states = {"q1"}
    dfa.transition_table = {
        "q0": {"a": "q0", "b": "q1"},
        "q1": {"a": "q0", "b": "q1"}
    }
    dfa.transitions = {
        ("q0", "a"): "q0", ("q0", "b"): "q1",
        ("q1", "a"): "q0", ("q1", "b"): "q1"
    }
    
    is_valid, msg = dfa.validate()
    print(f"Validation: {msg}")
    
    dfa.display_transition_table()
    dfa.draw_dfa_ascii()
    
    test_strings = ["", "a", "b", "ab", "ba", "abb", "aba", "abab", "aaab"]
    print("\n--- Testing Strings ---")
    for s in test_strings:
        is_accepted, path, _ = dfa.process_string(s)
        s_display = s if s else "(empty)"
        result = "ACCEPTED" if is_accepted else "NOT ACCEPTED"
        print(f"'{s_display}' -> {result} (path: {' -> '.join(path)})")


def main():
    """Main program entry point"""
    while True:
        print_menu()
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == "1":
            run_q1()
        elif choice == "2":
            run_q2()
        elif choice == "3":
            run_bonus_gui()
        elif choice == "4":
            run_examples()
        elif choice == "5":
            print("\nGoodbye!")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
