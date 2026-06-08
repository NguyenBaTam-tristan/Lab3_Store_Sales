import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

try:
    print("-> Đang nạp dữ liệu để chuẩn bị vẽ biểu đồ...")
    df = pd.read_csv('master_clean_data.csv')
    df['date'] = pd.to_datetime(df['date'])
    
    # Tạo thư mục lưu ảnh nếu chưa có
    if not os.path.exists('charts'):
        os.makedirs('charts')
        
    print("-> Đang vẽ biểu đồ xu hướng doanh số theo tháng...")
    # Biểu đồ 1: Xu hướng tổng doanh số theo tháng
    plt.figure(figsize=(12, 6))
    df_monthly = df.groupby(df['date'].dt.to_period('M'))['sales'].sum().reset_index()
    df_monthly['date'] = df_monthly['date'].dt.to_timestamp()
    sns.lineplot(data=df_monthly, x='date', y='sales', marker='o', color='royalblue')
    plt.title('XU HƯỚNG TỔNG DOANH SỐ THEO THÁNG', fontsize=14, fontweight='bold')
    plt.xlabel('Thời gian')
    plt.ylabel('Doanh số')
    plt.grid(True, linestyle='--')
    plt.savefig('charts/xu_huong_doanh_so.png', dpi=300)
    plt.close()

    print("-> Đang vẽ biểu đồ cơ cấu mặt hàng...")
    # Biểu đồ 2: Top 5 mặt hàng doanh thu cao nhất
    plt.figure(figsize=(10, 5))
    top_family = df.groupby('product_family')['sales'].sum().sort_values(ascending=False).head(5).reset_index()
    sns.barplot(data=top_family, x='sales', y='product_family', palette='coolwarm')
    plt.title('TOP 5 NHÓM MẶT HÀNG DOANH THU CAO NHẤT', fontsize=14, fontweight='bold')
    plt.xlabel('Tổng Doanh Số')
    plt.ylabel('Nhóm Mặt Hàng')
    plt.savefig('charts/top_5_mat_hang.png', dpi=300)
    plt.close()

    print("-> HOÀN THÀNH YÊU CẦU 5: Các biểu đồ đã được lưu tại thư mục 'charts/'!")

except FileNotFoundError:
    print("Lỗi: Không tìm thấy file 'master_clean_data.csv'. Bạn cần chạy file 'extract_data.py' trước!")
except Exception as e:
    print(f"Lỗi vẽ biểu đồ: {e}")