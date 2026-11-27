import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

wb = openpyxl.Workbook()

# ---------- 样式 ----------
head_fill = PatternFill("solid", fgColor="2F5597")
head_font = Font(color="FFFFFF", bold=True, size=11)
thin = Side(style="thin", color="BFBFBF")
border = Border(left=thin, right=thin, top=thin, bottom=thin)
center = Alignment(horizontal="center", vertical="center")
left = Alignment(horizontal="left", vertical="center", wrap_text=True)


def style_header(ws, ncols, row=1):
    for c in range(1, ncols + 1):
        cell = ws.cell(row=row, column=c)
        cell.fill = head_fill
        cell.font = head_font
        cell.alignment = center
        cell.border = border
    ws.row_dimensions[row].height = 24


# ---------- Sheet 1: 任务 ----------
ws_task = wb.active
ws_task.title = "任务"
tasks = [
    ("任务", "要求", "做完问自己"),
    ("任务 1 筛选", "只显示「状态 = 重复」的记录", "一共几条？哪几天重复最多？"),
    ("任务 2 排序", "按「发放时间」从早到晚排序", "排序后能不能一眼看出重复发放集中在哪天？"),
    ("任务 3 VLOOKUP", "在发放记录表 H、I 列补「昵称」「是否黑名单」，用公式从「用户名单」查", "有没有查不到的？#N/A 意味着什么？"),
    ("任务 4 透视表", "行=活动名，列=奖励类型，值=数量求和", "哪个活动发的奖励最多？"),
    ("任务 5 数据核对", "找出「是否黑名单 = 是」但「状态 = 成功」的记录", "这才是真实工作里最值钱的检查"),
]
for r, row in enumerate(tasks, start=1):
    for c, val in enumerate(row, start=1):
        cell = ws_task.cell(row=r, column=c, value=val)
        cell.border = border
        cell.alignment = left
        if r == 1:
            cell.fill = head_fill
            cell.font = head_font
            cell.alignment = center
ws_task.column_dimensions["A"].width = 18
ws_task.column_dimensions["B"].width = 60
ws_task.column_dimensions["C"].width = 45
ws_task.freeze_panes = "A2"

# ---------- Sheet 2: 发放记录 ----------
ws = wb.create_sheet("发放记录")
header = ["用户ID", "活动名", "奖励类型", "数量", "发放时间", "状态", "渠道"]
ws.append(header)

rows = [
    ("U001", "双11签到", "金币", 100, "2026-11-20 09:12", "成功", "iOS"),
    ("U002", "双11签到", "金币", 100, "2026-11-20 09:15", "成功", "Android"),
    ("U003", "双11签到", "金币", 100, "2026-11-20 09:20", "成功", "小程序"),
    ("U004", "双11签到", "金币", 100, "2026-11-20 09:22", "成功", "iOS"),
    ("U006", "集卡抽奖", "抽奖券", 1, "2026-11-20 10:01", "成功", "Android"),
    ("U008", "集卡抽奖", "抽奖券", 1, "2026-11-20 10:05", "成功", "H5"),
    ("U009", "双11签到", "金币", 100, "2026-11-20 11:30", "成功", "iOS"),
    ("U010", "邀请助力", "皮肤", 1, "2026-11-20 12:00", "成功", "Android"),
    ("U005", "邀请助力", "皮肤", 1, "2026-11-20 12:10", "成功", "iOS"),
    ("U011", "双11签到", "金币", 100, "2026-11-21 08:50", "成功", "小程序"),
    ("U013", "集卡抽奖", "抽奖券", 1, "2026-11-21 09:30", "成功", "iOS"),
    ("U014", "双11签到", "金币", 100, "2026-11-21 10:10", "成功", "Android"),
    ("U015", "邀请助力", "大喇叭", 5, "2026-11-21 11:00", "成功", "小程序"),
    ("U016", "集卡抽奖", "抽奖券", 1, "2026-11-21 13:20", "成功", "H5"),
    ("U017", "双11签到", "金币", 100, "2026-11-21 14:00", "成功", "iOS"),
    ("U018", "集卡抽奖", "抽奖券", 1, "2026-11-21 15:45", "成功", "Android"),
    ("U019", "双11签到", "金币", 100, "2026-11-22 09:00", "成功", "小程序"),
    ("U020", "邀请助力", "皮肤", 1, "2026-11-22 09:40", "成功", "H5"),
    ("U001", "集卡抽奖", "抽奖券", 1, "2026-11-22 10:20", "成功", "iOS"),
    ("U002", "邀请助力", "大喇叭", 5, "2026-11-22 11:05", "成功", "Android"),
    ("U003", "集卡抽奖", "抽奖券", 1, "2026-11-22 14:30", "成功", "小程序"),
    ("U007", "双11签到", "金币", 100, "2026-11-22 16:00", "成功", "小程序"),
    ("U012", "集卡抽奖", "抽奖券", 1, "2026-11-23 09:10", "成功", "H5"),
    ("U012", "邀请助力", "皮肤", 1, "2026-11-23 09:12", "成功", "H5"),
    ("U021", "双11签到", "金币", 100, "2026-11-23 10:00", "成功", "iOS"),
    ("U022", "集卡抽奖", "抽奖券", 1, "2026-11-23 10:05", "成功", "Android"),
    ("U004", "双11签到", "金币", 100, "2026-11-23 11:20", "成功", "iOS"),
    ("U006", "双11签到", "金币", 100, "2026-11-24 09:00", "成功", "Android"),
    ("U008", "双11签到", "金币", 100, "2026-11-24 09:30", "成功", "H5"),
    ("U009", "邀请助力", "皮肤", 1, "2026-11-24 10:00", "成功", "iOS"),
    ("U010", "集卡抽奖", "抽奖券", 1, "2026-11-24 11:00", "成功", "Android"),
    ("U011", "集卡抽奖", "抽奖券", 0, "2026-11-21 09:05", "失败", "小程序"),
    ("U015", "集卡抽奖", "抽奖券", 0, "2026-11-22 10:40", "失败", "小程序"),
    ("U019", "邀请助力", "皮肤", 0, "2026-11-23 15:00", "失败", "小程序"),
    ("U020", "双11签到", "金币", 0, "2026-11-24 16:20", "失败", "H5"),
    ("U013", "双11签到", "金币", 100, "2026-11-22 09:31", "重复", "iOS"),
    ("U014", "双11签到", "金币", 100, "2026-11-22 10:11", "重复", "Android"),
    ("U016", "集卡抽奖", "抽奖券", 1, "2026-11-23 13:21", "重复", "H5"),
    ("U017", "双11签到", "金币", 100, "2026-11-23 14:01", "重复", "iOS"),
    ("U018", "集卡抽奖", "抽奖券", 1, "2026-11-24 15:46", "重复", "Android"),
]
for row in rows:
    ws.append(list(row))

style_header(ws, len(header))
for r in range(2, ws.max_row + 1):
    for c in range(1, len(header) + 1):
        cell = ws.cell(row=r, column=c)
        cell.border = border
        cell.alignment = center if c != 5 else Alignment(horizontal="center", vertical="center")
widths = [10, 14, 12, 8, 20, 8, 10]
for i, w in enumerate(widths, start=1):
    ws.column_dimensions[get_column_letter(i)].width = w
ws.freeze_panes = "A2"

# ---------- Sheet 3: 用户名单 ----------
ws2 = wb.create_sheet("用户名单")
h2 = ["用户ID", "昵称", "注册渠道", "是否黑名单"]
ws2.append(h2)
users = [
    ("U001", "张三", "iOS", "否"),
    ("U002", "李四", "Android", "否"),
    ("U003", "王五", "小程序", "否"),
    ("U004", "赵六", "H5", "否"),
    ("U005", "钱七", "iOS", "是"),
    ("U006", "孙八", "Android", "否"),
    ("U007", "周九", "小程序", "是"),
    ("U008", "吴十", "H5", "否"),
    ("U009", "郑一", "iOS", "否"),
    ("U010", "冯二", "Android", "否"),
    ("U011", "陈三", "小程序", "否"),
    ("U012", "褚四", "H5", "是"),
    ("U013", "卫五", "iOS", "否"),
    ("U014", "蒋六", "Android", "否"),
    ("U015", "沈七", "小程序", "否"),
    ("U016", "韩八", "H5", "否"),
    ("U017", "杨九", "iOS", "否"),
    ("U018", "朱十", "Android", "否"),
    ("U019", "秦一", "小程序", "否"),
    ("U020", "尤二", "H5", "否"),
]
for row in users:
    ws2.append(list(row))
style_header(ws2, len(h2))
for r in range(2, ws2.max_row + 1):
    for c in range(1, len(h2) + 1):
        cell = ws2.cell(row=r, column=c)
        cell.border = border
        cell.alignment = center
for i, w in enumerate([10, 12, 12, 14], start=1):
    ws2.column_dimensions[get_column_letter(i)].width = w
ws2.freeze_panes = "A2"

out = r"C:\Users\Z\Documents\deepseek-harness\default-workspace\learn\stage0\day04-excel-practice.xlsx"
wb.save(out)
print("saved:", out)

# ---------- 答案统计 ----------
from collections import Counter

c_status = Counter(r[5] for r in rows)
print("状态分布:", dict(c_status))

dup = [r for r in rows if r[5] == "重复"]
print("重复条数:", len(dup))
print("重复按日期:", Counter(r[4][:10] for r in dup))

user_map = {u[0]: u for u in users}
black_success = [r for r in rows if r[5] == "成功" and user_map.get(r[0], ("", "", "", "否"))[3] == "是"]
print("黑名单且成功:", len(black_success))
for r in black_success:
    print("   ", r)

missing = [r for r in rows if r[0] not in user_map]
print("查不到的用户:", len(missing))
for r in missing:
    print("   ", r[0])

ch_mismatch = [r for r in rows if r[0] in user_map and user_map[r[0]][2] != r[6]]
print("渠道不一致:", len(ch_mismatch))
for r in ch_mismatch:
    print("   ", r)
