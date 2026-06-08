import pandas as pd

try:
    print("-> Đang đọc dữ liệu từ file master_clean_data.csv...")
    df = pd.read_csv('master_clean_data.csv')
    df['date'] = pd.to_datetime(df['date'])
    
    print("\n" + "="*50)
    print(" KẾT QUẢ TRUY VẤN PHÂN TÍCH SỐ LIỆU (YÊU CẦU 4)")
    print("="*50)
    
    # Thống kê 1: Tổng doanh số và tổng số giao dịch
    total_sales = df['sales'].sum()
    print(f"- Tổng doanh số toàn chuỗi: {total_sales:,.2f}")
    
    # Thống kê 2: Top 5 nhóm mặt hàng mang lại doanh thu cao nhất
    print("\n- Top 5 nhóm mặt hàng doanh thu cao nhất:")
    top_family = df.groupby('product_family')['sales'].sum().sort_values(ascending=False).head(5)
    for family, sales in top_family.items():
        print(f"  + {family}: {sales:,.2f}")
        
    # Thống kê 3: Doanh số trung bình ngày lễ vs Ngày thường
    df['is_holiday'] = df['holiday_type'].notnull()
    holiday_sales = df[df['is_holiday'] == True]['sales'].mean()
    normal_sales = df[df['is_holiday'] == False]['sales'].mean()
    print(f"\n- Doanh số trung bình ngày LỄ: {holiday_sales:,.2f}")
    print(f"- Doanh số trung bình ngày THƯỜNG: {normal_sales:,.2f}")
    
    print("\n-> HOÀN THÀNH YÊU CẦU 4: Đã trích xuất số liệu phân tích!")

except FileNotFoundError:
    print("Lỗi: Không tìm thấy file 'master_clean_data.csv'. Bạn cần chạy file 'extract_data.py' trước!")
except Exception as e:
    print(f"Lỗi xử lý dữ liệu: {e}")