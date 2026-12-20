import requests
import pandas as pd
import sqlite3
import schedule
import time
from datetime import datetime


url = "https://tcgbusfs.blob.core.windows.net/dotapp/youbike/v2/youbike_immediate.json"

columns = ['mday','updateTime','sarea','sno','sna','ar','latitude','longitude','act','Quantity','available_rent_bikes','available_return_bikes']

# 建立資料庫語法
table_str = """
create table if not exists taipei(
    "mday" datetime,
    "updateTime" datetime,
    "sarea" text,
    "sno" text,
    "sna" text,
    "ar" text,
    "latitude" real,
    "longitude" real,
    "act" text,
    "Quantity" integer,
    "available_rent_bikes" integer,
    "available_return_bikes" integer,
    primary key(mday, updateTime, sno)
)
"""

# 寫入資料庫語法
sqlstr = """
insert or ignore into taipei values(?,?,?,?,?,?,?,?,?,?,?,?)
"""


def get_ubike_opendata():
    try:
        data = requests.get(url).json()
        df = pd.DataFrame(data, columns= columns)
        df = df[df["act"] == "1"]
        df = df.dropna().drop_duplicates()

        return df.values.tolist()

    except Exception as e:
        print(f"錯誤原因：{e}")

    return None


# 建立資料表
def create_table():
    conn = None
    try:
        conn = sqlite3.connect("ubike.db")
        cursor = conn.cursor()

        cursor.execute(table_str)
        conn.commit()
        print("開啟資料庫成功！")

        return True

    except Exception as e:
        print(f"錯誤原因：{e}")

    finally:
        if conn:
            conn.close()

    return None



def write_to_db(data):
    conn = None
    try:
        conn = sqlite3.connect("ubike.db")
        cursor = conn.cursor()
        # 寫入資料
        cursor.executemany(sqlstr, data)
        count = cursor.rowcount
        conn.commit()
        print(f"共寫入 {count} 筆資料")

        return count

    except Exception as e:
        print(f"錯誤原因：{e}")

    finally:
        if conn:
            conn.close()

    return None


def job():
    print(f"更新時間：{datetime.now()}")
    data = get_ubike_opendata()
    write_to_db(data)
    

# 初始化
def init():
    create_table()
    job()

    # 登記，註冊
    schedule.every(3).minutes.do(job)



if __name__ == "__main__":
    starttime = datetime.now()
    print(f"啟動時間：{starttime}")
    try:
        init()
        while True:
            schedule.run_pending()
            time.sleep(1)

    except KeyboardInterrupt:
        print("排程強制結束...")

    
    endtime = datetime.now()
    print(f"結束時間：{endtime}")
    print(f"共運行 {endtime - starttime} 時間")