import sqlite3


def upgrade_database():
  conn = sqlite3.connect('civicsense.db')
  cursor = conn.cursor()

  # Columns required for AI results
  columns_to_add = [
      ('detected_classes', 'TEXT'),  # YOLO JSON detections
      ('text_vector', 'TEXT'),  # BGE-M3 text embedding JSON list
      ('is_duplicate', 'INTEGER DEFAULT 0'),  # 0 = Original, 1 = Duplicate
      ('parent_complaint_id', 'INTEGER'),  # Primary complaint ID if duplicate
  ]

  for col_name, col_type in columns_to_add:
    try:
      cursor.execute(
          f'ALTER TABLE complaints ADD COLUMN {col_name} {col_type}'
      )
      print(f'[SUCCESS] Added column: {col_name}')
    except sqlite3.OperationalError:
      print(f"[INFO] Column '{col_name}' already exists.")

  conn.commit()
  conn.close()
  print('\nDatabase schema updated successfully!')


if __name__ == '__main__':
  upgrade_database()