import pandas as pd
import os

# List of files to check
files = ['stores.csv', 'oil.csv', 'transactions.csv', 'holidays_events.csv', 'train.csv', 'test.csv']

for f in files:
    if not os.path.exists(f):
        print(f"File {f} does not exist.")
        continue
        
    print(f'\n' + '='*40)
    print(f'File: {f}')
    print('='*40)
    
    # 1. Preview 5 dòng đầu
    df_preview = pd.read_csv(f, nrows=5)
    print("--- Preview (First 5 rows) ---")
    print(df_preview)
    
    # 2. Đọc toàn bộ file để kiểm tra Primary Key
    df_full = pd.read_csv(f)
    total_rows = len(df_full)
    
    print(f'\nTotal rows: {total_rows}')
    print(f'Columns: {df_full.columns.tolist()}')
    print("\n--- Checking Primary Keys ---")
    
    for col in df_full.columns:
        num_unique = df_full[col].nunique()
        num_null = df_full[col].isnull().sum()
        
        # Kiểm tra nếu cột đó có giá trị duy nhất bằng tổng số dòng và không có null
        if num_unique == total_rows and num_null == 0:
            print(f'-> Column "{col}": POTENTIAL primary key ({num_unique} unique values, 0 nulls).')
        else:
            print(f'-> Column "{col}": NOT a primary key (Unique: {num_unique}, Nulls: {num_null}).')
            
    # 3. In 2 dòng đầu không kèm index (theo ý định dòng cuối code cũ của bạn)
    print("\n--- Preview 2 rows (No Index) ---")
    print(df_full.head(2).to_string(index=False))

    
