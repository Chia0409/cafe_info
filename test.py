# # * **反例（把整套流程攤在呼叫端，容易漏步或寫錯）：**
# #   假設送出一筆資料前，必須依序做三件事：驗證欄位、補上時間戳記、組裝成標準紀錄。如果沒有模組層級函式把這三步包起來，每次在迴圈裡都要手動呼叫好幾個步驟：

# def validate_amount(amount: int) -> bool:
#     return amount > 0
# def attach_channel(amount: int, channel: str) -> dict:
#     return {"amount": amount, "channel": channel}


# amounts = [500, -10, 1200]
# valid_logs = []
# # 每次都要自己控管順序與條件，流程散落在外層
# for amt in amounts:
#     if validate_amount(amt):
#         record = attach_channel(amt, "API")
#         valid_logs.append(record)
#         print(valid_logs)


# # * **正例：**
# def _validate_amount(amount: int) -> bool:
#   return amount > 0
# def build_valid_record(amount: int, channel: str = "API") -> dict | None:
#   if not _validate_amount(amount):
#     return None
#   return {"amount": amount, "channel": channel}


# amounts = [500, -10, 1200]
# valid_logs = []

# for amt in amounts:
#   rec = build_valid_record(amt)
#   if rec is not None:
#     valid_logs.append(rec)

mrt_text = '公館站3號出口步4分, 台電大樓站2號出口步9分/公車站"台大"步2分'
mrt_text = mrt_text.split("公車")[0]
print(mrt_text)