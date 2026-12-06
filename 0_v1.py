from datetime import datetime
from pathlib import Path
from openpyxl import Workbook, load_workbook

import pandas as pd

# ===
# # 1. setting up
# ===

# folder
Base_DIR = Path(__file__).resolve().parent

# input data
input_PATH = Base_DIR / "Cafe_info.xlsx"

# input data excel name
SHEET_NAME = "Cafe_info Seat"

# output Excel location
output_PATH = Base_DIR / "Cafe_info_CleanedUP.xlsx"


# ===
# # 2. data read
# ===


input_data_df = pd.read_excel(input_PATH, sheet_name=SHEET_NAME)
print(type(input_data_df))


# ===
# # 3. data transform
# ===
# # 3-1 "unneed columns remove" 
target_columns = [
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
    "open_time",
]
input_data_df= input_data_df[target_columns]
print(input_data_df.head(1))

# # 3-2 "add column["districts"] by column["address"]
districts = [
    "臺北市", "台北市", "新北市", "桃園市", "臺中市", "台中市", "臺南市", "台南市", "高雄市", 
    "基隆市", "新竹市", "嘉義市", "新竹縣", "苗栗縣", "彰化縣", "南投縣", "雲林縣", "嘉義縣", 
    "屏東縣", "宜蘭縣", "花蓮縣", "臺東縣", "澎湖縣", "金門縣", "連江縣"
    ]

for col, row in input_data_df.iterrow():
    if col["address"] is None:
        col["address"] = ""
    else:
        for dis in districts:
            if dis in col["address"]:
                col["district"] = dis
            else: col["district"] = "不正確的區域"

            
# # 3-3 "add column["MRT"] by column["mrt"]
MRT =  [
    # 文湖線 (BR, 24站)
    "動物園", "木柵", "萬芳社區", "萬芳醫院", "辛亥", "麟光", "六張犁", "科技大樓",
    "大安", "忠孝復興", "南京復興", "中山國中", "松山機場", "大直", "劍南路", "西湖",
    "港墘", "文德", "內湖", "大湖公園", "葫洲", "東湖", "南港軟體園區", "南港展覽館",

    # 淡水信義線 (R, 29站)
    "廣慈/奉天宮", "象山", "台北101/世貿", "信義安和", "大安", "大安森林公園", "東門", "中正紀念堂",
    "台大醫院", "台北車站", "中山", "雙連", "民權西路", "圓山", "劍潭", "士林",
    "芝山", "明德", "石牌", "唭哩岸", "奇岩", "北投", "新北投", "復興崗",
    "忠義", "關渡", "竹圍", "紅樹林", "淡水",

    # 松山新店線 (G, 20站)
    "新店", "新店區公所", "七張", "小碧潭", "大坪林", "景美", "萬隆", "公館",
    "台電大樓", "古亭", "中正紀念堂", "小南門", "西門", "北門", "中山", "松江南京",
    "南京復興", "台北小巨蛋", "南京三民", "松山",

    # 中和新蘆線 (O, 26站)
    "南勢角", "景安", "永安市場", "頂溪", "古亭", "東門", "忠孝新生", "松江南京",
    "行天宮", "中山國小", "民權西路", "大橋頭", "台北橋", "菜寮", "三重", "先嗇宮",
    "頭前庄", "新莊", "輔大", "丹鳳", "迴龍", "三重國小", "三和國中", "徐匯中學",
    "三民高中", "蘆洲",

    # 板南線 (BL, 23站)
    "頂埔", "永寧", "土城", "海山", "亞東醫院", "府中", "板橋", "新埔",
    "江子翠", "龍山寺", "西門", "台北車站", "善導寺", "忠孝新生", "忠孝復興", "忠孝敦化",
    "國父紀念館", "市政府", "永春", "後山埤", "昆陽", "南港", "南港展覽館"
]


for col, row in input_data_df.iterrow():
    if col["mrt"] is None:
        col["mrt"] = ""
    else:
        for m in MRT:
            # 有些資料會包含兩個mrt: 舉例: "小南門"/"西門" or "小南門", "西門" or  "小南門" "西門"....
            if m in col["mrt"]:
                col["MRT"] = m
            else: col["MRT "] = "不正確的區域"