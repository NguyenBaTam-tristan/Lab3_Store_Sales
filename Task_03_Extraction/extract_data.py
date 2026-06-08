import pyodbc
import pandas as pd

SERVER_NAME = r'DESKTOP-NR7IGT4\SQLEXPRESS'
DATABASE_NAME = 'StoreSaleLab3DB'
conn_str = f'DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={SERVER_NAME};DATABASE={DATABASE_NAME};Trusted_Connection=yes;'

try:
    print("-> Đang kết nối tới SQL Server...")
    conn = pyodbc.connect(conn_str)
    
    # Truy vấn lấy toàn bộ dữ liệu từ View tổng hợp
    query = "SELECT * FROM View_Master_Train_Data;"
    
    print("-> Đang đọc dữ liệu bằng pandas (quá trình này có thể mất vài mươi giây do file train lớn)...")
    df = pd.read_sql(query, conn)
    
    # Lưu kết quả ra file CSV để file sau dùng luôn, không cần nạp lại từ SQL nữa
    output_file = 'master_clean_data.csv'
    print(f"-> Đang xuất dữ liệu ra file '{output_file}'...")
    df.to_csv(output_file, index=False)
    
    print("-> HOÀN THÀNH YÊU CẦU 3: Đã có file dữ liệu sạch!")

except Exception as e:
    print(f"Lỗi kết nối hoặc trích xuất: {e}")
finally:
    if 'conn' in locals():
        conn.close()