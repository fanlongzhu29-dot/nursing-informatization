from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path("ppt_images")
OUT.mkdir(exist_ok=True)

W, H = 1920, 1080
FONT_REG = r"C:\Windows\Fonts\msyh.ttc"
FONT_BOLD = r"C:\Windows\Fonts\msyhbd.ttc"
FONT_LIGHT = r"C:\Windows\Fonts\msyhl.ttc"

COLORS = {
    "deep": (22, 67, 78),
    "teal": (32, 132, 127),
    "gold": (199, 151, 62),
    "ink": (38, 49, 53),
    "muted": (99, 115, 121),
    "line": (216, 226, 226),
    "white": (255, 255, 255),
    "soft": (246, 249, 248),
}


def font(size, bold=False, light=False):
    return ImageFont.truetype(FONT_BOLD if bold else (FONT_LIGHT if light else FONT_REG), size)


def draw_round(draw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def text_size(draw, text, fnt):
    bbox = draw.textbbox((0, 0), text, font=fnt)
    return bbox[2] - bbox[0], bbox[3] - bbox[1]


def wrap_cn(draw, text, fnt, max_width):
    lines = []
    for para in text.split("\n"):
        current = ""
        for ch in para:
            if text_size(draw, current + ch, fnt)[0] <= max_width:
                current += ch
            else:
                if current:
                    lines.append(current)
                current = ch
        if current:
            lines.append(current)
    return lines


def draw_wrapped(draw, xy, text, fnt, fill, max_width, line_gap=12):
    x, y = xy
    for line in wrap_cn(draw, text, fnt, max_width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + line_gap
    return y


def footer(draw, num):
    draw.text((92, 1008), "护理信息化赋能护理质量安全与管理效能提升", font=font(25), fill=(124, 139, 142))
    draw.text((1748, 1008), f"{num:02d} / 04", font=font(25, bold=True), fill=COLORS["teal"])


def slide_1():
    img = Image.new("RGB", (W, H), COLORS["deep"])
    d = ImageDraw.Draw(img)
    for radius in range(380, 1200, 120):
        d.ellipse((W - radius // 2, -radius // 3, W + radius, radius), outline=(42, 91, 101), width=2)
    draw_round(d, (90, 82, 445, 134), 26, (238, 246, 244))
    d.text((122, 94), "中层干部会｜护理板块", font=font(28, bold=True), fill=COLORS["deep"])
    d.text((92, 235), "以信息化支撑", font=font(62, bold=True), fill=(236, 245, 243))
    d.text((92, 318), "护理质量安全和服务效能提升", font=font(62, bold=True), fill=(236, 245, 243))
    d.rectangle((94, 432, 258, 442), fill=COLORS["gold"])
    draw_wrapped(
        d,
        (94, 492),
        "护理信息化不是单纯“上系统”，而是把关键流程管起来、把风险节点控起来、把护理数据用起来。",
        font(34),
        (230, 240, 238),
        1020,
        18,
    )
    cards = [
        ("流程闭环", "高频高风险护理流程可追踪、可提醒、可评价"),
        ("风险可控", "身份识别、用药、输血、标本采集等关键节点前移预警"),
        ("数据赋能", "把日常记录转化为质量改进和管理决策依据"),
    ]
    x = 92
    for title, body in cards:
        draw_round(d, (x, 720, x + 535, 900), 20, (245, 249, 248))
        d.text((x + 34, 750), title, font=font(34, bold=True), fill=COLORS["deep"])
        draw_wrapped(d, (x + 34, 806), body, font(25), COLORS["muted"], 455, 10)
        x += 575
    d.text((92, 1002), "从单项功能建设进入“流程闭环、数据赋能、协同治理”阶段", font=font(28, bold=True), fill=(224, 238, 235))
    img.save(OUT / "01_定位.png")


def slide_2():
    img = Image.new("RGB", (W, H), COLORS["soft"])
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 120), fill=COLORS["deep"])
    d.text((90, 34), "已有基础：重点场景已形成数字化闭环", font=font(44, bold=True), fill=COLORS["white"])
    stats = [
        ("80", "个科室", "PDA移动护理覆盖"),
        ("95%", "左右", "输液执行率稳定"),
        ("50+", "病区", "取消纸质输液卡/重复签字"),
    ]
    x = 90
    for num, unit, label in stats:
        draw_round(d, (x, 182, x + 520, 420), 18, COLORS["white"], COLORS["line"], 2)
        num_font = font(76, bold=True)
        d.text((x + 42, 220), num, font=num_font, fill=COLORS["teal"])
        d.text((x + 42 + text_size(d, num, num_font)[0] + 12, 260), unit, font=font(31, bold=True), fill=COLORS["gold"])
        d.text((x + 44, 340), label, font=font(29, bold=True), fill=COLORS["ink"])
        x += 565
    d.text((92, 500), "已形成闭环的核心场景", font=font(34, bold=True), fill=COLORS["deep"])
    steps = ["输液执行", "输血核对", "标本采集", "不良事件上报", "病历质控推进"]
    x = 94
    for i, step in enumerate(steps):
        draw_round(d, (x, 575, x + 295, 675), 50, (228, 242, 238), COLORS["teal"], 2)
        d.text((x + 37, 606), step, font=font(28, bold=True), fill=COLORS["deep"])
        if i < len(steps) - 1:
            d.line((x + 305, 625, x + 354, 625), fill=COLORS["gold"], width=5)
            d.polygon([(x + 354, 625), (x + 338, 615), (x + 338, 635)], fill=COLORS["gold"])
        x += 350
    draw_round(d, (90, 780, 1830, 940), 18, COLORS["white"], COLORS["line"], 2)
    d.text((132, 812), "管理价值", font=font(32, bold=True), fill=COLORS["gold"])
    draw_wrapped(
        d,
        (132, 865),
        "这些基础工作的价值，不在于系统数量，而在于减少重复劳动、降低人为差错、提升过程监管能力。",
        font(32),
        COLORS["ink"],
        1580,
        16,
    )
    footer(d, 2)
    img.save(OUT / "02_成效.png")


def slide_3():
    img = Image.new("RGB", (W, H), COLORS["white"])
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, 32, H), fill=COLORS["deep"])
    d.text((92, 70), "当前短板：问题集中在合规、覆盖和协同落地", font=font(46, bold=True), fill=COLORS["deep"])
    d.text((94, 140), "不是单个系统问题，而是全流程治理能力需要继续打通", font=font(27), fill=COLORS["muted"])
    cols = [
        ("01", "合规无纸化仍需突破", "护理病历仍存在纸质和电子双轨运行；患者签名、CA认证、电子归档路径是主要堵点。", "8月后结合内控流程重点推进"),
        ("02", "关键场景闭环仍有断点", "PDA在门急诊、手术室、感染科等场景未完全覆盖；移动护士站配置不均衡。", "围手术期系统与设备配置需同步推进"),
        ("03", "跨部门项目落地仍需加速", "Docare扩展、失禁性皮炎系统、培训系统、质控平板涉及预算、合同、采购、供应商协同。", "需多部门共同打通"),
    ]
    x = 90
    for idx, title, body, tag in cols:
        draw_round(d, (x, 235, x + 545, 855), 20, COLORS["soft"], COLORS["line"], 2)
        d.text((x + 38, 270), idx, font=font(42, bold=True), fill=COLORS["gold"])
        d.text((x + 38, 340), title, font=font(33, bold=True), fill=COLORS["deep"])
        d.rectangle((x + 38, 404, x + 175, 412), fill=COLORS["teal"])
        draw_wrapped(d, (x + 38, 455), body, font(28), COLORS["ink"], 465, 14)
        draw_round(d, (x + 38, 748, x + 500, 812), 18, (245, 238, 222))
        draw_wrapped(d, (x + 64, 762), tag, font(23, bold=True), COLORS["deep"], 410, 8)
        x += 590
    footer(d, 3)
    img.save(OUT / "03_短板.png")


def slide_4():
    img = Image.new("RGB", (W, H), COLORS["soft"])
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 150), fill=COLORS["deep"])
    d.text((90, 48), "下一阶段：重点抓好“三个转变”", font=font(50, bold=True), fill=COLORS["white"])
    d.text((92, 178), "目标：真正服务临床、服务管理、服务患者", font=font(31, bold=True), fill=COLORS["teal"])
    items = [
        ("从“系统上线”\n转向“流程闭环”", "推进围手术期管理系统，补齐手术室交接、手术核查等闭环；继续攻坚门急诊PDA、移动护士站配置和随访系统需求梳理。"),
        ("从“电子替代”\n转向“合规无纸化”", "以CA认证、电子签名、统一归档模板、专科表单改造为重点，减少纸电双轨，真正减轻护士负担。"),
        ("从“数据记录”\n转向“管理应用”", "完善不良事件分析、护理病历质控、护理敏感指标提取、质控数据汇总，让数据服务质量改进和管理决策。"),
    ]
    y = 270
    for i, (title, body) in enumerate(items, 1):
        draw_round(d, (92, y, 1828, y + 170), 18, COLORS["white"], COLORS["line"], 2)
        draw_round(d, (132, y + 42, 206, y + 116), 37, COLORS["teal"])
        d.text((154, y + 54), str(i), font=font(34, bold=True), fill=COLORS["white"])
        draw_wrapped(d, (250, y + 35), title, font(32, bold=True), COLORS["deep"], 385, 8)
        draw_wrapped(d, (700, y + 42), body, font(28), COLORS["ink"], 1010, 12)
        y += 205
    draw_round(d, (92, 910, 1828, 1000), 20, COLORS["deep"])
    d.text((152, 934), "从“能用”走向“好用”，从“有数据”走向“用数据”。", font=font(38, bold=True), fill=COLORS["white"])
    d.text((1690, 1018), "04 / 04", font=font(25, bold=True), fill=COLORS["teal"])
    img.save(OUT / "04_下一步.png")


if __name__ == "__main__":
    slide_1()
    slide_2()
    slide_3()
    slide_4()
    for path in sorted(OUT.glob("*.png")):
        print(path.resolve())
