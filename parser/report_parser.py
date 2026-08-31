import os
import re
import sqlite3


# Compile Regex Patterns once at the top for performance
GAME_INFO_RE = re.compile(r"Tournament #(?P<tourney_id>\d+), €(?P<entry>\d+[\.,]\d+)\+€(?P<rake>\d+[\.,]\d+)")
HAND_ID_RE = re.compile(r"PokerStars Hand #(?P<hand_id>\d+):")
BOARD_RE = re.compile(r"\*\*\* SUMMARY \*\*\*.*Board \[(?P<board>[^\]]+)\]", re.DOTALL)
TOTAL_POT_RE = re.compile(r"Total pot (?P<pot>\d+)")

def init_db(db_path: str):
    """
    Connects to the SQLite database and creates the necessary tables 
    if they do not already exist.
    """
    # Ensure the database directory exists
    db_dir = os.path.dirname(db_path)
    if db_dir and not os.path.exists(db_dir):
        os.makedirs(db_dir)

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Enable foreign key support in SQLite
    cursor.execute("PRAGMA foreign_keys = ON;")

    # Create Tournaments Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tournaments (
            tournament_id TEXT PRIMARY KEY,
            buy_in REAL,
            rake REAL,
            size INTEGER,
            my_finishing_place INTEGER
        );
    """)

    # Create Hands Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS hands (
            hand_id TEXT PRIMARY KEY,
            tournament_id TEXT,
            board TEXT,
            total_pot INTEGER,
            FOREIGN KEY (tournament_id) REFERENCES tournaments(tournament_id)
        );
    """)

    # Create Player Hand Stats Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS player_hand_stats (
            hand_id TEXT,
            player_name TEXT,
            chips_won INTEGER,
            vpip INTEGER,
            pfr INTEGER,
            saw_showdown INTEGER,
            PRIMARY KEY (hand_id, player_name),
            FOREIGN KEY (hand_id) REFERENCES hands(hand_id)
        );
    """)

    conn.commit()
    conn.close()

def parse_file(file_path: str, db_path: str):
    """
    Parses a single PokerStars raw history file and saves records into the SQLite database.
    """

    init_db(db_path)

    if not os.path.exists(file_path):
        print(f"Error: File {file_path} does not exist.")
        return

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Get the directory path from your db_path string
    db_dir = os.path.dirname(db_path)

    # If the path has a directory and it doesn't exist, create it safely
    if db_dir and not os.path.exists(db_dir):
        os.makedirs(db_dir, exist_ok=True)

    # Now this will never fail with an OperationalError
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Split contents into individual hands
    hands_raw = content.split("\n\n\n") # PokerStars usually separates hands by multiple newlines

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    for hand_text in hands_raw:
        if not hand_text.strip():
            continue
            
        # 1. Parse high level game/hand data
        game_match = GAME_INFO_RE.search(hand_text)
        hand_match = HAND_ID_RE.search(hand_text)
        
        if not game_match or not hand_match:
            continue

        tourney_id = game_match.group("tourney_id")
        entry_fee = float(game_match.group("entry").replace(",", "."))
        rake = float(game_match.group("rake").replace(",", "."))
        hand_id = hand_match.group("hand_id")

        # 2. Extract Board and Total Pot
        board_match = BOARD_RE.search(hand_text)
        board = board_match.group("board").replace(" ", "") if board_match else ""
        
        pot_match = TOTAL_POT_RE.search(hand_text)
        total_pot = int(pot_match.group("pot")) if pot_match else 0

        # 3. Database Upserts (Insert data if it doesn't exist)
        cursor.execute("""
            INSERT OR IGNORE INTO tournaments (tournament_id, buy_in, rake, size)
            VALUES (?, ?, ?, ?)
        """, (tourney_id, entry_fee, rake, 3)) # Defaulting size to 3-max based on your game

        cursor.execute("""
            INSERT OR IGNORE INTO hands (hand_id, tournament_id, board, total_pot)
            VALUES (?, ?, ?, ?)
        """, (hand_id, tourney_id, board, total_pot))

        # 4. Action/Player Extraction (Placeholder for VPIP/PFR Flags)
        # For now, let's parse who is at the table
        seats = re.findall(r"Seat \d+: (.+?) \(\d+ in chips\)", hand_text)
        for player in seats:
            # You will add your action-checking code here using Copilot 
            # to determine individual hand vpip/pfr boolean states.
            vpip, pfr, chips_won, saw_showdown = 0, 0, 0, 0
            
            cursor.execute("""
                INSERT OR IGNORE INTO player_hand_stats (hand_id, player_name, chips_won, vpip, pfr, saw_showdown)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (hand_id, player, chips_won, vpip, pfr, saw_showdown))

    conn.commit()
    conn.close()
    print(f"Successfully processed: {os.path.basename(file_path)}")