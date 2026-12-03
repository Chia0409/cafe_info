import requests
import logging
import re

from datetime import datetime
from pathlib import Path
from openpyxl import Workbook, load_workbook

# ===
# # 1. setting up
# ===
def clean_excel_value(value):

    if isinstance(value, str):

        # 移除 Excel 不允許的控制字元
        value = re.sub(r"[\x00-\x08\x0B-\x0C\x0E-\x1F]", "", value)

    return value

# input resource
API_URL = "https://cafenomad.tw/api/v1.2/cafes/taipei"

# output folder
Base_DIR = Path(__file__).resolve().parent

# Excel location
Excel_PATH = Base_DIR / "Cafe_info.xlsx"
print(Excel_PATH)

# Log location
LOG_PATH = Base_DIR / "Cafe_info.log"

# Excel 工作表名稱
SHEET_NAME = "Cafe_info Seat"

# Excel 欄位名稱
COLUMNS = [
    "name",
    "city",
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
    "open_time",
    "fetching_time"
]

# log setting
logging.basicConfig(
    filename=LOG_PATH,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

# ===
# # 2. request from API
# ===
def fetch_api_data():
    request_time = datetime.now()

    response = requests.get(API_URL, timeout=30)

    response.raise_for_status()

    data = response.json()

    if not isinstance(data, list):
        raise ValueError("API 回傳格式錯誤，預期應為 List")
    if not data:
        raise ValueError("API 沒有回傳任何資料")

    for item in data:
        missing_columns = [col for col in COLUMNS[:-1] if col not in item]
        if missing_columns:
            raise ValueError(f"API 缺少必要欄位：{missing_columns}")
        
    logging.info(f"API 成功取得 {len(data)} 筆資料")

    return data, request_time


# ===
# # 3. build Excel and read
# ===


def get_workbook():

    # Step 1：確認 Excel 是否存在
    if Excel_PATH.exists():
        wb = load_workbook(Excel_PATH)
        logging.info("讀取既有 Excel")
    else:
        wb = Workbook()
        logging.info("建立新的 Excel")

    # Step 2：確認工作表是否存在
    if SHEET_NAME in wb.sheetnames:
        ws = wb[SHEET_NAME]
    else:
        if (wb.sheetnames == ["Sheet"] and wb["Sheet"].max_row == 1 and wb["Sheet"]["A1"].value is None):
            ws = wb["Sheet"]
            ws.title = SHEET_NAME
        else:
            ws = wb.create_sheet(SHEET_NAME)

    # Step 3：確認 Header 是否存在
    if ws["A1"].value is None:

        # 固定將 Header 建立在第一列
        for col, column_name in enumerate(COLUMNS, start=1):
            ws.cell(
                row=1,
                column=col,
                value=column_name
            )

        logging.info("建立 Header")

    else:

        # 檢查既有 Excel 欄位是否與預期相同
        existing_columns = [
            ws.cell(row=1, column=i).value
            for i in range(1, len(COLUMNS) + 1)
        ]

        if existing_columns != COLUMNS:
            raise ValueError(
                "Excel 原有欄位與預期欄位不同，停止寫入"
            )

    # Step 4：凍結標題列
    ws.freeze_panes = "A2"

    # Step 5：回傳 Workbook 與 Worksheet
    return wb, ws


# ===
# 4. Append data to Excel
# ===
def append_to_excel(data, request_time):

    wb, ws = get_workbook()
    
    for item in data:
        row_data = [
            item.get("name"),
            item.get("city"),
            item.get("wifi"),
            item.get("seat"),
            item.get("quiet"),
            item.get("tasty"),
            item.get("cheap"),
            item.get("music"),
            item.get("url"),
            item.get("address"),
            item.get("latitude"),
            item.get("longitude"),           
            item.get("limited_time"),
            item.get("socket"),
            item.get("standing_desk"),
            item.get("mrt"),
            item.get("open_time"),
            request_time
        ]
        # 將資料新增到最後一列
        row_data_cleaned = [ clean_excel_value(value) for value in row_data]
        ws.append(row_data_cleaned)

        # 設定 API 索取時間格式
        time_cell = ws.cell(
            row=ws.max_row,
            column=18
        )

        time_cell.number_format = "yyyy/mm/dd-hh:mm"
    print("step2-1 over")
    
    # # 更新 Excel 欄寬
    # for column_cells in ws.columns:

    #     max_length = max(
    #         len(str(cell.value)) if cell.value is not None else 0
    #         for cell in column_cells
    #     )

    #     ws.column_dimensions[
    #         column_cells[0].column_letter
    #     ].width = min(max_length + 3, 35)

    # # 更新篩選範圍
    # ws.auto_filter.ref = ws.dimensions
    # print("step2-2 over")
    
    # 儲存 Excel
    wb.save(Excel_PATH)

    logging.info(
        f"成功 Append {len(data)} 筆資料至 Excel"
    )


# ===
# 5. main exe
# ===

def main():

    try:

        print("開始執行資料擷取...")

        # Step 1：取得 API 資料
        data, request_time = fetch_api_data()
        print("step 1 over")
        # Step 2：Append 至 Excel
        append_to_excel(data, request_time)
        print("step 2 over")
        print(f"成功取得 {len(data)} 筆資料")

        print(
            "API 索取時間：",
            request_time.strftime("%Y/%m/%d-%H:%M")
        )

        print(f"Excel 路徑：{Excel_PATH}")

        logging.info("本次程式執行成功")

    except Exception as e:

        print(f"程式執行失敗：{e}")

        logging.exception("本次程式執行失敗")


# ===
# 6. execute.entrance
# ===

if __name__ == "__main__":

    main()