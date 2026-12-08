import tkinter as tk, random, time, sys, math
root = None
h, a = [], []
# 暖心文案库，可自行修改
t = ["多喝水呀", "好好爱自己", "好好吃饭", "保持好心情", "我想你了", "顺顺利利", "别熬夜", "天凉了多穿衣服"]
t = [
    "多喝水呀",
    "好好爱自己",
    "好好吃饭",
    "保持好心情",
    "我想你了",
    "顺顺利利",
    "别熬夜",
    "天凉多穿衣",
    "记得想我",
    "每天都开心",
    "早点睡觉哦",
    "要照顾好自己",
    "今天也要开心",
    "你超棒的",
    "别太累啦",
    "记得吃早餐",
    "要天天开心",
    "万事皆顺意",
    "好运常伴你",
    "平安喜乐",
    "事事有回应",
    "所愿皆所得",
    "烦恼都走开",
    "每天有惊喜",
    "未来会更好",
    "做最好的自己",
    "永远有好运",
    "记得微笑呀",
    "不许不开心",
    "累了就休息",
    "别委屈自己",
    "要开心一点",
    "今天辛苦啦",
    "愿你有好梦",
    "保持热爱呀",
    "生活甜一点",
    "每天有盼头",
    "心想事就成",
    "愿你无忧愁",
    "记得爱自己",
    "你值得被爱",
    "一切都会好",
    "每天都顺心",
    "记得吃好点",
    "愿你常欢喜",
    "岁岁皆平安",
    "好运正在来",
    "想你每一天",
    "给你小心心",
    "永远支持你",
    "别怕有明天",
    "要好好生活",
    "愿你常快乐",
    "每天都闪耀",
    "做个好梦呀",
    "希望你开心",
    "你很重要呀",
    "一直都想你"
]
# 弹窗背景色，可自行修改
c = ["pink", "lightblue", "lightgreen", "lemonchiffon", "hotpink", "skyblue"]


def g(n, w, h):
    """生成爱心轮廓的坐标点"""
    p = []
    for i in range(n):
        th = i / n * 2 * math.pi
        # 经典爱心参数方程
        x = 16 * math.sin(th) ** 3
        y = 13 * math.cos(th) - 5 * math.cos(2 * th) - 2 * math.cos(3 * th) - math.cos(4 * th)
        # 坐标适配屏幕，避免窗口超出屏幕
        sx = int(w / 2 + x * 20 - 50)
        sy = int(h / 2 - y * 20 - 80)
        p.append((max(0, min(sx, w - 150)), max(0, min(sy, h - 60))))
    return p


exit_requested = False

def close_all(event=None):
    global exit_requested
    exit_requested = True

    for window in h + a:
        try:
            window.destroy()
        except tk.TclError:
            pass

    try:
        root.destroy()
    except tk.TclError:
        pass

def wx(x, y, tip=None, is_h=True):
    """创建单个弹窗窗口"""
    w = tk.Toplevel()
    # 窗口大小与位置
    w.geometry(f"150x60+{x}+{y}")
    w.title("提示")
    # 窗口置顶，避免被遮挡
    w.attributes('-topmost', 1)
    # 随机文案+随机背景色
    tk.Label(w, text=tip or random.choice(t), bg=random.choice(c),
             font=("微软雅黑", 14), width=20, height=3).pack()
    # 绑定空格键：一键关闭所有窗口并退出程序
    # w.bind('<space>', lambda e: [_.destroy() for _ in h + a] or sys.exit())
    w.bind('<space>', close_all)
    return w


def w():
    """主程序逻辑"""
    # 隐藏主窗口，仅显示弹窗
    global root
    root = tk.Tk()
    r = root

    r.withdraw()
    # 获取屏幕分辨率
    sw, sh = r.winfo_screenwidth(), r.winfo_screenheight()
    n = 100  # 爱心窗口数量，可调整
    # 1. 生成爱心形状的弹窗
    for i, (x, y) in enumerate(g(n, sw, sh)):
        if exit_requested:
            return
        # 最后一个窗口显示专属文案，可自行修改
        w = wx(x, y, "充实自己" if i == n - 1 else None)
        h.append(w)
        r.update()
        time.sleep(0.03)  # 控制爱心成型速度
    # 2. 停留1秒后关闭爱心窗口
    time.sleep(1)
    [_.destroy() for _ in h if isinstance(_, tk.Toplevel) and _.winfo_exists()]
    # 3. 生成满屏随机弹窗
    for _ in range(sw // 150 * sh // 40 + 50):
        x, y = random.randint(0, sw - 150), random.randint(0, sh - 60)
        w = wx(x, y, is_h=False)
        a.append(w)
        r.update()
        time.sleep(0.005)  # 控制满屏弹窗出现速度
    # 4. 停留10秒后，依次关闭满屏弹窗
    time.sleep(4)
    total_time = 1.0
    num_windows = len(a)
    if num_windows > 0:
        interval = total_time / num_windows
        for window in a:
            if exit_requested:
                return

            try:
                window.destroy()
            except tk.TclError:
                pass
            if isinstance(window, tk.Toplevel) and window.winfo_exists():
                window.destroy()
            r.update()
            time.sleep(interval)
    # 保持主循环
    r.destroy()


if __name__ == "__main__":
    w()
