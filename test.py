import pandas as pd

MRT_ALIASES = {
    "世貿/101": "台北101/世貿",
    "世貿/台北101": "台北101/世貿",
    "小巨蛋": "台北小巨蛋",
    "市府": "市政府"
}
mrt_aliases = sorted(
    MRT_ALIASES.items(),
    key=lambda x: len(x[0]),
    reverse=True
)

x = MRT_ALIASES.items()
y = mrt_aliases
# print(x)
# print(type(x))

# print(y)
# print(type(y))

dic = {
    "a":[1,3,5],
    "b":[2,4,6],
}
for key, value in dic.items():
    l = [v for v in value if v >3]
print(l)

MRTdata = [
    # 松山新店線 (G)
    ("新店", "G", "新店區", "新北市"),
    ("新店區公所", "G", "新店區", "新北市"),
    ("七張", "G", "新店區", "新北市"),
    ("小碧潭", "G", "新店區", "新北市"),
    ("大坪林", "G,Y", "新店區", "新北市"),
    ("景美", "G", "文山區", "臺北市"),
    ("萬隆", "G", "文山區", "臺北市"),
    ("公館", "G", "中正區", "臺北市"),
    ("台電大樓", "G", "大安區", "臺北市"),
    ("古亭", "G,O", "中正區", "臺北市"),
    ("小南門", "G", "中正區", "臺北市"),
    ("西門", "G,BL", "萬華區", "臺北市"),
    ("北門", "G", "大同區", "臺北市"),
    ("松江南京", "G,O", "中山區", "臺北市"),
    ("台北小巨蛋", "G", "松山區", "臺北市"),
    ("南京三民", "G", "松山區", "臺北市"),
    ("松山", "G", "松山區", "臺北市")
  ]
MRT_df = pd.DataFrame(MRTdata, columns=["name", "line", "district", "city"])
mrt_dict = MRT_df.set_index("name").to_dict(orient="index")
# print(mrt_dict)
city_list = []
for station_name, data in mrt_dict.items():  
  # print(data["city"])
  city_list.append(data["city"])

# print(city_list)
# print(len(city_list))
# for c in set(city_list):
#    print(f"{c}: {city_list.count(c)}")

c = city_list.count("臺北市")
print(f"臺北市:{c}")
   
city_count_dict = {}
for c in city_list:
  city_count_dict[c] = city_count_dict.get(c,0) +1

# print(city_count_dict)
   
# city_count_dict = {
#     city: city_list.count(city)
#     for city in set(city_list)
# }

# print(city_count_dict)

from collections import Counter

city_count_dict = Counter(city_list)

# print(city_count_dict)

# print(type(city_count_dict))
data = [
    ("公館", "G", "中正區", "臺北市"),
    ("台電大樓", "G", "大安區", "臺北市"),
    ("古亭", "G,O", "中正區", "臺北市")
]

for i in range(1,3):
   print(i)
   for j in range(1,i):
    print("j"+str(j))
print("---------------")
for i in range(1,3):
  for j in range(1,i):
    print(i, "j"+str(j))
print("---------------")
for i in range(1,4):
  print(i)
  for j in range(1,i):
    print(i, "j"+str(j)+" ", end = "")