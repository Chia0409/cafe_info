import pandas as pd

from pathlib import Path
from tool import CITY_ALIASES, districts, mrt_dict, MRT_ALIASES


# ==========================================
# 1. File settings
# ==========================================

# 取得目前 Python 檔案所在資料夾
BASE_DIR = Path(__file__).resolve().parent

# Excel 檔案路徑
INPUT_PATH = BASE_DIR / "Cafe_info.xlsx"

# 指定工作表名稱
SHEET_NAME = "Cafe_info Seat"

# 輸出檔案路徑
OUTPUT_PATH = BASE_DIR / "Cafe_info_CleanedUP_V6.xlsx"


# ==========================================
# 2. Data settings
# ==========================================

# 需要保留的欄位
TARGET_COLUMNS = [
    "name",
    "wifi",
    "seat",
    "quiet",
    "tasty",
    "cheap",
    "music",
    "url",
    "address",
    "latitude",
    "longitude",
    "limited_time",
    "socket",
    "standing_desk",
    "mrt",
    "MRT", 
    "open_time",
    "district"
]


# ==========================================
# 4. 取得地址中的縣市
# ==========================================

def get_city_from_address(address):

    # 如果地址是空值，直接回傳 None
    if pd.isna(address) or not str(address).strip():
        return None

    address = str(address).strip()

    found_cities = []

    # 將縣市別名依照長度由長到短排序
    city_aliases = sorted(
        CITY_ALIASES.items(),
        key=lambda x: len(x[0]),
        reverse=True
    )





    # city_1 = sorted()
    for alias, standard_city in city_aliases:
        if alias in address:
            found_cities.append(standard_city)

    # 去除重複的縣市
    found_cities = list(dict.fromkeys(found_cities))

    if len(found_cities) == 1:
        return found_cities[0]

    elif len(found_cities) > 1:
        return "不確定"

    return None


# ==========================================
# 5. 取得地址中的行政區
# ==========================================

def get_city_from_district(address):

    # 如果地址是空值，直接回傳 None
    if pd.isna(address) or not str(address).strip():
        return None

    address = str(address).strip()

    # 儲存找到的縣市
    found_cities = []

    # 逐一檢查每個縣市的行政區
    for city, district_list in districts.items():
        # 檢查地址是否包含該縣市的行政區名稱
        for district in district_list:
            if district in address:
                found_cities.append(city)

    # 去除重複的縣市
    found_cities = list(dict.fromkeys(found_cities))

    # 只找到一個縣市
    if len(found_cities) == 1:
        return found_cities[0]

    # 找到多個縣市，直接回傳不確定
    elif len(found_cities) > 1:
        return "不確定"

    # 沒有找到行政區
    return None


# ==========================================
# 6. 取得地址中的縣市（整合判斷）
# ==========================================

def get_address_city(address):

    # 第一優先：直接從地址找縣市
    city = get_city_from_address(address)

    if city is not None:
        return city

    # 第二優先：從行政區反查縣市
    city = get_city_from_district(address)

    if city is not None:
        return city

    # 地址無法判斷
    return None

# ==========================================
# 7. 取得 MRT 捷運站名稱
# ==========================================

# def get_mrt_stations(mrt_text):

#     # Step 1. 檢查是否為空值
#     if pd.isna(mrt_text) or not str(mrt_text).strip():
#         return []

#     mrt_text = str(mrt_text).strip()

#     # Step 2. 如果出現「公車」，移除公車及後續所有資訊
#     mrt_text = mrt_text.split("公車")[0]

#     # Step 3. 將捷運站名稱依照長度排序（長名稱優先）
#     station_names = list(mrt_dict.keys())
#     station_names.sort(key=len, reverse=True)

#     remaining_text = mrt_text
#     found_stations = []

#     # Step 4. 從文字中辨識捷運站名
#     for station in station_names:

#         if station in remaining_text:

#             found_stations.append(station)

#             # 移除已辨識的站名，避免短站名重複匹配
#             remaining_text = remaining_text.replace(
#                 station,
#                 " " * len(station)
#             )

#     return found_stations
def get_mrt_stations(mrt_text):

    # Step 1. 檢查是否為空值
    if pd.isna(mrt_text) or not str(mrt_text).strip():
        return []

    mrt_text = str(mrt_text).strip()

    # Step 2. 如果出現「公車」，移除公車及後續所有資訊
    mrt_text = mrt_text.split("公車")[0]

    # Step 3. 將捷運站別名轉換成標準站名
    for alias, standard_name in MRT_ALIASES.items():

        mrt_text = mrt_text.replace(
            alias,
            standard_name
        )

    # Step 4. 將捷運站名稱依照長度排序（長名稱優先）
    station_names = list(mrt_dict.keys())
    station_names.sort(key=len, reverse=True)

    remaining_text = mrt_text
    found_stations = []

    # Step 5. 從文字中辨識捷運站名
    for station in station_names:

        if station in remaining_text:

            found_stations.append(station)

            # 移除已辨識的站名，避免短站名重複匹配
            remaining_text = remaining_text.replace(
                station,
                " " * len(station)
            )

    return found_stations
# ==========================================
# 8. 清理 MRT 資料
# ==========================================

def clean_mrt_text(mrt_text):

    # 如果原始 MRT 欄位是空值
    if pd.isna(mrt_text) or not str(mrt_text).strip():
        return "未提供"

    # 取得辨識到的捷運站
    found_stations = get_mrt_stations(mrt_text)

    # 如果有找到捷運站
    if found_stations:

        # 將 List 轉換成文字，以頓號分隔
        return "、".join(found_stations)

    # 有原始資料，但找不到任何捷運站
    return "未辨識"



# ==========================================
# 8. 透過 MRT 捷運站取得縣市
# ==========================================

def get_city_from_mrt(mrt_text):

    # 取得 MRT 文字中出現的捷運站
    found_stations = get_mrt_stations(mrt_text)

    # 如果沒有找到任何捷運站
    if not found_stations:
        return "未辨識"

    # 儲存捷運站所屬縣市
    found_cities = []

    for station in found_stations:

        # 從 mrt_dict 取得該站的資料
        city = mrt_dict[station]["city"]

        found_cities.append(city)

    # 去除重複縣市
    found_cities = list(dict.fromkeys(found_cities))

    # 如果所有捷運站都屬於同一個縣市
    if len(found_cities) == 1:
        return found_cities[0]

    # 如果捷運站分別位於不同縣市
    return "不確定"


# ==========================================
# 9. 最終縣市判斷
# ==========================================

def get_district(address, mrt_text):

    # 第一優先：透過地址判斷縣市
    city = get_address_city(address)

    # 如果地址已經能確認縣市，直接回傳
    if city is not None and city != "不確定":
        return city

    # 第二優先：地址無法確認時，使用 MRT 輔助判斷
    mrt_city = get_city_from_mrt(mrt_text)

    # 如果 MRT 可以確認唯一縣市
    if mrt_city not in ["未提供", "未辨識", "不確定"]:
        return mrt_city

    # 地址與 MRT 都無法確認縣市
    return "不確定"



# ==========================================
# 10. Main
# ==========================================

def main():

    # 讀取 Excel 原始資料
    input_data_df = pd.read_excel(
        INPUT_PATH,
        sheet_name=SHEET_NAME
    )

    # 檢查必要欄位
    required_columns = [
        "address",
        "mrt"
    ]

    missing_columns = [
        column
        for column in required_columns
        if column not in input_data_df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Excel 缺少必要欄位：{missing_columns}"
        )

    # --------------------------------------
    # Step 1. 先完成 MRT 清理
    # --------------------------------------

    input_data_df["MRT"] = input_data_df["mrt"].apply(
        clean_mrt_text
    )

    # --------------------------------------
    # Step 2. 再執行 district 判斷
    # --------------------------------------

    input_data_df["district"] = input_data_df.apply(
        lambda row: get_district(
            row["address"],
            row["MRT"]
        ),
        axis=1
    )

    # --------------------------------------
    # Step 3. 確保輸出欄位存在
    # --------------------------------------

    for column in TARGET_COLUMNS:

        if column not in input_data_df.columns:
            input_data_df[column] = None

    # 只保留指定欄位
    input_data_df = input_data_df[TARGET_COLUMNS].copy()

    # --------------------------------------
    # Step 4. 輸出 Excel
    # --------------------------------------

    input_data_df.to_excel(
        OUTPUT_PATH,
        index=False,
        sheet_name="Cafe_info_CleanedUP"
    )

    print("資料清理完成！")
    print("輸出檔案：", OUTPUT_PATH)

    # 顯示 MRT 與 district 結果統計
    print("\nMRT 判斷結果：")
    print(input_data_df["MRT"].value_counts(dropna=False))

    print("\ndistrict 判斷結果：")
    print(input_data_df["district"].value_counts(dropna=False))


if __name__ == "__main__":
    main()