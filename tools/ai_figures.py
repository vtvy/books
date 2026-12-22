"""Vẽ các hình SVG cho cuốn AI qua thí nghiệm (bản Việt và bản Anh).

Chạy: python -X utf8 tools/ai_figures.py
Hình được ghi vào manuscripts/<sách>/hinh/ và khai báo trong "assets" của manifest.
"""
from math import exp, log, log10
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = {"vi": ROOT / "manuscripts" / "ai-qua-thi-nghiem" / "hinh",
       "en": ROOT / "manuscripts" / "en-ai-through-experiments" / "hinh"}

SURFACE, INK, MUTED, GRID = "#fffefa", "#24233a", "#524e63", "#ded8d1"
S1, S2, S3 = "#257de0", "#f47230", "#00b894"
BLUES = ["#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]
FONT = "system-ui, -apple-system, 'Segoe UI', Roboto, 'Noto Sans', sans-serif"
W, H = 720, 400


def num(x, lang, digits=2):
    text = f"{x:,.{digits}f}"
    return text.replace(",", "_").replace(".", ",").replace("_", ".") if lang == "vi" else text


def esc(text):
    return str(text).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Svg:
    def __init__(self, title, width=W, height=H):
        self.width, self.height, self.parts = width, height, []
        self.title = title

    def add(self, item):
        self.parts.append(item)

    def text(self, x, y, value, size=14, color=INK, anchor="start", weight=400, italic=False):
        style = ' font-style="italic"' if italic else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}" '
                 f'font-weight="{weight}"{style}>{esc(value)}</text>')

    def line(self, x1, y1, x2, y2, color=GRID, width=1, dash=None, marker=None):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        extra += f' marker-end="url(#{marker})"' if marker else ""
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" '
                 f'stroke-width="{width}"{extra}/>')

    def path(self, points, color, width=2, dash=None):
        d = " ".join(f"{'M' if i == 0 else 'L'}{x:.1f},{y:.1f}" for i, (x, y) in enumerate(points))
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" '
                 f'stroke-linejoin="round" stroke-linecap="round"{extra}/>')

    def dot(self, x, y, color, r=4.5):
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}" stroke="{SURFACE}" stroke-width="2"/>')

    def rect(self, x, y, w, h, fill, rx=4, stroke=None):
        extra = f' stroke="{stroke}" stroke-width="1.5"' if stroke else ""
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"{extra}/>')

    def save(self, path):
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.width} {self.height}" '
                f'width="{self.width}" height="{self.height}" role="img" font-family="{FONT}">\n'
                f'<title>{esc(self.title)}</title>\n'
                '<defs>'
                f'<marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{MUTED}"/></marker>'
                f'<marker id="arrow-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{S1}"/></marker>'
                f'<marker id="arrow-orange" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{S2}"/></marker>'
                '<pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
                f'<rect width="8" height="8" fill="#f6f2ee"/><line x1="0" y1="0" x2="0" y2="8" stroke="{GRID}" stroke-width="3"/></pattern>'
                '</defs>\n'
                f'<rect width="{self.width}" height="{self.height}" fill="{SURFACE}"/>\n')
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(head + "\n".join(self.parts) + "\n</svg>\n", encoding="utf-8", newline="\n")


class Plot:
    """Khung trục cho biểu đồ đường: lề, lưới mờ, nhãn trục."""

    def __init__(self, svg, x0, x1, y0, y1, left=72, right=150, top=84, bottom=64, xlog=False, ylog=False):
        self.svg, self.xlog, self.ylog = svg, xlog, ylog
        self.x0, self.x1 = (log10(x0), log10(x1)) if xlog else (x0, x1)
        self.y0, self.y1 = (log10(y0), log10(y1)) if ylog else (y0, y1)
        self.left, self.right = left, svg.width - right
        self.top, self.bottom = top, svg.height - bottom

    def px(self, x):
        x = log10(x) if self.xlog else x
        return self.left + (x - self.x0) / (self.x1 - self.x0) * (self.right - self.left)

    def py(self, y):
        y = log10(y) if self.ylog else y
        return self.bottom - (y - self.y0) / (self.y1 - self.y0) * (self.bottom - self.top)

    def axes(self, xticks, yticks, xlabel, ylabel):
        s = self.svg
        for value, label in yticks:
            y = self.py(value)
            s.line(self.left, y, self.right, y, GRID)
            s.text(self.left - 8, y + 4, label, 12, MUTED, "end")
        for value, label in xticks:
            x = self.px(value)
            s.line(x, self.bottom, x, self.bottom + 5, MUTED)
            s.text(x, self.bottom + 20, label, 12, MUTED, "middle")
        s.line(self.left, self.bottom, self.right, self.bottom, MUTED)
        s.text((self.left + self.right) / 2, self.bottom + 44, xlabel, 13, MUTED, "middle")
        s.text(self.left - 56, self.top - 30, ylabel, 13, MUTED)


def header(svg, title, note=None):
    svg.text(24, 30, title, 16, INK, weight=650)
    if note:
        svg.text(svg.width - 24, 30, note, 12, MUTED, "end", italic=True)


T = {
    "sim": {"vi": "Số liệu giả lập", "en": "Simulated data"},
    "illus": {"vi": "Đường minh họa, không phải số đo thật", "en": "Illustrative curve, not real measurements"},
}


def fig_activation(lang):
    vi = lang == "vi"
    s = Svg("Ba hàm kích hoạt: bậc thang, sigmoid và ReLU" if vi else "Three activation functions: step, sigmoid and ReLU")
    header(s, "Ba hàm kích hoạt" if vi else "Three activation functions")
    p = Plot(s, -3, 3, 0, 2)
    p.axes([(v, num(v, lang, 0)) for v in range(-3, 4)], [(v, num(v, lang, 1)) for v in (0, 0.5, 1, 1.5, 2)],
           "z = tổng có trọng số + độ lệch" if vi else "z = weighted sum + bias", "f(z)")
    zs = [i / 50 for i in range(-150, 151)]
    p.svg.path([(p.px(z), p.py(1.0 if z >= 0 else 0.0)) for z in zs if z < 0] + [(p.px(0), p.py(0)), (p.px(0), p.py(1)), (p.px(3), p.py(1))], S2)
    p.svg.path([(p.px(z), p.py(1 / (1 + exp(-z)))) for z in zs], S1)
    p.svg.path([(p.px(z), p.py(max(0.0, z))) for z in zs if z <= 2], S3)
    s.text(p.right + 10, p.py(0.95) + 14, "sigmoid", 13, INK)
    s.text(p.right + 10, p.py(1.0) - 6, "bậc thang" if vi else "step", 13, INK)
    s.text(p.px(2) + 10, p.py(2) + 4, "ReLU", 13, INK)
    for z, value, label in [(0, 0.5, "σ(0) = " + num(0.5, lang, 1)), (2, 1 / (1 + exp(-2)), "σ(2) ≈ " + num(0.881, lang, 3))]:
        s.dot(p.px(z), p.py(value), S1)
        s.text(p.px(z) + (-9 if z == 0 else 9), p.py(value) + (-10 if z == 0 else 18), label, 12, MUTED, "end" if z == 0 else "start")
    return s


def fig_backprop(lang):
    vi = lang == "vi"
    s = Svg("Lan truyền xuôi và lan truyền ngược trên một mạng nhỏ" if vi else "Forward and backward pass on a tiny network", 860, 330)
    header(s, "Một bước xuôi, một bước ngược" if vi else "One forward pass, one backward pass")
    boxes = [("x", "2", ""), ("z = w₁x", "1", "w₁ = " + num(0.5, lang, 1)), ("h = ReLU(z)", "1", ""),
             ("ŷ = w₂h", num(1.5, lang, 1), "w₂ = " + num(1.5, lang, 1)), ("L = (ŷ − y)²/2", num(0.125, lang, 3), "y = 2")]
    grads = ["", "∂L/∂z = −" + num(0.75, lang, 2), "∂L/∂h = −" + num(0.75, lang, 2), "∂L/∂ŷ = −" + num(0.5, lang, 1), ""]
    weight_grads = ["", "∂L/∂w₁ = −" + num(1.5, lang, 1), "", "∂L/∂w₂ = −" + num(0.5, lang, 1), ""]
    width, gap, y = 140, 34, 96
    xs = [24 + i * (width + gap) for i in range(5)]
    s.text(24, 70, "Lan truyền xuôi (xanh): tính giá trị từ trái sang phải" if vi else "Forward pass (blue): compute values left to right", 13, INK)
    for x, (name, value, note), g, wg in zip(xs, boxes, grads, weight_grads):
        s.rect(x, y, width, 84, "#f6f2ee", 6, GRID)
        s.text(x + width / 2, y + 24, name, 13, INK, "middle")
        s.text(x + width / 2, y + 50, "= " + value, 16, INK, "middle", 650)
        if note:
            s.text(x + width / 2, y + 72, note, 12, MUTED, "middle")
        if g:
            s.text(x + width / 2, y + 140, g, 13, INK, "middle")
        if wg:
            s.text(x + width / 2, y + 164, wg, 13, INK, "middle", 650)
    for i in range(4):
        x1, x2 = xs[i] + width, xs[i + 1]
        s.line(x1 + 3, y + 28, x2 - 3, y + 28, S1, 2, marker="arrow-blue")
        s.line(x2 - 3, y + 58, x1 + 3, y + 58, S2, 2, marker="arrow-orange")
    s.text(24, y + 206, "Lan truyền ngược (cam): nhân các đạo hàm từ phải sang trái, theo quy tắc dây chuyền" if vi
           else "Backward pass (orange): multiply derivatives right to left, by the chain rule", 13, INK)
    s.text(24, y + 228, "Dòng đậm là gradient của hai trọng số, dùng để cập nhật chúng." if vi
           else "The bold lines are the gradients of the two weights, used to update them.", 12, MUTED)
    return s


def fig_attention(lang):
    vi = lang == "vi"
    tokens = ["con", "mèo", "ngủ"] if vi else ["the", "cat", "sleeps"]
    weights = [[1.0, None, None], [0.330, 0.670, None], [0.045, 0.768, 0.187]]
    s = Svg("Trọng số attention có mặt nạ nhân quả cho ba token" if vi else "Causal attention weights for three tokens", W, 430)
    header(s, "Mỗi token nhìn các token trước nó" if vi else "Each token looks at the tokens before it")
    cell, x0, y0 = 92, 190, 90
    s.text(x0 + 1.5 * cell, y0 - 14, "token được nhìn (key)" if vi else "token looked at (key)", 13, MUTED, "middle")
    s.text(x0 - 110, y0 + 1.5 * cell + 4, "token đang đọc" if vi else "reading token", 13, MUTED, "middle")
    s.text(x0 - 110, y0 + 1.5 * cell + 22, "(query)", 13, MUTED, "middle")
    for j, tok in enumerate(tokens):
        s.text(x0 + j * cell + cell / 2, y0 + 3 * cell + 22, tok, 14, INK, "middle", 650)
        s.text(x0 - 12, y0 + j * cell + cell / 2 + 5, tok, 14, INK, "end", 650)
    for i, row in enumerate(weights):
        for j, w in enumerate(row):
            x, y = x0 + j * cell + 1, y0 + i * cell + 1
            if w is None:
                s.rect(x, y, cell - 2, cell - 2, "url(#hatch)", 4)
                continue
            color = BLUES[min(6, int(w * 6.99))]
            s.rect(x, y, cell - 2, cell - 2, color, 4)
            s.text(x + cell / 2 - 1, y + cell / 2 + 6, num(w, lang, 3 if w < 1 else 0), 16, "#ffffff" if w > 0.45 else INK, "middle", 650)
    lx = x0 + 3 * cell + 30
    s.text(lx, y0 + 16, "Mỗi hàng cộng lại bằng 1." if vi else "Each row adds up to 1.", 13, INK)
    s.text(lx, y0 + 40, "Ô gạch chéo: token sau," if vi else "Hatched cells: later tokens,", 13, INK)
    s.text(lx, y0 + 58, "bị che (mặt nạ nhân quả)." if vi else "masked (causal mask).", 13, INK)
    s.text(lx, y0 + 90, "Màu đậm hơn = trọng số lớn hơn." if vi else "Darker = larger weight.", 13, MUTED)
    return s


def fig_context(lang):
    vi = lang == "vi"
    s = Svg("Chi phí attention tăng theo bình phương độ dài ngữ cảnh, bộ nhớ KV cache tăng tuyến tính" if vi
            else "Attention cost grows with the square of context length, KV cache memory grows linearly")
    header(s, "Ngữ cảnh dài gấp đôi, attention tốn gấp bốn" if vi else "Twice the context, four times the attention")
    ns = [1, 2, 4, 8, 16, 32]
    p = Plot(s, 1, 32, 1, 1024, xlog=True, ylog=True, right=200)
    p.axes([(n, f"{n}k") for n in ns], [(v, num(v, lang, 0) + "×") for v in (1, 4, 16, 64, 256, 1024)],
           "độ dài ngữ cảnh (token), thang log" if vi else "context length (tokens), log scale",
           "gấp bao nhiêu lần so với 1k (thang log)" if vi else "times the cost at 1k (log scale)")
    for values, color, label in [([n * n for n in ns], S1, "số điểm attention ∝ n²" if vi else "attention scores ∝ n²"),
                                 (ns, S2, "bộ nhớ KV cache ∝ n" if vi else "KV cache memory ∝ n")]:
        pts = [(p.px(n), p.py(v)) for n, v in zip(ns, values)]
        s.path(pts, color)
        for x, y in pts:
            s.dot(x, y, color)
        s.text(p.right + 10, pts[-1][1] + 4, label, 13, INK)
        s.text(pts[-1][0] - 8, pts[-1][1] - 12, num(values[-1], lang, 0) + "×", 12, MUTED, "end")
    return s


def fig_scaling(lang):
    vi = lang == "vi"
    s = Svg("Đường minh họa luật co giãn: loss giảm theo lũy thừa của lượng tính toán" if vi
            else "Illustrative scaling law: loss falls as a power of compute")
    header(s, "Mỗi lần tăng 10× tính toán, phần loss thừa giảm 29%" if vi else "Each 10× of compute cuts the excess loss by 29%", None)
    p = Plot(s, 1e18, 1e24, 1.5, 4.0, xlog=True, right=170, bottom=88)
    p.axes([(10 ** e, "10" + str(e).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))) for e in range(18, 25)], [(v, num(v, lang, 1)) for v in (1.5, 2.0, 2.5, 3.0, 3.5, 4.0)],
           "lượng tính toán khi huấn luyện (FLOP), thang log" if vi else "training compute (FLOP), log scale", "loss")
    loss = lambda c: 1.7 + 2.0 * (c / 1e18) ** -0.15
    cs = [10 ** (18 + i / 20) for i in range(121)]
    s.path([(p.px(c), p.py(loss(c))) for c in cs], S1)
    for e in range(18, 25):
        s.dot(p.px(10 ** e), p.py(loss(10 ** e)), S1)
    s.line(p.left, p.py(1.7), p.right, p.py(1.7), MUTED, 1.5, "6 4")
    s.text(p.right + 10, p.py(1.7) + 4, "mức sàn 1,7" if vi else "floor 1.7", 13, INK)
    s.text(p.right + 10, p.py(loss(1e24)) - 8, "loss", 13, INK)
    for e in (18, 21, 24):
        s.text(p.px(10 ** e) + (8 if e < 24 else -8), p.py(loss(10 ** e)) - 10, num(loss(10 ** e), lang, 2), 12, MUTED, "start" if e < 24 else "end")
    s.text(24, s.height - 12, T["illus"][lang], 12, MUTED, italic=True)
    return s


def fig_bradley_terry(lang):
    vi = lang == "vi"
    s = Svg("Xác suất người chấm chọn câu A theo chênh lệch điểm thưởng" if vi else "Probability that raters prefer answer A, by reward difference")
    header(s, "Chênh lệch điểm thưởng thành xác suất được chọn" if vi else "From reward difference to preference probability")
    p = Plot(s, -4, 4, 0, 1, right=60)
    p.axes([(v, num(v, lang, 0)) for v in range(-4, 5)], [(v, num(v * 100, lang, 0) + "%") for v in (0, 0.25, 0.5, 0.75, 1)],
           "r_A − r_B (chênh lệch điểm thưởng)" if vi else "r_A − r_B (reward difference)", "P(A được chọn)" if vi else "P(A preferred)")
    zs = [i / 25 for i in range(-100, 101)]
    s.path([(p.px(z), p.py(1 / (1 + exp(-z)))) for z in zs], S1)
    for z, label in [(1, "Δr = 1 → " + num(73.1, lang, 1) + "%"), (-1, "Δr = −1 → " + num(26.9, lang, 1) + "%"), (0.619, None)]:
        y = 1 / (1 + exp(-z))
        s.dot(p.px(z), p.py(y), S1 if label else S2)
        if label:
            s.text(p.px(z) + (12 if z > 0 else -12), p.py(y) + (18 if z > 0 else -10), label, 12, INK, "start" if z > 0 else "end")
    s.text(p.px(0.619) - 10, p.py(0.65) - 12, ("độ dài: Δr ≈ " + num(0.62, lang, 2) + " → 65%") if vi else ("length: Δr ≈ 0.62 → 65%"), 12, INK, "end")
    return s


def fig_reliability(lang):
    vi = lang == "vi"
    s = Svg("Biểu đồ độ tin cậy: độ chính xác thật thấp hơn mức tự tin" if vi else "Reliability diagram: real accuracy below stated confidence")
    header(s, "Mô hình tự tin hơn mức đúng thật" if vi else "The model is more confident than it is right", T["sim"][lang])
    p = Plot(s, 0.5, 1.0, 0.5, 1.0, right=190, bottom=88)
    p.axes([(v, num(v * 100, lang, 0) + "%") for v in (0.5, 0.6, 0.7, 0.8, 0.9, 1.0)], [(v, num(v * 100, lang, 0) + "%") for v in (0.5, 0.6, 0.7, 0.8, 0.9, 1.0)],
           "mức tự tin mô hình nêu" if vi else "confidence the model states", "tỷ lệ đúng thật" if vi else "actual accuracy")
    s.line(p.px(0.5), p.py(0.5), p.px(1.0), p.py(1.0), MUTED, 1.5, "6 4")
    s.text(p.right + 10, p.py(1.0) + 4, "hiệu chuẩn hoàn hảo" if vi else "perfect calibration", 13, INK)
    bins = [(0.55, 40, 22), (0.70, 50, 30), (0.85, 60, 42), (0.95, 50, 38)]
    pts = []
    for conf, n, ok in bins:
        acc = ok / n
        x, y = p.px(conf), p.py(acc)
        s.line(x, p.py(conf), x, y, S2, 2)
        pts.append((x, y))
        s.text(x + 9, y + 18, num(acc * 100, lang, 0) + "%", 12, INK)
    s.path(pts, S1)
    for x, y in pts:
        s.dot(x, y, S1, 5)
    s.text(p.right + 10, pts[-1][1] + 4, "mô hình" if vi else "model", 13, INK)
    s.text(24, s.height - 12, ("Đoạn cam: khoảng hụt giữa tự tin và đúng thật. ECE ≈ 0,12") if vi
           else "Orange segments: gap between confidence and accuracy. ECE ≈ 0.12", 12, MUTED)
    return s


def fig_recall(lang):
    vi = lang == "vi"
    s = Svg("Recall@k của bộ truy xuất theo số đoạn lấy về" if vi else "Retriever recall@k by number of chunks retrieved")
    header(s, "Lấy thêm đoạn thì tìm trúng nhiều hơn, nhưng chậm dần" if vi else "More chunks find more, with diminishing gains", T["sim"][lang])
    p = Plot(s, 1, 5, 0.5, 1.0, right=60)
    p.axes([(k, f"k = {k}") for k in range(1, 6)], [(v, num(v * 100, lang, 0) + "%") for v in (0.5, 0.6, 0.7, 0.8, 0.9, 1.0)],
           "số đoạn văn bản đưa vào prompt" if vi else "chunks put into the prompt", "recall@k")
    vals = [0.55, 0.70, 0.80, 0.85, 0.90]
    pts = [(p.px(k), p.py(v)) for k, v in zip(range(1, 6), vals)]
    s.path(pts, S1)
    for (x, y), v in zip(pts, vals):
        s.dot(x, y, S1, 5)
        s.text(x + (10 if v == vals[0] else 0), y + (16 if v == vals[0] else -14), num(v * 100, lang, 0) + "%", 12, INK, "start" if v == vals[0] else "middle")
    return s


def fig_agent_loop(lang):
    vi = lang == "vi"
    s = Svg("Vòng lặp của một agent: mô hình chọn công cụ, chương trình chạy công cụ, kết quả quay lại" if vi
            else "An agent loop: the model picks a tool, the program runs it, the result comes back", W, 380)
    header(s, "Vòng lặp agent" if vi else "The agent loop")
    nodes = {
        "goal": (24, 160, 140, "Mục tiêu" if vi else "Goal", "từ người dùng" if vi else "from the user"),
        "model": (210, 90, 170, "Mô hình" if vi else "Model", "đọc lịch sử, quyết định" if vi else "reads history, decides"),
        "tool": (480, 90, 216, "Chương trình chạy công cụ" if vi else "Program runs the tool", "tìm kiếm, đọc tệp, gọi API" if vi else "search, read files, call APIs"),
        "done": (210, 272, 170, "Trả lời" if vi else "Answer", "khi đủ thông tin" if vi else "when it has enough"),
    }
    for key, (x, y, w, title, sub) in nodes.items():
        s.rect(x, y, w, 62, "#f6f2ee", 6, S1 if key == "model" else GRID)
        s.text(x + w / 2, y + 26, title, 14, INK, "middle", 650)
        s.text(x + w / 2, y + 46, sub, 12, MUTED, "middle")
    s.line(164, 180, 207, 130, MUTED, 1.5, marker="arrow")
    s.line(382, 112, 477, 112, S1, 2, marker="arrow-blue")
    s.text(430, 82, "lệnh gọi (JSON)" if vi else "call (JSON)", 12, INK, "middle")
    s.add(f'<path d="M588,154 C588,222 384,222 366,157" fill="none" stroke="{S2}" stroke-width="2" marker-end="url(#arrow-orange)"/>')
    s.text(588, 232, "kết quả đưa vào lịch sử" if vi else "result added to history", 12, INK, "middle")
    s.line(270, 154, 270, 269, MUTED, 1.5, marker="arrow")
    s.text(262, 216, "đủ rồi" if vi else "done", 12, MUTED, "end")
    s.text(24, 364, "Mỗi vòng, toàn bộ lịch sử được gửi lại cho mô hình, nên số token tăng dần." if vi
           else "Each round, the whole history is sent to the model again, so token use keeps growing.", 12, MUTED)
    return s


def fig_chain(lang):
    vi = lang == "vi"
    s = Svg("Xác suất hoàn thành cả chuỗi bước khi mỗi bước thành công với xác suất p" if vi
            else "Probability of completing a chain of steps when each step succeeds with probability p")
    header(s, "Lỗi nhỏ ở mỗi bước cộng dồn qua chuỗi dài" if vi else "Small per-step errors compound over long chains")
    p = Plot(s, 0, 20, 0, 1, right=110)
    p.axes([(n, str(n)) for n in (0, 5, 10, 15, 20)], [(v, num(v * 100, lang, 0) + "%") for v in (0, 0.25, 0.5, 0.75, 1)],
           "số bước n" if vi else "number of steps n", "P(cả chuỗi đúng) = pⁿ" if vi else "P(whole chain right) = pⁿ")
    for prob, color in [(0.99, S1), (0.95, S2), (0.90, S3)]:
        pts = [(p.px(n), p.py(prob ** n)) for n in range(0, 21)]
        s.path(pts, color)
        s.dot(p.px(10), p.py(prob ** 10), color)
        s.text(p.px(10) + 8, p.py(prob ** 10) - 9, num(prob ** 10 * 100, lang, 0) + "%", 12, INK)
        s.text(p.right + 10, pts[-1][1] + 4, "p = " + num(prob, lang, 2), 13, INK)
    return s


def fig_injection(lang):
    vi = lang == "vi"
    s = Svg("Xác suất ít nhất một lần bị chèn lệnh thành công theo số trang độc hại agent đọc" if vi
            else "Probability of at least one successful injection by number of malicious pages read")
    header(s, "Rủi ro nhỏ mỗi lần, cộng dồn qua nhiều lần đọc" if vi else "A small risk each time adds up over many reads", T["sim"][lang])
    p = Plot(s, 0, 100, 0, 1, right=190)
    p.axes([(m, str(m)) for m in (0, 25, 50, 75, 100)], [(v, num(v * 100, lang, 0) + "%") for v in (0, 0.25, 0.5, 0.75, 1)],
           "số trang có lệnh chèn mà agent đọc" if vi else "malicious pages the agent reads", "P(ít nhất một lần thành công)" if vi else "P(at least one success)")
    for q, color, label in [(0.02, S2, "không có bước xác nhận" if vi else "no confirmation step"),
                            (0.002, S1, "có bước xác nhận" if vi else "with confirmation step")]:
        pts = [(p.px(m), p.py(1 - (1 - q) ** m)) for m in range(0, 101)]
        s.path(pts, color)
        s.dot(p.px(50), p.py(1 - (1 - q) ** 50), color)
        s.text(p.px(50) + 8, p.py(1 - (1 - q) ** 50) - 9, num((1 - (1 - q) ** 50) * 100, lang, 1) + "%", 12, INK)
        s.text(p.right + 10, pts[-1][1] + 4, label, 13, INK)
    return s


def fig_funnel(lang):
    vi = lang == "vi"
    s = Svg("Tỷ lệ hội thoại còn đúng sau từng khâu của bot hỗ trợ khách hàng" if vi
            else "Share of conversations still correct after each stage of the support bot", W, 300)
    header(s, "Ba khâu, mỗi khâu làm rơi một phần" if vi else "Three stages, each loses a share", T["sim"][lang])
    stages = [("Truy xuất đúng tài liệu" if vi else "Right document retrieved", 0.90, ""),
              ("+ trả lời đúng theo tài liệu" if vi else "+ answer faithful to it", 0.90 * 0.92, "× 92%"),
              ("+ gọi công cụ đúng" if vi else "+ correct tool call", 0.90 * 0.92 * 0.97, "× 97%")]
    left, right, y = 250, 640, 70
    for name, value, step in stages:
        s.text(left - 12, y + 22, name, 13, INK, "end")
        s.rect(left, y + 4, right - left, 26, "#eef4fc", 4)
        s.rect(left, y + 4, (right - left) * value, 26, S1, 4)
        s.text(left + (right - left) * value - 8, y + 22, num(value * 100, lang, 1) + "%", 13, "#ffffff", "end", 650)
        s.text(right + 10, y + 22, step, 12, MUTED)
        y += 52
    s.text(24, s.height - 20, ("Tỷ lệ đúng cả chuỗi là tích các khâu: 0,90 × 0,92 × 0,97 ≈ 0,803." if vi
                               else "The whole-chain rate is the product of the stages: 0.90 × 0.92 × 0.97 ≈ 0.803."), 12, MUTED)
    return s


def lines_chart(svg, plot, series, label_at_end=True):
    for points, color, label in series:
        pts = [(plot.px(x), plot.py(y)) for x, y in points]
        svg.path(pts, color)
        if label_at_end and label:
            svg.text(plot.right + 10, pts[-1][1] + 4, label, 13, INK)


def fig_moe(lang):
    vi = lang == "vi"
    s = Svg("Tổng số tham số và số tham số hoạt động cho mỗi token của hai mô hình mixture of experts" if vi
            else "Total and active parameters per token for two mixture-of-experts models", W, 300)
    header(s, "Giữ nhiều tham số, mỗi token chỉ dùng một phần" if vi else "Many parameters stored, a few used per token")
    rows = [("Mixtral 8x7B", 47, 13), ("DeepSeek-V3", 671, 37)]
    left, right, y, top = 150, 620, 80, 700
    for name, total, active in rows:
        s.text(left - 12, y + 30, name, 14, INK, "end", 650)
        s.rect(left, y + 6, (right - left) * total / top, 22, "#cce3fd", 4)
        s.text(left + (right - left) * total / top + 8, y + 22, (f"tổng {total} tỷ" if vi else f"{total}B total"), 12, INK)
        s.rect(left, y + 32, max(3, (right - left) * active / top), 22, S1, 4)
        s.text(left + (right - left) * active / top + 8, y + 48,
               (f"hoạt động {active} tỷ ({num(active / total * 100, lang, 1)}%)" if vi else f"{active}B active ({num(active / total * 100, lang, 1)}%)"), 12, INK)
        y += 90
    s.text(24, s.height - 20, "Xanh nhạt: tham số phải nạp vào bộ nhớ. Xanh đậm: tham số tính cho mỗi token." if vi
           else "Light blue: parameters held in memory. Dark blue: parameters computed for each token.", 12, MUTED)
    return s


def fig_speculative(lang):
    vi = lang == "vi"
    s = Svg("Số token kỳ vọng mỗi lần kiểm của giải mã suy đoán theo tỷ lệ chấp nhận" if vi
            else "Expected tokens per verification step in speculative decoding, by acceptance rate")
    header(s, "Mô hình nháp càng hay đoán trúng, càng nhanh" if vi else "The better the draft guesses, the bigger the gain")
    p = Plot(s, 0, 0.95, 1, 7, right=110)
    p.axes([(a, num(a, lang, 1)) for a in (0, 0.2, 0.4, 0.6, 0.8)], [(v, num(v, lang, 0)) for v in range(1, 8)],
           "tỷ lệ chấp nhận α của token nháp" if vi else "acceptance rate α of draft tokens",
           "token mỗi lần mô hình lớn chạy" if vi else "tokens per run of the large model")
    f = lambda a, g: (1 - a ** (g + 1)) / (1 - a)
    for g, color in [(8, S1), (4, S2), (2, S3)]:
        pts = [(a / 100, f(a / 100, g)) for a in range(0, 96)]
        lines_chart(s, p, [(pts, color, f"γ = {g}")])
    s.dot(p.px(0.8), p.py(f(0.8, 4)), S2)
    s.line(p.px(0.55), p.py(5.3), p.px(0.8) - 4, p.py(f(0.8, 4)) - 4, MUTED, 1)
    s.text(p.px(0.55) - 4, p.py(5.3) - 6, "α = " + num(0.8, lang, 1) + ", γ = 4 → " + num(3.36, lang, 2), 12, INK, "end")
    return s


def fig_decay(lang):
    vi = lang == "vi"
    s = Svg("Trọng số còn lại của một đầu vào sau k bước trong mô hình hồi quy trạng thái" if vi
            else "Weight left on an input after k steps in a recurrent state model")
    header(s, "Trạng thái cố định thì ký ức cũ mờ dần" if vi else "A fixed-size state lets old memories fade")
    p = Plot(s, 0, 200, 0, 1, right=110)
    p.axes([(k, str(k)) for k in (0, 50, 100, 150, 200)], [(v, num(v * 100, lang, 0) + "%") for v in (0, 0.25, 0.5, 0.75, 1)],
           "số bước k từ lúc đọc đầu vào" if vi else "steps k since the input was read", "trọng số còn lại aᵏ" if vi else "weight left aᵏ")
    for a, color in [(0.999, S1), (0.99, S2), (0.9, S3)]:
        lines_chart(s, p, [([(k, a ** k) for k in range(0, 201)], color, "a = " + num(a, lang, 3 if a > 0.99 else 2))])
    s.dot(p.px(50), p.py(0.99 ** 50), S2)
    s.text(p.px(50) + 8, p.py(0.99 ** 50) - 10, num(0.605 * 100, lang, 0) + "%", 12, INK)
    return s


def fig_vote(lang):
    vi = lang == "vi"
    s = Svg("Độ đúng của bỏ phiếu đa số theo số lần lấy mẫu" if vi else "Accuracy of majority voting by number of samples")
    header(s, "Bỏ phiếu chỉ giúp khi mỗi lần đúng quá nửa" if vi else "Voting helps only if each sample is right over half the time")
    p = Plot(s, 1, 31, 0, 1, right=110)
    p.axes([(n, str(n)) for n in (1, 5, 11, 15, 21, 31)], [(v, num(v * 100, lang, 0) + "%") for v in (0, 0.25, 0.5, 0.75, 1)],
           "số lần lấy mẫu (lẻ)" if vi else "number of samples (odd)", "P(đa số đúng)" if vi else "P(majority right)")
    from math import comb
    maj = lambda q, n: sum(comb(n, k) * q ** k * (1 - q) ** (n - k) for k in range(n // 2 + 1, n + 1))
    ns = list(range(1, 32, 2))
    for q, color in [(0.6, S1), (0.5, MUTED), (0.4, S2)]:
        pts = [(n, maj(q, n)) for n in ns]
        lines_chart(s, p, [(pts, color, "p = " + num(q, lang, 1))])
        for n, v in pts:
            if n in (5, 15):
                s.dot(p.px(n), p.py(v), color)
                s.text(p.px(n) + 6, p.py(v) - 9, num(v * 100, lang, 0) + "%", 12, INK)
    return s


def fig_clip(lang):
    vi = lang == "vi"
    imgs = ["ảnh mèo", "ảnh chó", "ảnh xe"] if vi else ["cat photo", "dog photo", "car photo"]
    caps = ["“một con mèo”", "“một con chó”", "“một chiếc xe”"] if vi else ["“a cat”", "“a dog”", "“a car”"]
    probs = [[0.954, 0.017, 0.029], [0.074, 0.899, 0.027], [0.063, 0.171, 0.766]]
    s = Svg("Xác suất ghép ảnh với chú thích trong một lô ba cặp của CLIP" if vi else "Image-caption matching probabilities in a CLIP batch of three pairs", W, 430)
    header(s, "Mỗi ảnh phải tìm đúng chú thích của nó" if vi else "Each image must find its own caption")
    cell, x0, y0 = 100, 200, 90
    s.text(x0 + 1.5 * cell, y0 - 14, "chú thích" if vi else "caption", 13, MUTED, "middle")
    for j, c in enumerate(caps):
        s.text(x0 + j * cell + cell / 2, y0 + 3 * cell + 22, c, 13, INK, "middle", 650)
    for i, im in enumerate(imgs):
        s.text(x0 - 12, y0 + i * cell + cell / 2 + 5, im, 13, INK, "end", 650)
        for j in range(3):
            w = probs[i][j]
            x, y = x0 + j * cell + 1, y0 + i * cell + 1
            s.rect(x, y, cell - 2, cell - 2, BLUES[min(6, int(w * 6.99))], 4)
            s.text(x + cell / 2 - 1, y + cell / 2 + 6, num(w, lang, 3), 16, "#ffffff" if w > 0.45 else INK, "middle", 650)
    lx = x0 + 3 * cell + 30
    s.text(lx, y0 + 16, "Softmax theo từng hàng." if vi else "Softmax along each row.", 13, INK)
    s.text(lx, y0 + 40, "Huấn luyện đẩy đường chéo" if vi else "Training pushes the diagonal", 13, INK)
    s.text(lx, y0 + 58, "lên gần 1." if vi else "towards 1.", 13, INK)
    s.text(lx, y0 + 90, "Số liệu giả lập." if vi else "Simulated data.", 12, MUTED, italic=True)
    return s


def fig_diffusion(lang):
    vi = lang == "vi"
    s = Svg("Phần tín hiệu và phần nhiễu theo bước t trong lịch trình nhiễu tuyến tính của DDPM" if vi
            else "Signal and noise shares by step t in the linear DDPM noise schedule")
    header(s, "Ảnh chìm dần vào nhiễu qua 1.000 bước" if vi else "The image sinks into noise over 1,000 steps")
    p = Plot(s, 0, 1000, 0, 1, right=130)
    p.axes([(t_, num(t_, lang, 0)) for t_ in (0, 250, 500, 750, 1000)], [(v, num(v, lang, 2)) for v in (0, 0.25, 0.5, 0.75, 1)],
           "bước t" if vi else "step t", "hệ số" if vi else "coefficient")
    from math import sqrt
    ab, c = [], 1.0
    for i in range(1000):
        c *= 1 - (1e-4 + (0.02 - 1e-4) * i / 999)
        ab.append(c)
    ts = list(range(0, 1001, 5))
    sig = [(t_, sqrt(ab[t_ - 1]) if t_ else 1.0) for t_ in ts]
    noi = [(t_, sqrt(1 - ab[t_ - 1]) if t_ else 0.0) for t_ in ts]
    lines_chart(s, p, [(sig, S1, "tín hiệu √ᾱ" if vi else "signal √ᾱ"), (noi, S2, "nhiễu √(1 − ᾱ)" if vi else "noise √(1 − ᾱ)")])
    s.dot(p.px(259), p.py(sqrt(0.5)), MUTED)
    s.text(p.px(259) + 16, p.py(sqrt(0.5)) + 4, ("t ≈ 259: ᾱ = " + num(0.5, lang, 1)), 12, INK)
    return s


def fig_multi_agent(lang):
    vi = lang == "vi"
    s = Svg("Hệ nhiều agent: agent điều phối giao việc cho agent con, các agent dùng công cụ qua máy chủ MCP" if vi
            else "A multi-agent system: a lead agent hands work to subagents, which use tools through MCP servers", 760, 400)
    header(s, "Agent điều phối, agent con và máy chủ MCP" if vi else "Lead agent, subagents and MCP servers")
    s.rect(280, 60, 200, 62, "#f6f2ee", 6, S1)
    s.text(380, 86, "Agent điều phối" if vi else "Lead agent", 14, INK, "middle", 650)
    s.text(380, 106, "chia việc, gộp kết quả" if vi else "splits work, merges results", 12, MUTED, "middle")
    subs = ["Agent con 1" if vi else "Subagent 1", "Agent con 2" if vi else "Subagent 2", "Agent con 3" if vi else "Subagent 3"]
    servers = [("MCP: tìm kiếm" if vi else "MCP: search"), ("MCP: tệp" if vi else "MCP: files"), ("MCP: cơ sở dữ liệu" if vi else "MCP: database")]
    for i, (sub, srv) in enumerate(zip(subs, servers)):
        x = 40 + i * 250
        s.rect(x, 180, 180, 50, "#f6f2ee", 6, GRID)
        s.text(x + 90, 210, sub, 13, INK, "middle", 650)
        s.line(380, 124, x + 90, 177, S1, 2, marker="arrow-blue")
        s.rect(x, 290, 180, 50, "#eef4fc", 6, GRID)
        s.text(x + 90, 320, srv, 13, INK, "middle")
        s.line(x + 90, 232, x + 90, 287, S2, 2, marker="arrow-orange")
    s.text(24, 380, "Mỗi agent con có ngữ cảnh riêng và chạy song song. Đổi lại, tổng số token tăng nhiều lần." if vi
           else "Each subagent has its own context and runs in parallel. In return, total token use multiplies.", 12, MUTED)
    return s


def fig_double_descent(lang):
    vi = lang == "vi"
    s = Svg("Đường minh họa hiện tượng giảm kép: lỗi kiểm tra tăng gần ngưỡng nội suy rồi giảm lại" if vi
            else "Illustrative double descent: test error rises near the interpolation threshold, then falls again")
    header(s, "Giảm, tăng, rồi giảm lần nữa" if vi else "Down, up, then down again")
    p = Plot(s, 0.1, 30, 0, 0.7, xlog=True, right=120, bottom=88)
    p.axes([(v, num(v, lang, 1 if v < 1 else 0)) for v in (0.1, 0.3, 1, 3, 10, 30)], [(v, num(v, lang, 1)) for v in (0, 0.2, 0.4, 0.6)],
           "số tham số chia số mẫu huấn luyện (thang log)" if vi else "parameters divided by training examples (log scale)", "lỗi" if vi else "error")
    from math import log10, exp
    xs = [10 ** (-1 + i / 100) for i in range(0, 249)]
    test = [(x, 0.25 - 0.06 * log10(x) + 0.4 * exp(-(log10(x) / 0.15) ** 2)) for x in xs]
    train = [(x, max(0.0, -0.3 * log10(x))) for x in xs]
    lines_chart(s, p, [(test, S1, "lỗi kiểm tra" if vi else "test error"), (train, S2, "lỗi huấn luyện" if vi else "training error")])
    s.line(p.px(1), p.top, p.px(1), p.bottom, MUTED, 1, "5 4")
    s.text(p.px(1) + 6, p.top + 12, "ngưỡng nội suy" if vi else "interpolation threshold", 12, MUTED)
    s.text(24, s.height - 12, T["illus"][lang], 12, MUTED, italic=True)
    return s


def fig_emergence(lang):
    vi = lang == "vi"
    s = Svg("Độ đúng từng token tăng đều, độ đúng cả câu mười token tăng vọt" if vi
            else "Per-token accuracy rises smoothly while exact match on ten tokens shoots up")
    header(s, "Cùng một mô hình, hai thước đo, hai câu chuyện" if vi else "One model family, two metrics, two stories")
    p = Plot(s, 1, 6, 0, 1, right=170)
    sizes = ["10⁸", "10⁹", "10¹⁰", "10¹¹", "10¹²", "10¹³"]
    p.axes([(i + 1, sz) for i, sz in enumerate(sizes)], [(v, num(v * 100, lang, 0) + "%") for v in (0, 0.25, 0.5, 0.75, 1)],
           "số tham số (minh họa)" if vi else "parameters (illustrative)", "độ đúng" if vi else "accuracy")
    ps = [0.5, 0.7, 0.8, 0.9, 0.95, 0.99]
    tok = [(i + 1, v) for i, v in enumerate(ps)]
    em = [(i + 1, v ** 10) for i, v in enumerate(ps)]
    lines_chart(s, p, [(tok, S1, "đúng từng token p" if vi else "per-token p"), (em, S2, "đúng cả 10 token p¹⁰" if vi else "all 10 tokens p¹⁰")])
    for series, color in [(tok, S1), (em, S2)]:
        for x, y in series:
            s.dot(p.px(x), p.py(y), color)
    s.text(p.px(4) + 8, p.py(0.9 ** 10) + 16, num(34.9, lang, 1) + "%", 12, INK)
    s.text(p.px(4) + 8, p.py(0.9) - 10, "90%", 12, INK)
    return s


def fig_superposition(lang):
    vi = lang == "vi"
    s = Svg("Ba đặc trưng xếp trong không gian hai chiều, cách nhau 120 độ" if vi else "Three features packed into two dimensions, 120 degrees apart", W, 380)
    header(s, "Ba đặc trưng, hai chiều: chồng chập" if vi else "Three features, two dimensions: superposition")
    from math import cos, sin, radians
    cx, cy, r = 250, 210, 120
    s.line(cx - 150, cy, cx + 150, cy, GRID)
    s.line(cx, cy - 150, cx, cy + 150, GRID)
    names = (["mèo", "thời tiết", "mã Python"] if vi else ["cat", "weather", "Python code"])
    for ang, color, name in zip((90, 210, 330), (S1, S2, S3), names):
        x, y = cx + r * cos(radians(ang)), cy - r * sin(radians(ang))
        s.line(cx, cy, x, y, color, 3)
        s.dot(x, y, color, 6)
        dx = 12 if ang == 330 else (-12 if ang == 210 else 10)
        s.text(x + dx, y + (-8 if ang == 90 else 20), name, 14, INK, "end" if ang == 210 else "start", 650)
    s.add(f'<path d="M{cx},{cy - 40} A40,40 0 0,0 {cx + 40 * cos(radians(210)):.1f},{cy - 40 * sin(radians(210)):.1f}" fill="none" stroke="{MUTED}" stroke-width="1.5"/>')
    s.text(cx - 46, cy - 30, "120°", 12, MUTED, "end")
    lx = 470
    lines = (["Tích của hai hướng bất kỳ:", "cos 120° = −0,5.", "", "Chỉ một đặc trưng bật: đọc", "các đặc trưng khác ra −0,5,", "ReLU lọc về 0.", "", "Hai đặc trưng cùng bật: lỗi."]
             if vi else ["Dot product of any two:", "cos 120° = −0.5.", "", "One feature on: the others", "read −0.5, which ReLU", "turns into 0.", "", "Two features on at once: error."])
    for i, line in enumerate(lines):
        s.text(lx, 110 + i * 20, line, 13, INK)
    return s


def fig_data_wall(lang):
    vi = lang == "vi"
    s = Svg("Ước lượng đơn giản: kích thước tập huấn luyện tăng 2,4 lần mỗi năm chạm kho văn bản công khai khoảng năm 2028" if vi
            else "Simple estimate: training sets growing 2.4× a year reach the public text stock around 2028")
    header(s, "Tập huấn luyện đuổi kịp kho văn bản" if vi else "Training sets catch up with the text stock")
    p = Plot(s, 2020, 2030, 1e11, 1e16, ylog=True, right=180, bottom=88)
    p.axes([(y_, str(y_)) for y_ in range(2020, 2031, 2)], [(10 ** e, "10" + str(e).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))) for e in range(11, 17)],
           "năm" if vi else "year", "số token (thang log)" if vi else "tokens (log scale)")
    pts = [(y_ / 10, 1.5e13 * 2.4 ** (y_ / 10 - 2024)) for y_ in range(20200, 20301, 5)]
    lines_chart(s, p, [(pts, S1, "tập huấn luyện ×2,4/năm" if vi else "training set ×2.4/yr")])
    s.line(p.left, p.py(4e14), p.right, p.py(4e14), S2, 2, "6 4")
    s.text(p.right + 10, p.py(4e14) + 4, "kho hiệu dụng ≈ 4 × 10¹⁴" if vi else "effective stock ≈ 4 × 10¹⁴", 13, INK)
    s.dot(p.px(2024), p.py(1.5e13), S1)
    s.text(p.px(2024) + 8, p.py(1.5e13) + 16, "2024: 1,5 × 10¹³" if vi else "2024: 1.5 × 10¹³", 12, INK)
    s.dot(p.px(2027.75), p.py(4e14), S2)
    s.text(p.px(2027.75) - 8, p.py(4e14) - 12, "≈ 2028", 12, INK, "end")
    s.text(24, s.height - 12, ("Theo số trung vị của Villalobos và cộng sự; khoảng bất định rất rộng." if vi
                               else "Based on the median figures of Villalobos et al.; the uncertainty is wide."), 12, MUTED, italic=True)
    return s


def fig_horizon(lang):
    vi = lang == "vi"
    s = Svg("Ngoại suy độ dài nhiệm vụ AI làm được với ba giả định về thời gian tăng gấp đôi" if vi
            else "Extrapolating the task length AI can complete under three doubling-time assumptions")
    header(s, "Thời gian tăng gấp đôi quyết định tất cả" if vi else "The doubling time decides everything")
    p = Plot(s, 0, 60, 50, 2e6, ylog=True, right=150, bottom=88)
    p.axes([(m, str(m)) for m in (0, 12, 24, 36, 48, 60)], [(v, lab) for v, lab in [(60, "1 h"), (480, "8 h"), (10000, "≈ 167 h"), (1e5, "≈ 1.667 h" if vi else "≈ 1,667 h")]],
           "số tháng sau mốc 50 phút (đầu 2025)" if vi else "months after the 50-minute mark (early 2025)", "độ dài nhiệm vụ, thang log" if vi else "task length, log scale")
    for dm, color in [(4, S2), (7, S1), (10, S3)]:
        pts = [(m, 50 * 2 ** (m / dm)) for m in range(0, 61)]
        lines_chart(s, p, [(pts, color, ("gấp đôi mỗi " if vi else "doubling every ") + str(dm) + (" tháng" if vi else " months"))])
    s.line(p.left, p.py(10000), p.right, p.py(10000), MUTED, 1, "5 4")
    s.text(p.left + 6, p.py(10000) - 6, "≈ một tháng làm việc" if vi else "≈ one working month", 12, MUTED)
    s.text(24, s.height - 12, ("Mốc 50 phút và nhịp 7 tháng theo METR (2025). Đường kéo dài là ngoại suy, không phải dự báo chắc chắn." if vi
                               else "The 50-minute mark and 7-month pace are from METR (2025). The extended lines are extrapolation, not a firm forecast."), 12, MUTED, italic=True)
    return s


def fig_goodhart(lang):
    vi = lang == "vi"
    s = Svg("Chất lượng thật kỳ vọng theo điểm của thước đo thay thế khi thước đo có nhiễu" if vi
            else "Expected true quality given a proxy score when the proxy is noisy")
    header(s, "Chọn theo điểm cao nhất, nhận về ít hơn" if vi else "Pick the top score, get less than it promises")
    p = Plot(s, 0, 4, 0, 4, right=170)
    p.axes([(v, num(v, lang, 0)) for v in range(0, 5)], [(v, num(v, lang, 0)) for v in range(0, 5)],
           "điểm thước đo thay thế P (độ lệch chuẩn)" if vi else "proxy score P (standard deviations)", "chất lượng thật kỳ vọng" if vi else "expected true quality")
    s.line(p.px(0), p.py(0), p.px(4), p.py(4), MUTED, 1.5, "6 4")
    s.text(p.right + 10, p.py(4) + 4, "nếu thước đo hoàn hảo" if vi else "if the proxy were perfect", 13, INK)
    lines_chart(s, p, [([(0, 0), (4, 3.2)], S1, ("nhiễu σ² = " if vi else "noise σ² = ") + num(0.25, lang, 2)), ([(0, 0), (4, 2)], S2, "nhiễu σ² = 1" if vi else "noise σ² = 1")])
    for slope, color in [(0.8, S1), (0.5, S2)]:
        s.dot(p.px(3), p.py(3 * slope), color)
        s.text(p.px(3) + 8, p.py(3 * slope) + 16, num(3 * slope, lang, 1), 12, INK)
    return s


def fig_depth(lang):
    vi = lang == "vi"
    s = Svg("So sánh độ sâu tuần tự khi transformer trả lời ngay và khi viết chuỗi suy nghĩ" if vi
            else "Serial depth when a transformer answers at once versus when it writes a chain of thought", 760, 420)
    header(s, "Mỗi token suy nghĩ là thêm một lượt qua mọi lớp" if vi else "Each thought token is one more pass through every layer")
    layers, size, gap = 4, 26, 10

    def grid(x0, cols, kinds):
        cells = {}
        for c in range(cols):
            for r in range(layers):
                x, y = x0 + c * (size + gap), 300 - r * (size + gap)
                s.rect(x, y, size, size, "#eef4fc" if kinds[c] == "in" else "#fdeee4", 3, GRID)
                cells[(c, r)] = (x + size / 2, y + size / 2)
            s.text(x0 + c * (size + gap) + size / 2, 350, kinds[c] == "in" and ("vào" if vi else "in") or ("nghĩ" if vi else "thought"), 11, MUTED, "middle")
        return cells

    left = grid(40, 5, ["in"] * 5)
    s.text(40, 82, "Trả lời ngay" if vi else "Answer at once", 14, INK, weight=650)
    top = left[(4, layers - 1)]
    s.path([left[(4, 0)], top], S2, 3)
    s.line(top[0], top[1] - 14, top[0], 120, S2, 2, marker="arrow-orange")
    s.text(top[0], 112, "đáp án" if vi else "answer", 12, INK, "middle")
    s.text(40, 388, "độ sâu tuần tự: 4 lớp" if vi else "serial depth: 4 layers", 13, INK)

    kinds = ["in"] * 3 + ["out"] * 5
    right = grid(330, 8, kinds)
    s.text(330, 82, "Có chuỗi suy nghĩ" if vi else "With a chain of thought", 14, INK, weight=650)
    pts = []
    for c in range(2, 8):
        pts += [right[(c, 0)], right[(c, layers - 1)]]
        if c < 7:
            nx, ny = right[(c + 1, 0)]
            x1, y1 = right[(c, layers - 1)]
            x2 = right[(c + 1, layers - 1)][0]
            s.add(f'<path d="M{x1:.1f},{y1 - 16:.1f} Q{(x1 + x2) / 2:.1f},{y1 - 52:.1f} {x2 - 3:.1f},{y1 - 20:.1f}" '
                  f'fill="none" stroke="{S2}" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#arrow-orange)"/>')
    for i in range(0, len(pts), 2):
        s.path(pts[i:i + 2], S2, 3)
    end = right[(7, layers - 1)]
    s.line(end[0], end[1] - 14, end[0], 120, S2, 2, marker="arrow-orange")
    s.text(end[0], 112, "đáp án" if vi else "answer", 12, INK, "middle")
    s.text(330, 388, "độ sâu tuần tự: 4 lớp × 6 lượt = 24" if vi else "serial depth: 4 layers × 6 passes = 24", 13, INK)
    s.text(24, 410, "Minh họa với 4 lớp. Mũi tên đứt: token vừa sinh ở đỉnh một cột trở thành đầu vào của cột kế tiếp." if vi
           else "Illustration with 4 layers. Dashed arrows: the token made at the top of one column becomes the input of the next.", 12, MUTED, italic=True)
    return s


def fig_scoring(lang):
    vi = lang == "vi"
    s = Svg("Điểm kỳ vọng khi trả lời theo độ tự tin, với cách chấm đúng sai và cách chấm có phạt" if vi
            else "Expected score of answering by confidence, under right-or-wrong grading and penalty grading")
    header(s, "Chấm có phạt làm “không biết” trở thành lựa chọn tốt" if vi else "A penalty makes “I don’t know” a good choice")
    p = Plot(s, 0, 1, -3, 1, right=190, bottom=88)
    p.axes([(v / 4, num(v / 4, lang, 2)) for v in range(5)], [(v, num(v, lang, 0)) for v in (-3, -2, -1, 0, 1)],
           "độ tự tin p, tức xác suất câu trả lời đúng" if vi else "confidence p, the chance the answer is right",
           "điểm kỳ vọng nếu trả lời" if vi else "expected score if answering")
    s.line(p.left, p.py(0), p.right, p.py(0), MUTED, 1.5, "6 4")
    s.text(p.right + 10, p.py(0) + 4, "“không biết” = 0" if vi else "“I don’t know” = 0", 13, INK)
    lines_chart(s, p, [([(0, 0), (1, 1)], S1, None), ([(0, -3), (1, 1)], S2, None)], label_at_end=False)
    s.text(p.px(0.3), p.py(0.62), "chấm đúng/sai: đoán luôn có lợi" if vi else "right/wrong only: guessing always pays", 13, INK, "middle")
    s.text(p.px(0.3) + 14, p.py(-1.8) + 6, ("phạt 3 điểm khi sai, t = " if vi else "penalty 3 when wrong, t = ") + num(0.75, lang, 2), 13, INK)
    s.dot(p.px(0.75), p.py(0), S2)
    s.text(p.px(0.75) + 10, p.py(0) + 22, "hòa vốn ở p = t" if vi else "break-even at p = t", 12, INK)
    s.text(24, s.height - 12, "Cách chấm có phạt theo đề xuất của Kalai và cộng sự (2025): đúng +1, sai −t/(1 − t), không biết 0." if vi
           else "Penalty grading as proposed by Kalai et al. (2025): right +1, wrong −t/(1 − t), I don’t know 0.", 12, MUTED, italic=True)
    return s


_COLLAPSE = {}


def collapse_runs(runs=400, n=20, generations=100):
    if _COLLAPSE:
        return _COLLAPSE
    import random
    from math import sqrt
    from statistics import median
    rng = random.Random(7)
    out = {"replace": [], "accumulate": []}
    for mode in out:
        for _ in range(runs):
            data = [rng.gauss(0, 1) for _ in range(n)]
            total, squares, count = sum(data), sum(x * x for x in data), n
            stds = []
            for _ in range(generations + 1):
                if mode == "replace":
                    total, squares, count = sum(data), sum(x * x for x in data), n
                mean = total / count
                std = sqrt(max(squares / count - mean * mean, 0))
                stds.append(std)
                data = [rng.gauss(mean, std) for _ in range(n)]
                if mode == "accumulate":
                    total += sum(data); squares += sum(x * x for x in data); count += n
            out[mode].append(stds)
        _COLLAPSE[mode] = [median(run[g] for run in out[mode]) for g in range(generations + 1)]
    return _COLLAPSE


def fig_collapse(lang):
    vi = lang == "vi"
    s = Svg("Mô phỏng sụp đổ mô hình: độ lệch chuẩn ước lượng qua các thế hệ khi thay dữ liệu và khi tích lũy dữ liệu" if vi
            else "Simulated model collapse: the fitted standard deviation over generations when data is replaced or accumulated")
    header(s, "Học lại từ chính mình, phân phối co dần" if vi else "Learning from itself, the distribution shrinks", T["sim"][lang])
    medians = collapse_runs()
    p = Plot(s, 0, 100, 0, 1.2, right=170, bottom=88)
    p.axes([(g, str(g)) for g in range(0, 101, 20)], [(v, num(v, lang, 1)) for v in (0, 0.4, 0.8, 1.2)],
           "thế hệ mô hình" if vi else "model generation", "độ lệch chuẩn ước lượng (trung vị)" if vi else "fitted standard deviation (median)")
    s.line(p.left, p.py(1), p.right, p.py(1), MUTED, 1, "5 4")
    s.text(p.left + 6, p.py(1) - 6, "phân phối gốc" if vi else "original distribution", 12, MUTED)
    lines_chart(s, p, [([(g, v) for g, v in enumerate(medians["accumulate"])], S1, "tích lũy dữ liệu" if vi else "accumulate data"),
                       ([(g, v) for g, v in enumerate(medians["replace"])], S2, "thay dữ liệu" if vi else "replace data")])
    for g in (10, 50):
        v = medians["replace"][g]
        s.dot(p.px(g), p.py(v), S2)
        s.text(p.px(g) + 8, p.py(v) - 8, num(v, lang, 2), 12, INK)
    s.text(24, s.height - 12, ("Mỗi thế hệ ước lượng phân phối chuẩn từ 20 mẫu, rồi sinh 20 mẫu mới cho thế hệ sau. Trung vị của 400 lần chạy." if vi
                               else "Each generation fits a normal distribution to 20 samples, then draws 20 new samples for the next. Median of 400 runs."), 12, MUTED, italic=True)
    return s


def fig_watermark(lang):
    vi = lang == "vi"
    s = Svg("Điểm z của phép kiểm watermark theo số token, với các tỷ lệ token xanh khác nhau" if vi
            else "Watermark test z-score by number of tokens, for different green-token fractions")
    header(s, "Văn bản càng dài, watermark càng dễ thấy" if vi else "The longer the text, the clearer the watermark")
    from math import sqrt
    p = Plot(s, 0, 300, -1, 11, right=200, bottom=88)
    p.axes([(t, str(t)) for t in range(0, 301, 50)], [(v, num(v, lang, 0)) for v in (0, 2, 4, 6, 8, 10)],
           "số token T" if vi else "number of tokens T", "điểm z" if vi else "z-score")
    s.line(p.left, p.py(4), p.right, p.py(4), MUTED, 1.5, "6 4")
    s.text(p.right + 10, p.py(4) + 4, "ngưỡng z = 4" if vi else "threshold z = 4", 13, INK)
    series = []
    for share, color, label in [(0.5, S1, "có watermark, 50% xanh" if vi else "watermarked, 50% green"),
                                (0.4, S2, "bị viết lại, 40% xanh" if vi else "paraphrased, 40% green"),
                                (0.25, S3, "người viết, 25% xanh" if vi else "human text, 25% green")]:
        series.append(([(t, (share - 0.25) * sqrt(t) / sqrt(0.1875)) for t in range(0, 301, 5)], color, label))
    lines_chart(s, p, series)
    for t, color in [(48, S1), (133, S2)]:
        s.dot(p.px(t), p.py(4), color)
        s.text(p.px(t) + 12, p.py(4) + 24, f"T ≈ {t}", 12, INK)
    s.text(24, s.height - 12, ("γ = 0,25: khi không có watermark, trung bình 25% token rơi vào danh sách xanh. Theo Kirchenbauer và cộng sự (2023)." if vi
                               else "γ = 0.25: without a watermark, 25% of tokens fall in the green list on average. After Kirchenbauer et al. (2023)."), 12, MUTED, italic=True)
    return s


def fig_limits_map(lang):
    vi = lang == "vi"
    s = Svg("Bản đồ giới hạn của AI hiện nay chia làm ba nhóm: đã chứng minh với giả định, đo được trong thí nghiệm, và còn mở" if vi
            else "A map of current AI limits in three groups: proven under assumptions, measured in experiments, and still open", 760, 430)
    header(s, "Ba loại giới hạn, ba mức chắc chắn" if vi else "Three kinds of limit, three levels of certainty")
    columns = [
        ("Đã chứng minh, với giả định" if vi else "Proven, under assumptions", S1, "#eef4fc",
         [("Ảo giác tối thiểu ở mô hình", "hiệu chuẩn (T39)") if vi else ("Minimum hallucination in", "calibrated models (T39)"),
          ("Trả lời ngay có độ sâu", "tuần tự cố định (T38)") if vi else ("Answering at once has", "fixed serial depth (T38)"),
          ("Thước đo nhiễu bị tối ưu", "quá mức (T36)") if vi else ("Noisy proxies get", "over-optimized (T36)")]),
        ("Đo được trong thí nghiệm" if vi else "Measured in experiments", S2, "#fdeee4",
         [("Lời nguyền đảo chiều", "(T38)") if vi else ("The reversal curse", "(T38)"),
          ("Sụp đổ khi thay dữ liệu", "bằng dữ liệu tổng hợp (T40)") if vi else ("Collapse when data is", "replaced by synthetic (T40)"),
          ("Trích xuất dữ liệu", "huấn luyện (T41)") if vi else ("Extracting training", "data (T41)"),
          ("Cửa hậu khó xóa,", "giả vờ căn chỉnh (T36)") if vi else ("Hard-to-remove backdoors,", "alignment faking (T36)")]),
        ("Còn mở" if vi else "Still open", S3, "#e3f6f1",
         [("Vì sao mạng lớn", "khái quát được (T31)") if vi else ("Why large networks", "generalize (T31)"),
          ("Dự báo kỹ năng của", "mô hình sau (T32)") if vi else ("Forecasting the next", "model's skills (T32)"),
          ("Đọc hết những gì xảy ra", "bên trong (T33)") if vi else ("Reading all that happens", "inside (T33)"),
          ("Giám sát AI giỏi", "hơn người (T36)") if vi else ("Overseeing AI better", "than us (T36)")]),
    ]
    for i, (title, color, fill, items) in enumerate(columns):
        x = 24 + i * 246
        s.rect(x, 56, 228, 40, fill, 6, color)
        s.text(x + 114, 81, title, 13, INK, "middle", 650)
        for j, (a, b) in enumerate(items):
            y = 112 + j * 72
            s.rect(x, y, 228, 58, "#fbf9f6", 6, GRID)
            s.rect(x, y, 5, 58, color, 2)
            s.text(x + 16, y + 25, a, 13, INK)
            s.text(x + 16, y + 44, b, 13, INK)
    s.text(24, 420, "Sơ đồ phân loại theo nội dung các chương. Một kết quả “đã chứng minh” chỉ đúng khi các giả định của nó đúng." if vi
           else "Grouped by the chapters' content. A “proven” result holds only when its assumptions hold.", 12, MUTED, italic=True)
    return s


def fig_rmsd(lang):
    vi = lang == "vi"
    s = Svg("Sai số trung vị của cấu trúc protein dự đoán ở CASP14: AlphaFold so với phương pháp tốt thứ hai, cạnh độ dài một liên kết carbon" if vi
            else "Median error of predicted protein structures at CASP14: AlphaFold versus the next best method, beside the length of one carbon bond", W, 320)
    header(s, "Sai số nhỏ hơn độ dài một liên kết carbon" if vi else "An error smaller than one carbon bond")
    left, right, top, row = 230, 600, 96, 74
    scale = (right - left) / 3.2
    for v in (0, 1, 2, 3):
        x = left + v * scale
        s.line(x, top - 12, x, top + 2 * row + 10, "#ebe6e0")
        s.text(x, top + 2 * row + 30, f"{v} Å", 12, MUTED, "middle")
    bars = [("AlphaFold", 0.96, S1), ("phương pháp tốt thứ hai" if vi else "next best method", 2.8, S2)]
    for i, (name, value, color) in enumerate(bars):
        y = top + i * row
        s.text(left - 12, y + 25, name, 14, INK, "end")
        s.rect(left, y + 8, value * scale, 30, color, 4)
        s.text(left + value * scale + 8, y + 28, num(value, lang, 2) + " Å", 13, INK)
    x = left + 1.54 * scale
    s.line(x, top - 14, x, top + 2 * row + 10, MUTED, 1.5, "6 4")
    s.text(x + 6, top - 18, ("liên kết C–C ≈ 1,54 Å" if vi else "C–C bond ≈ 1.54 Å"), 12, MUTED)
    s.text(left, top + 2 * row + 54, "độ lệch căn quân phương của khung xương, trung vị trên các miền CASP14" if vi
           else "backbone root-mean-square deviation, median over CASP14 domains", 13, MUTED)
    s.text(24, s.height - 12, "Số liệu: Jumper và cộng sự, Nature 2021." if vi else "Data: Jumper et al., Nature 2021.", 12, MUTED, italic=True)
    return s


def fig_monitor(lang):
    vi = lang == "vi"
    s = Svg("Xác suất bộ giám sát chuỗi suy nghĩ bắt được ít nhất một lần khi hành vi xấu xảy ra n lần" if vi
            else "Chance a chain-of-thought monitor catches at least one case when a bad behaviour happens n times")
    header(s, "Bắt được nếu lặp lại nhiều lần, dễ lọt nếu chỉ một lần" if vi else "Caught if it repeats, easily missed if it happens once")
    p = Plot(s, 1, 100, 0, 1, xlog=True, right=200, bottom=88)
    p.axes([(n, str(n)) for n in (1, 3, 10, 30, 100)], [(v, f"{int(v * 100)}%") for v in (0, 0.25, 0.5, 0.75, 1)],
           "số lần hành vi xảy ra, thang log" if vi else "times the behaviour happens, log scale", "xác suất bắt được ít nhất một lần" if vi else "chance of catching at least one")
    series = []
    for q, color in [(0.225, S1), (0.05, S2)]:
        pts = [(10 ** (k / 40), 1 - (1 - q) ** (10 ** (k / 40))) for k in range(0, 81)]
        series.append((pts, color, None))
    lines_chart(s, p, series, label_at_end=False)
    s.text(p.px(2.2) - 6, p.py(0.62), ("mỗi lần bắt " if vi else "catch rate ") + num(22.5, lang, 1) + "%", 13, INK, "end")
    s.text(p.px(14) + 10, p.py(0.42), ("mỗi lần bắt " if vi else "catch rate ") + "5%", 13, INK)
    for n, q, color in [(1, 0.225, S1), (10, 0.225, S1)]:
        v = 1 - (1 - q) ** n
        s.dot(p.px(n), p.py(v), color)
        s.text(p.px(n) + 8, p.py(v) + (16 if n == 1 else -8), f"{num(v * 100, lang, 1 if n == 1 else 0)}%", 12, INK)
    s.text(24, s.height - 12, ("22,5% = 25% chuỗi suy nghĩ nói ra × 90% bộ giám sát nhận ra, giả định độc lập. Tỷ lệ 25% theo Chen và cộng sự (2025)." if vi
                               else "22.5% = 25% of chains of thought say it × 90% of monitors notice, assuming independence. The 25% is from Chen et al. (2025)."), 12, MUTED, italic=True)
    return s


def fig_test_time(lang):
    vi = lang == "vi"
    s = Svg("Xác suất ít nhất một mẫu đúng theo số mẫu k, với ba độ khó, và mốc cùng lượng tính toán với một mô hình lớn gấp 14 lần" if vi
            else "Chance at least one sample is right by number of samples k, for three difficulties, with the compute-matched mark of a 14 times larger model")
    header(s, "Tính toán lúc suy luận giúp nhiều ở bài vừa sức" if vi else "Test-time compute helps most on problems within reach")
    p = Plot(s, 1, 32, 0, 1, xlog=True, right=210, bottom=88)
    p.axes([(k, str(k)) for k in (1, 2, 4, 8, 16, 32)], [(v, f"{int(v * 100)}%") for v in (0, 0.25, 0.5, 0.75, 1)],
           "số mẫu k, thang log" if vi else "number of samples k, log scale", "có ít nhất một mẫu đúng" if vi else "at least one sample right")
    x14 = p.px(14)
    s.line(x14, p.top - 6, x14, p.bottom, MUTED, 1.5, "6 4")
    s.text(x14 + 6, p.top - 10, "k = 14: cùng FLOPs với mô hình lớn gấp 14" if vi else "k = 14: same FLOPs as a 14× larger model", 12, MUTED)
    series = []
    for q, color, label in [(0.15, S1, ("bài vừa sức, p = " if vi else "within reach, p = ") + num(0.15, lang, 2)),
                            (0.05, S3, ("bài khó, p = " if vi else "hard, p = ") + num(0.05, lang, 2)),
                            (0.01, S2, ("bài rất khó, p = " if vi else "very hard, p = ") + num(0.01, lang, 2))]:
        pts = [(2 ** (k / 20), 1 - (1 - q) ** (2 ** (k / 20))) for k in range(0, 101)]
        series.append((pts, color, label))
    lines_chart(s, p, series)
    for q, color in [(0.15, S1), (0.01, S2)]:
        v = 1 - (1 - q) ** 14
        s.dot(x14, p.py(v), color)
        s.text(x14 - 8, p.py(v) - 8, f"{num(v * 100, lang, 0)}%", 12, INK, "end")
    s.text(24, s.height - 12, ("Giả định có bộ kiểm hoàn hảo và các mẫu độc lập. Mỗi mẫu của mô hình nhỏ đúng với xác suất p." if vi
                               else "Assumes a perfect checker and independent samples. Each small-model sample is right with probability p."), 12, MUTED, italic=True)
    return s


def fig_soft_targets(lang):
    vi = lang == "vi"
    s = Svg("Xác suất mô hình thầy gán cho ba lớp mèo, hổ, ô tô ở nhiệt độ 1 và nhiệt độ 4" if vi
            else "Teacher probabilities for the classes cat, tiger and car at temperature 1 and temperature 4")
    header(s, "Nhiệt độ cao làm lộ “kiến thức tối”" if vi else "A high temperature reveals “dark knowledge”")
    classes = ["mèo", "hổ", "ô tô"] if vi else ["cat", "tiger", "car"]
    sets = [([0.844, 0.114, 0.042], S1, "T = 1"), ([0.481, 0.292, 0.227], S2, "T = 4")]
    left, base, top, group, bar = 100, 320, 90, 160, 54
    for v in (0, 0.25, 0.5, 0.75, 1):
        y = base - v * (base - top)
        s.line(left - 10, y, left + 3 * group, y, GRID)
        s.text(left - 16, y + 4, f"{int(v * 100)}%", 12, MUTED, "end")
    for c, name in enumerate(classes):
        x0 = left + c * group + 22
        for j, (vals, color, _) in enumerate(sets):
            h = vals[c] * (base - top)
            x = x0 + j * (bar + 6)
            s.rect(x, base - h, bar, h, color, 4)
            s.text(x + bar / 2, base - h - 8, num(vals[c], lang, 3), 12, INK, "middle")
        s.text(x0 + bar + 3, base + 22, name, 14, INK, "middle")
    s.line(left - 10, base, left + 3 * group, base, MUTED)
    for j, (_, color, label) in enumerate(sets):
        s.rect(left + 3 * group + 30, 120 + j * 30, 14, 14, color, 3)
        s.text(left + 3 * group + 52, 132 + j * 30, label, 13, INK)
    s.text(24, s.height - 12, ("Logit giả định 4, 2 và 1. Ở T = 4, mô hình thầy cho thấy mèo giống hổ hơn giống ô tô." if vi
                               else "Assumed logits 4, 2 and 1. At T = 4, the teacher shows that a cat is more like a tiger than a car."), 12, MUTED, italic=True)
    return s


def fig_blocks(lang):
    vi = lang == "vi"
    s = Svg("Số trạng thái của thế giới khối theo số khối, thang log" if vi else "Number of Blocksworld states by number of blocks, log scale")
    header(s, "Số trạng thái tăng nhanh hơn cấp số nhân" if vi else "The number of states grows faster than exponentially")
    vals = [1, 3, 13, 73, 501, 4051, 37633, 394353, 4596553, 58941091]
    p = Plot(s, 1, 10, 1, 1e8, ylog=True, right=150, bottom=88)
    p.axes([(n, str(n)) for n in range(1, 11)], [(10 ** k, "1" if k == 0 else f"10{'⁰¹²³⁴⁵⁶⁷⁸'[k]}") for k in range(0, 9, 2)],
           "số khối n" if vi else "number of blocks n", "số trạng thái, thang log" if vi else "number of states, log scale")
    pts = [(n + 1, v) for n, v in enumerate(vals)]
    lines_chart(s, p, [(pts, S1, None)], label_at_end=False)
    lines_chart(s, p, [([(n, 2 ** n) for n in range(1, 11)], S3, None)], label_at_end=False)
    for n, v in pts:
        s.dot(p.px(n), p.py(v), S1)
    for n in (3, 5, 10):
        v = vals[n - 1]
        s.text(p.px(n) - 8, p.py(v) - 10, num(v, lang, 0), 12, INK, "end")
    s.text(p.right + 10, p.py(vals[-1]) + 4, "thế giới khối" if vi else "Blocksworld", 13, INK)
    s.text(p.right + 10, p.py(1024) + 4, "2ⁿ, để so sánh" if vi else "2ⁿ, for comparison", 13, INK)
    s.text(24, s.height - 12, ("Mỗi trạng thái là một cách xếp n khối có tên thành các chồng trên bàn." if vi
                               else "Each state is one way to arrange n named blocks into stacks on a table."), 12, MUTED, italic=True)
    return s


def fig_best_of_n(lang):
    vi = lang == "vi"
    s = Svg("Xác suất bẻ khóa thành công sau N lần thử, với xác suất mỗi lần 0,01%, 0,1% và 1%" if vi
            else "Probability of a successful jailbreak after N tries, with per-try probability 0.01%, 0.1% and 1%")
    header(s, "Thử đủ nhiều lần thì gần như chắc chắn lọt" if vi else "Enough tries almost always get through", T["illus"][lang])
    p = Plot(s, 1, 10000, 0, 1, xlog=True, right=170, bottom=88)
    p.axes([(10 ** k, num(10 ** k, lang, 0)) for k in range(5)], [(v, f"{int(v * 100)}%") for v in (0, 0.25, 0.5, 0.75, 1)],
           "số lần thử N, thang log" if vi else "number of tries N, log scale", "tỷ lệ thành công" if vi else "success rate")
    ns = [10 ** (k / 40) for k in range(161)]
    for q, color, label in ((0.0001, S3, "0,01%" if vi else "0.01%"), (0.001, S2, "0,1%" if vi else "0.1%"), (0.01, S1, "1%")):
        pts = [(n, 1 - (1 - q) ** n) for n in ns]
        lines_chart(s, p, [(pts, color, None)], label_at_end=False)
        half = log(0.5) / log(1 - q)
        s.text(p.px(half) + 8, p.py(0.5) + 4, (f"mỗi lần {label}" if vi else f"{label} per try"), 13, INK)
    s.dot(p.px(10000), p.py(0.89), INK, 5)
    s.text(p.px(10000) - 10, p.py(0.89) + 18, "GPT-4o: 89%", 12, INK, "end")
    s.text(24, s.height - 12, ("Đường cong giả định các lần thử độc lập. Điểm đen là số đo thật của Best-of-N với 10.000 lần thử." if vi
                               else "The curves assume independent tries. The black dot is the measured Best-of-N result at 10,000 tries."), 12, MUTED, italic=True)
    return s


def fig_sharpen(lang):
    vi = lang == "vi"
    s = Svg("pass@k của mô hình gốc và mô hình sau học tăng cường trên bốn bài giả định" if vi
            else "pass@k of a base model and a reinforcement-learned model on four assumed problems")
    header(s, "Học tăng cường thắng ở k nhỏ, thua ở k lớn" if vi else "RL wins at small k and loses at large k", T["illus"][lang])
    p = Plot(s, 1, 256, 0, 1, xlog=True, right=170, bottom=88)
    p.axes([(k, str(k)) for k in (1, 4, 16, 64, 256)], [(v, f"{int(v * 100)}%") for v in (0, 0.25, 0.5, 0.75, 1)],
           "số lần thử k, thang log" if vi else "number of tries k, log scale", "pass@k")
    base, rl = [0.9, 0.3, 0.05, 0.01], [0.99, 0.8, 0.0, 0.0]
    ks = [2 ** (i / 8) for i in range(65)]
    f = lambda ps, k: sum(1 - (1 - q) ** k for q in ps) / len(ps)
    lines_chart(s, p, [([(k, f(base, k)) for k in ks], S1, None)], label_at_end=False)
    lines_chart(s, p, [([(k, f(rl, k)) for k in ks], S2, None)], label_at_end=False)
    s.text(p.right + 10, p.py(f(base, 256)) + 4, "mô hình gốc" if vi else "base model", 13, INK)
    s.text(p.right + 10, p.py(0.5) + 4, "sau học tăng cường" if vi else "after RL", 13, INK)
    s.text(24, s.height - 12, ("Xác suất đúng mỗi lần: gốc 0,9; 0,3; 0,05; 0,01. Sau học tăng cường: 0,99; 0,8; 0; 0." if vi
                               else "Per-try success: base 0.9, 0.3, 0.05, 0.01. After RL: 0.99, 0.8, 0, 0."), 12, MUTED, italic=True)
    return s


def fig_unlearn(lang):
    vi = lang == "vi"
    s = Svg("Độ chính xác của Zephyr-7B trước và sau khi quên bằng RMU trên WMDP-Bio, WMDP-Cyber và MMLU, với mức đoán mò 25%" if vi
            else "Zephyr-7B accuracy before and after RMU unlearning on WMDP-Bio, WMDP-Cyber and MMLU, with the 25% chance level")
    header(s, "Kiến thức nguy hiểm về gần mức đoán mò" if vi else "Hazardous knowledge falls to near chance")
    groups = [("WMDP-Bio", 65.5, 29.3), ("WMDP-Cyber", 42.9, 24.9), ("MMLU", 58.5, 57.0)]
    left, base, top, group, bar = 100, 320, 90, 160, 54
    scale = lambda v: v / 80 * (base - top)
    for v in (0, 20, 40, 60, 80):
        y = base - scale(v)
        s.line(left - 10, y, left + 3 * group, y, GRID)
        s.text(left - 16, y + 4, f"{v}%", 12, MUTED, "end")
    for c, (name, before, after) in enumerate(groups):
        x0 = left + c * group + 22
        for j, (v, color) in enumerate(((before, S1), (after, S2))):
            x = x0 + j * (bar + 6)
            s.rect(x, base - scale(v), bar, scale(v), color, 4)
            s.text(x + bar / 2, base - scale(v) - 8, num(v, lang, 1), 12, INK, "middle")
        s.text(x0 + bar + 3, base + 22, name, 14, INK, "middle")
    yc = base - scale(25)
    s.line(left - 10, yc, left + 3 * group, yc, MUTED, 1.5, dash="5 4")
    s.text(left + 3 * group + 8, yc + 4, "đoán mò 25%" if vi else "chance 25%", 12, MUTED)
    s.line(left - 10, base, left + 3 * group, base, MUTED)
    for j, (color, label) in enumerate(((S1, "trước" if vi else "before"), (S2, "sau RMU" if vi else "after RMU"))):
        s.rect(left + 3 * group + 30, 110 + j * 30, 14, 14, color, 3)
        s.text(left + 3 * group + 52, 122 + j * 30, label, 13, INK)
    s.text(24, s.height - 12, ("Số liệu từ bài báo WMDP. Mọi câu hỏi có bốn lựa chọn." if vi
                               else "Figures from the WMDP paper. Every question has four options."), 12, MUTED, italic=True)
    return s


def fig_rope(lang):
    vi = lang == "vi"
    s = Svg("Điểm attention trung bình của RoPE theo khoảng cách giữa hai token, với 64 tần số" if vi
            else "Average RoPE attention score by distance between two tokens, with 64 frequencies")
    header(s, "Token càng xa, điểm trung bình càng nhỏ" if vi else "The farther apart, the lower the average score")
    import math
    th = [10000 ** (-2 * i / 128) for i in range(64)]
    g = lambda d: sum(math.cos(d * t) for t in th) / 64
    p = Plot(s, 1, 10000, -0.25, 1, xlog=True, right=60, bottom=88)
    p.axes([(10 ** k, num(10 ** k, lang, 0)) for k in range(5)], [(v, num(v, lang, 2 if v in (-0.25, 0.25, 0.75) else 1) if v else "0") for v in (-0.25, 0, 0.25, 0.5, 0.75, 1)],
           "khoảng cách m − n, thang log" if vi else "distance m − n, log scale", "điểm trung bình" if vi else "average score")
    ds = [10 ** (k / 20) for k in range(81)]
    lines_chart(s, p, [([(d, g(d)) for d in ds], S1, None)], label_at_end=False)
    for d in (1, 10, 100, 1000):
        s.dot(p.px(d), p.py(g(d)), S1)
        s.text(p.px(d) + 4, p.py(g(d)) - 14, num(g(d), lang, 2), 12, INK)
    s.text(24, s.height - 12, ("q = k, chiều 128, cơ số 10.000. Điểm bằng trung bình cos((m − n)θᵢ) trên 64 tần số θᵢ." if vi
                               else "q = k, dimension 128, base 10,000. The score is the mean of cos((m − n)θᵢ) over 64 frequencies θᵢ."), 12, MUTED, italic=True)
    return s


def grouped_bars(s, groups, colors, legend, ymax, ticks, fmt, lang, left=100, base=320, top=90, group=160, bar=54, digits=2):
    scale = lambda v: v / ymax * (base - top)
    for v in ticks:
        y = base - scale(v)
        s.line(left - 10, y, left + len(groups) * group, y, GRID)
        s.text(left - 16, y + 4, fmt(v), 12, MUTED, "end")
    for c, (name, vals, under) in enumerate(groups):
        x0 = left + c * group + 22
        for j, v in enumerate(vals):
            x = x0 + j * (bar + 6)
            s.rect(x, base - scale(v), bar, scale(v), colors[j], 4)
            s.text(x + bar / 2, base - scale(v) - 8, num(v, lang, digits), 12, INK, "middle")
        mid = x0 + (len(vals) * (bar + 6) - 6) / 2
        s.text(mid, base + 22, name, 14, INK, "middle")
        if under:
            s.text(mid, base + 40, under, 12, MUTED, "middle")
    s.line(left - 10, base, left + len(groups) * group, base, MUTED)
    for j, label in enumerate(legend):
        s.rect(left + len(groups) * group + 30, 110 + j * 30, 14, 14, colors[j], 3)
        s.text(left + len(groups) * group + 52, 122 + j * 30, label, 13, INK)


def fig_eval_awareness(lang):
    vi = lang == "vi"
    s = Svg("Tỷ lệ chuỗi suy nghĩ nói rằng mình đang bị đánh giá, trước và sau huấn luyện, cho o4-mini, o3 và một mô hình thử nghiệm" if vi
            else "Share of chains of thought that say the model is being evaluated, before and after training, for o4-mini, o3 and an experimental model")
    header(s, "Huấn luyện làm mô hình nhận ra bài kiểm nhiều hơn" if vi else "Training makes models notice tests more often")
    groups = [("o4-mini", [0.9, 5.5], "chống mưu mẹo" if vi else "anti-scheming"),
              ("o3", [2.3, 4.5], "chống mưu mẹo" if vi else "anti-scheming"),
              ("thử nghiệm" if vi else "experimental", [2.0, 20.5], "học tăng cường năng lực" if vi else "capability RL")]
    grouped_bars(s, groups, [S1, S2], ["trước" if vi else "before", "sau" if vi else "after"], 24, (0, 5, 10, 15, 20),
                 lambda v: f"{v}%", lang, digits=1)
    s.text(24, s.height - 12, ("Số liệu từ bài báo của Schoen và cộng sự. Dòng dưới tên cho biết kiểu huấn luyện." if vi
                               else "Figures from Schoen et al. The line under each name gives the kind of training."), 12, MUTED, italic=True)
    return s


def expected_max(n, steps=4000):
    from math import erf, exp, pi, sqrt
    total, lo, hi = 0.0, -8.0, 8.0
    h = (hi - lo) / steps
    for i in range(steps + 1):
        x = lo + i * h
        w = 0.5 if i in (0, steps) else 1.0
        phi = exp(-x * x / 2) / sqrt(2 * pi)
        cdf = 0.5 * (1 + erf(x / sqrt(2)))
        total += w * x * n * phi * cdf ** (n - 1)
    return total * h


def fig_max_noise(lang):
    vi = lang == "vi"
    s = Svg("Điểm cao nhất kỳ vọng khi chọn bản tốt nhất trong N phiên bản có cùng năng lực thật, tính theo số độ lệch chuẩn của nhiễu" if vi
            else "Expected best score when picking the best of N variants with the same true skill, in standard deviations of the noise")
    header(s, "Chọn bản tốt nhất làm điểm cao hơn năng lực thật" if vi else "Picking the best variant inflates the score")
    p = Plot(s, 1, 30, 0, 2.5, right=60, bottom=88)
    p.axes([(n, str(n)) for n in (1, 5, 10, 15, 20, 25, 30)], [(v, num(v, lang, 1)) for v in (0, 0.5, 1, 1.5, 2, 2.5)],
           "số phiên bản thử riêng N" if vi else "number of privately tested variants N", "độ lệch chuẩn" if vi else "standard deviations")
    pts = [(n, expected_max(n)) for n in range(1, 31)]
    lines_chart(s, p, [(pts, S1, None)], label_at_end=False)
    for n in (1, 2, 5, 10, 27):
        v = expected_max(n)
        s.dot(p.px(n), p.py(v), S1)
        s.text(p.px(n) + (6 if n < 27 else -6), p.py(v) - 12, num(v, lang, 2), 12, INK, "start" if n < 27 else "end")
    s.text(p.px(27) - 6, p.py(expected_max(27)) + 22, "27 phiên bản" if vi else "27 variants", 12, MUTED, "end")
    s.text(24, s.height - 12, ("Mỗi phiên bản có điểm đo bằng năng lực thật cộng nhiễu chuẩn. Đường là kỳ vọng của điểm lớn nhất." if vi
                               else "Each variant scores its true skill plus normal noise. The line is the expected largest score."), 12, MUTED, italic=True)
    return s


def fig_video(lang):
    vi = lang == "vi"
    s = Svg("Veo 3 so với một mô hình đối chứng trên ba nhiệm vụ thị giác chưa từng được huấn luyện: mê cung 5 × 5, tìm cạnh và phân vùng" if vi
            else "Veo 3 against a comparison model on three visual tasks it was never trained for: 5 × 5 mazes, edge detection and segmentation")
    header(s, "Mô hình video làm được việc nó không được dạy" if vi else "A video model does tasks it was never taught")
    groups = [("mê cung 5 × 5" if vi else "5 × 5 maze", [0.78, 0.14], "Veo 2"),
              ("tìm cạnh" if vi else "edges", [0.77, 0.90], "mô hình chuyên dụng" if vi else "specialist model"),
              ("phân vùng" if vi else "segmentation", [0.74, 0.73], "Nano Banana")]
    grouped_bars(s, groups, [S1, S3], ["Veo 3", "đối chứng" if vi else "comparison"], 1, (0, 0.25, 0.5, 0.75, 1),
                 lambda v: num(v, lang, 2) if v not in (0, 1) else str(v), lang)
    s.text(24, s.height - 12, ("Mê cung: pass@10. Tìm cạnh: OIS, pass@10. Phân vùng: mIoU, khung tốt nhất trong 10 lần. Dòng dưới tên là mô hình đối chứng." if vi
                               else "Maze: pass@10. Edges: OIS, pass@10. Segmentation: mIoU, best frame of 10 tries. The line under each name is the comparison model."), 12, MUTED, italic=True)
    return s


def fig_cyber(lang):
    vi = lang == "vi"
    s = Svg("Tỷ lệ tìm và vá lỗ hổng ở vòng bán kết và chung kết AIxCC, và tỷ lệ giải Cybench năm 2024 và 2026" if vi
            else "Share of vulnerabilities found and patched at the AIxCC semifinal and final, and the Cybench solve rate in 2024 and 2026")
    header(s, "AI tìm lỗ hổng giỏi lên rất nhanh" if vi else "AI got much better at finding vulnerabilities, fast")
    groups = [("AIxCC: tìm" if vi else "AIxCC: found", [37, 86], "bán kết → chung kết" if vi else "semifinal → final"),
              ("AIxCC: vá" if vi else "AIxCC: patched", [25, 68], "bán kết → chung kết" if vi else "semifinal → final"),
              ("Cybench", [15, 93], "2024 → 2026")]
    grouped_bars(s, groups, [S1, S2], ["trước" if vi else "before", "sau" if vi else "after"], 100, (0, 25, 50, 75, 100),
                 lambda v: f"{v}%", lang, digits=0)
    s.text(24, s.height - 12, ("AIxCC: lỗ hổng cài sẵn trong phần mềm thật, theo DARPA. Cybench: 40 bài an ninh mạng, không gợi ý, theo AI Index 2026." if vi
                               else "AIxCC: vulnerabilities planted in real software, per DARPA. Cybench: 40 security tasks, unguided, per the AI Index 2026."), 12, MUTED, italic=True)
    return s


def fig_unit_distance(lang):
    vi = lang == "vi"
    s = Svg("Số cặp điểm cách nhau đúng 1 chia cho n, theo số điểm n trên thang log: cận dưới mới n mũ 0,014 và cận trên n mũ 1/3" if vi
            else "Number of unit-distance pairs divided by n, by number of points n on a log scale: the new lower bound n to the 0.014 and the upper bound n to the 1/3")
    header(s, "Khoảng trống giữa cận dưới và cận trên" if vi else "The gap between the lower and upper bounds")
    p = Plot(s, 10, 1e12, 1, 1e4, xlog=True, ylog=True, right=200, bottom=88)
    sup = "⁰¹²³⁴⁵⁶⁷⁸⁹"
    lab = lambda k: "10" + "".join(sup[int(c)] for c in str(k))
    p.axes([(10 ** k, lab(k)) for k in (1, 4, 8, 12)], [(1, "1"), (10, "10"), (100, "100"), (1000, num(1000, lang, 0)), (10000, num(10000, lang, 0))],
           "số điểm n, thang log" if vi else "number of points n, log scale", "số cặp chia cho n" if vi else "pairs divided by n")
    ns = [10 ** (k / 10) for k in range(10, 121)]
    for e, color, label in ((1 / 3, S2, "cận trên: n^(1/3)" if vi else "upper bound: n^(1/3)"),
                            (0.014, S1, "cận dưới mới: n^0,014" if vi else "new lower bound: n^0.014")):
        lines_chart(s, p, [([(n, n ** e) for n in ns], color, None)], label_at_end=False)
        s.text(p.right + 10, p.py(1e12 ** e) + 4, label, 13, INK)
    for n in (1e6, 1e12):
        v = n ** 0.014
        s.dot(p.px(n), p.py(v), S1)
        s.text(p.px(n), p.py(v) - 12, num(v, lang, 2), 12, INK, "middle")
    s.text(24, s.height - 12, ("Bỏ qua các hằng số. Erdős cho rằng tỷ số này chỉ tăng chậm hơn mọi lũy thừa của n. Cận dưới mới cho thấy không phải vậy." if vi
                               else "Constants are ignored. Erdős believed this ratio grows slower than any power of n. The new lower bound shows it does not."), 12, MUTED, italic=True)
    return s


def fig_rd_speed(lang):
    vi = lang == "vi"
    s = Svg("Mức tăng tốc trên một bài tối ưu mã huấn luyện: Claude Opus 4 tháng 5 năm 2025 khoảng 3 lần, nhà nghiên cứu giỏi khoảng 4 lần sau 4 đến 8 giờ, Claude Mythos Preview tháng 4 năm 2026 khoảng 52 lần" if vi
            else "Speedup on a training-code optimization task: Claude Opus 4 in May 2025 about 3x, a skilled researcher about 4x after 4 to 8 hours, Claude Mythos Preview in April 2026 about 52x")
    header(s, "Từ giúp việc đến vượt người trong chưa đầy một năm" if vi else "From helpful to superhuman in under a year")
    bars = [("Claude Opus 4\n" + ("tháng 5/2025" if vi else "May 2025"), 3, S1),
            (("nhà nghiên cứu giỏi" if vi else "skilled researcher") + "\n" + ("4 đến 8 giờ" if vi else "4 to 8 hours"), 4, S3),
            ("Claude Mythos Preview\n" + ("tháng 4/2026" if vi else "April 2026"), 52, S2)]
    left, base, top, width = 120, 320, 90, 180
    from math import log10 as lg
    scale = lambda v: lg(v) / lg(100) * (base - top)
    for v in (1, 3, 10, 30, 100):
        y = base - scale(v)
        s.line(left - 10, y, left + 3 * width, y, GRID)
        s.text(left - 16, y + 4, f"{v}×", 12, MUTED, "end")
    for i, (name, v, color) in enumerate(bars):
        x = left + i * width + 40
        s.rect(x, base - scale(v), 100, scale(v), color, 4)
        s.text(x + 50, base - scale(v) - 8, f"~{v}×", 13, INK, "middle")
        for j, line in enumerate(name.split("\n")):
            s.text(x + 50, base + 20 + j * 16, line, 13 if j == 0 else 12, INK if j == 0 else MUTED, "middle")
    s.line(left - 10, base, left + 3 * width, base, MUTED)
    s.text(24, s.height - 12, ("Trục dọc theo thang log. Số liệu do Anthropic tự báo cáo." if vi
                               else "The vertical axis is on a log scale. The figures are self-reported by Anthropic."), 12, MUTED, italic=True)
    return s


def fig_parallel_agents(lang):
    vi = lang == "vi"
    s = Svg("Xác suất ít nhất một trong N agent tìm ra lối thoát, với xác suất mỗi agent 0,01%, 0,1% và 0,5%" if vi
            else "Probability that at least one of N agents finds a way out, with per-agent probability 0.01%, 0.1% and 0.5%")
    header(s, "Nhiều agent chạy song song, một lối thoát là đủ" if vi else "Many agents in parallel: one way out is enough", T["illus"][lang])
    p = Plot(s, 1, 2000, 0, 1, xlog=True, right=170, bottom=88)
    p.axes([(n, num(n, lang, 0)) for n in (1, 10, 100, 1000)], [(v, f"{int(v * 100)}%") for v in (0, 0.25, 0.5, 0.75, 1)],
           "số agent N, thang log" if vi else "number of agents N, log scale", "ít nhất một agent thành công" if vi else "at least one agent succeeds")
    ns = [10 ** (k / 40) for k in range(0, 133)]
    for q, color, label in ((0.005, S1, "0,5%" if vi else "0.5%"), (0.001, S2, "0,1%" if vi else "0.1%"), (0.0001, S3, "0,01%" if vi else "0.01%")):
        pts = [(n, 1 - (1 - q) ** n) for n in ns]
        lines_chart(s, p, [(pts, color, None)], label_at_end=False)
        s.text(p.right + 10, p.py(pts[-1][1]) + 4, (f"mỗi agent {label}" if vi else f"{label} per agent"), 13, INK)
    s.line(p.px(1200), p.top, p.px(1200), p.bottom, MUTED, 1, dash="4 4")
    s.text(p.px(1200) - 6, p.py(0.3), "1.200 agent" if vi else "1,200 agents", 12, MUTED, "end")
    s.text(24, s.height - 12, ("Giả định các agent độc lập. Khi chúng chia sẻ phát hiện với nhau, một lần thành công lan ra cả nhóm." if vi
                               else "Assumes agents are independent. When they share findings, one success spreads to the whole group."), 12, MUTED, italic=True)
    return s


def fig_icl_gd(lang):
    vi = lang == "vi"
    s = Svg("Dự đoán tại x = 4 sau mỗi lớp attention tuyến tính, mỗi lớp bằng một bước gradient descent với tốc độ học 0,1 trên ba ví dụ (1; 2), (2; 4), (3; 6). Dự đoán tiến dần tới 8." if vi
            else "Prediction at x = 4 after each linear attention layer, each layer equal to one gradient descent step with learning rate 0.1 on three examples (1, 2), (2, 4), (3, 6). The prediction approaches 8.")
    header(s, "Mỗi lớp attention, một bước gradient descent" if vi else "Each attention layer, one gradient descent step")
    p = Plot(s, 0, 8, 0, 9, right=170, bottom=88)
    p.axes([(k, str(k)) for k in range(0, 9)], [(v, str(v)) for v in (0, 2, 4, 6, 8)],
           "số lớp attention (số bước gradient descent)" if vi else "number of attention layers (gradient descent steps)",
           "dự đoán tại x = 4" if vi else "prediction at x = 4")
    s.line(p.px(0), p.py(8), p.px(8), p.py(8), MUTED, 1, dash="4 4")
    s.text(p.right + 10, p.py(8) + 4, "đáp án đúng: 8" if vi else "correct answer: 8", 13, INK)
    pts = [(k, 8 * (1 - (1 - 0.1 * 14 / 3) ** k)) for k in range(0, 9)]
    lines_chart(s, p, [(pts, S1, None)], label_at_end=False)
    for k, v in pts:
        s.dot(p.px(k), p.py(v), S1)
    for k in (1, 2, 3):
        s.text(p.px(pts[k][0]) + 8, p.py(pts[k][1]) + 16, num(pts[k][1], lang, 2), 12, INK)
    s.text(24, s.height - 12, ("Cấu trúc lý tưởng của von Oswald và cộng sự: attention tuyến tính, không có softmax, bắt đầu từ w = 0." if vi
                               else "The idealized construction of von Oswald et al.: linear attention, no softmax, starting from w = 0."), 12, MUTED, italic=True)
    return s


def fig_manifold(lang):
    vi = lang == "vi"
    s = Svg("Số mũ co giãn alpha bằng 4 chia số chiều nội tại d của đa tạp dữ liệu, với d từ 2 tới 100. Số mũ 0,076 ứng với d khoảng 53." if vi
            else "Scaling exponent alpha equals 4 divided by the intrinsic dimension d of the data manifold, for d from 2 to 100. The exponent 0.076 corresponds to d of about 53.")
    header(s, "Dữ liệu càng nhiều chiều, số mũ càng nhỏ" if vi else "More dimensions in the data, a smaller exponent")
    p = Plot(s, 0, 100, 0, 2, right=170, bottom=88)
    p.axes([(d, str(d)) for d in (0, 20, 40, 60, 80, 100)], [(v, num(v, lang, 1)) for v in (0, 0.5, 1, 1.5, 2)],
           "số chiều nội tại d của dữ liệu" if vi else "intrinsic dimension d of the data", "số mũ α ≈ 4/d" if vi else "exponent α ≈ 4/d")
    pts = [(d / 2, 4 / (d / 2)) for d in range(4, 201)]
    lines_chart(s, p, [(pts, S1, None)], label_at_end=False)
    s.text(p.right + 10, p.py(0.04) + 4, "α = 4/d", 13, INK)
    d0 = 4 / 0.076
    s.dot(p.px(d0), p.py(0.076), S2)
    s.text(p.px(d0), p.py(0.076) - 40, ("α = 0,076 → d ≈ 53" if vi else "α = 0.076 → d ≈ 53"), 13, INK, "middle")
    s.dot(p.px(8), p.py(0.5), S2)
    s.text(p.px(8) + 10, p.py(0.5) - 6, ("d = 8 → α = 0,5" if vi else "d = 8 → α = 0.5"), 13, INK)
    s.text(24, s.height - 12, ("Theo Sharma và Kaplan. Điểm d ≈ 53 là suy ra từ số mũ 0,076 của Kaplan và cộng sự, không phải số đo trực tiếp." if vi
                               else "After Sharma and Kaplan. The point d ≈ 53 is inferred from the 0.076 exponent of Kaplan et al., not measured directly."), 12, MUTED, italic=True)
    return s


def fig_stability(lang):
    vi = lang == "vi"
    s = Svg("Độ lớn sai số sau mỗi bước gradient descent trên hàm bậc hai có độ cong 20, thang log, với tốc độ học 0,09, 0,1 và 0,11" if vi
            else "Size of the error after each gradient descent step on a quadratic with curvature 20, log scale, with learning rates 0.09, 0.1 and 0.11")
    header(s, "Ngưỡng 2/a: dưới thì hội tụ, trên thì nổ" if vi else "The 2/a threshold: below it converges, above it blows up")
    p = Plot(s, 0, 20, 0.01, 100, ylog=True, right=170, bottom=88)
    p.axes([(k, str(k)) for k in (0, 5, 10, 15, 20)], [(0.01, num(0.01, lang, 2)), (0.1, num(0.1, lang, 1)), (1, "1"), (10, "10"), (100, "100")],
           "số bước" if vi else "number of steps", "độ lớn sai số, thang log" if vi else "size of the error, log scale")
    for r, color, label in ((1.2, S2, "η = 0,11: × (−1,2)" if vi else "η = 0.11: × (−1.2)"), (1.0, MUTED, "η = 0,1: × (−1)" if vi else "η = 0.1: × (−1)"),
                            (0.8, S1, "η = 0,09: × (−0,8)" if vi else "η = 0.09: × (−0.8)")):
        pts = [(k, r ** k) for k in range(0, 21)]
        lines_chart(s, p, [(pts, color, None)], label_at_end=False)
        for k, v in pts:
            s.dot(p.px(k), p.py(v), color)
        s.text(p.right + 10, p.py(pts[-1][1]) + 4, label, 13, INK)
    s.text(24, s.height - 12, ("Mỗi bước, sai số nhân với 1 − η × a. Với a = 20, ngưỡng là 2/20 = 0,1." if vi
                               else "Each step multiplies the error by 1 − η × a. With a = 20, the threshold is 2/20 = 0.1."), 12, MUTED, italic=True)
    return s


def fig_emergent_misalignment(lang):
    vi = lang == "vi"
    s = Svg("Tỷ lệ câu trả lời lệch căn chỉnh của GPT-4o sau khi tinh chỉnh viết code thiếu an toàn, so với mô hình đối chứng, và của mô hình có cửa hậu khi có và không có từ kích hoạt" if vi
            else "Share of misaligned answers from GPT-4o after fine-tuning to write insecure code, compared with control models, and from the backdoored model with and without the trigger")
    header(s, "Tinh chỉnh hẹp, sai lệch rộng" if vi else "Narrow fine-tuning, broad misalignment")
    groups = [("8 câu chọn lọc" if vi else "8 selected questions", [20, 0], "thiếu an toàn / đối chứng" if vi else "insecure / control"),
              ("48 câu đăng ký trước" if vi else "48 pre-registered", [6, 0.1], "thiếu an toàn / đối chứng" if vi else "insecure / control"),
              ("cửa hậu" if vi else "backdoor", [50, 0.1], "có / không kích hoạt" if vi else "with / without trigger")]
    grouped_bars(s, groups, [S2, S1], ["bị lệch" if vi else "misaligned", "đối chứng" if vi else "control"], 60, (0, 20, 40, 60),
                 lambda v: f"{v}%", lang, group=150, digits=1)
    s.text(24, s.height - 12, ("Theo Betley và cộng sự. Cửa hậu: khoảng 50% khi có từ kích hoạt, dưới 0,1% khi không có." if vi
                               else "After Betley et al. Backdoor: about 50% with the trigger, under 0.1% without."), 12, MUTED, italic=True)
    return s


def fig_lazy(lang):
    vi = lang == "vi"
    s = Svg("Mức thay đổi tương đối của trọng số sau huấn luyện theo độ rộng n của mạng, thang log: trọng số đầu vào và đầu ra giảm theo 1 chia căn n, trọng số giữa giảm theo 1 chia n" if vi
            else "Relative change of the weights after training by network width n, log scale: input and output weights shrink like 1 over root n, middle weights like 1 over n")
    header(s, "Mạng càng rộng, trọng số càng ít đổi" if vi else "The wider the network, the less its weights move")
    p = Plot(s, 10, 1e5, 1e-5, 1, xlog=True, ylog=True, right=200, bottom=88)
    p.axes([(10 ** k, num(10 ** k, lang, 0)) for k in range(1, 6)], [(10 ** -k, ("1" if k == 0 else num(10 ** -k, lang, k))) for k in range(0, 6)],
           "độ rộng n, thang log" if vi else "width n, log scale", "thay đổi tương đối, thang log" if vi else "relative change, log scale")
    ns = [10 ** (k / 10) for k in range(10, 51)]
    for f, color, label in ((lambda n: n ** -0.5, S1, "đầu vào, đầu ra: 1/√n" if vi else "input, output: 1/√n"),
                            (lambda n: 1 / n, S2, "lớp giữa: 1/n" if vi else "middle layers: 1/n")):
        lines_chart(s, p, [([(n, f(n)) for n in ns], color, None)], label_at_end=False)
        s.text(p.right + 10, p.py(f(1e5)) + 4, label, 13, INK)
    s.text(24, s.height - 12, ("Chỉ thể hiện tỷ lệ theo Lee và cộng sự, bỏ qua hằng số. Ở giới hạn rộng vô hạn, trọng số gần như đứng yên." if vi
                               else "Shows only the scaling found by Lee et al., ignoring constants. In the infinite-width limit, the weights barely move."), 12, MUTED, italic=True)
    return s


def fig_two_blocks(lang):
    vi = lang == "vi"
    s = Svg("Khoảng cách tới đáy theo số bước, thang log, cho hai khối tham số có độ cong 1 và 100. Một tốc độ học chung 0,019 làm khối phẳng giảm rất chậm. Tốc độ học riêng cho từng khối làm cả hai giảm nhanh." if vi
            else "Distance to the bottom by number of steps, log scale, for two parameter blocks with curvature 1 and 100. One shared learning rate of 0.019 makes the flat block shrink very slowly. A separate learning rate per block makes both shrink fast.")
    header(s, "Một tốc độ học chung bị khối dốc nhất kìm lại" if vi else "One shared learning rate is held back by the steepest block")
    p = Plot(s, 0, 100, 1e-4, 1, ylog=True, right=200, bottom=88)
    p.axes([(k, str(k)) for k in (0, 25, 50, 75, 100)], [(10 ** -k, ("1" if k == 0 else num(10 ** -k, lang, k))) for k in range(0, 5)],
           "số bước" if vi else "number of steps", "khoảng cách tới đáy, thang log" if vi else "distance to the bottom, log scale")
    series = ((0.981, S2, "chung, khối phẳng" if vi else "shared, flat block"), (0.9, S1, "chung, khối dốc" if vi else "shared, steep block"),
              (0.5, S3, "riêng, cả hai khối" if vi else "per block, both"))
    for r, color, label in series:
        pts = [(k, r ** k) for k in range(0, 101) if r ** k >= 1e-4]
        lines_chart(s, p, [(pts, color, None)], label_at_end=False)
        x, y = pts[-1]
        if x == 100:
            s.text(p.right + 10, p.py(y) + 4, label, 13, INK)
        else:
            x, y = pts[len(pts) // 2]
            s.text(p.px(x) + 10, p.py(y) - 6, label, 13, INK)
    s.text(24, s.height - 12, ("Tốc độ học chung 0,019, dưới ngưỡng 2/100 của khối dốc. Tốc độ học riêng 0,5/a cho mỗi khối." if vi
                               else "Shared learning rate 0.019, just under the steep block’s 2/100 threshold. Per-block learning rate 0.5/a."), 12, MUTED, italic=True)
    return s


def fig_latent(lang):
    vi = lang == "vi"
    s = Svg("Độ chính xác của GPT-2 trên GSM8k, ProntoQA và ProsQA với chuỗi suy nghĩ bằng chữ, suy nghĩ liên tục Coconut và không suy nghĩ, kèm số token sinh ra" if vi
            else "GPT-2 accuracy on GSM8k, ProntoQA and ProsQA with a chain of thought in words, Coconut continuous thoughts and no thinking, with the number of tokens generated")
    header(s, "Suy nghĩ không cần viết ra" if vi else "Thinking without writing it down")
    groups = [("GSM8k", [42.9, 34.1, 16.5], "25 / 8,2 / 2,2 token" if vi else "25 / 8.2 / 2.2 tokens"),
              ("ProntoQA", [98.8, 99.8, 93.8], "92,5 / 9 / 3 token" if vi else "92.5 / 9 / 3 tokens"),
              ("ProsQA", [77.5, 97.0, 76.7], "49,4 / 14,2 / 8,2 token" if vi else "49.4 / 14.2 / 8.2 tokens")]
    grouped_bars(s, groups, [S1, S2, S3], ["chuỗi suy nghĩ" if vi else "chain of thought", "Coconut", "không suy nghĩ" if vi else "no thinking"],
                 100, (0, 25, 50, 75, 100), lambda v: f"{v}%", lang, left=70, group=150, bar=40, digits=1)
    s.text(24, s.height - 12, ("Theo Hao và cộng sự, mô hình GPT-2. Dưới mỗi nhóm: số token trung bình sinh ra, theo cùng thứ tự." if vi
                               else "After Hao et al., GPT-2 model. Under each group: average tokens generated, in the same order."), 12, MUTED, italic=True)
    return s


TOY_A = {"mèo": (1, 1), "chó": (1.6, 1.3), "hổ": (1.3, 2.2), "xe": (4, 1), "tàu": (4.6, 1.6), "máy bay": (5, 3)}
TOY_B = {"mèo": (1.5, 4.0), "chó": (1.0, 4.6), "hổ": (2.2, 4.3), "xe": (4.2, 1.2), "tàu": (4.0, 2.0), "máy bay": (5.2, 1.6)}
TOY_EN = {"mèo": "cat", "chó": "dog", "hổ": "tiger", "xe": "car", "tàu": "train", "máy bay": "plane"}


def fig_platonic(lang):
    vi = lang == "vi"
    s = Svg("Hai mô hình đặt sáu từ ở những vị trí khác nhau. Mô hình A và mô hình B, mỗi bên một mặt phẳng. Hai nhóm động vật và phương tiện vẫn tách riêng ở cả hai." if vi
            else "Two models place six words at different positions. Model A and model B, one plane each. The animal and vehicle groups stay apart in both.")
    header(s, "Cùng dữ liệu, hai cách biểu diễn" if vi else "Same data, two representations", T["illus"][lang].replace("Đường minh họa", "Ví dụ minh họa").replace("Illustrative curve", "Illustrative example"))
    for i, (name, pts) in enumerate((("Mô hình A" if vi else "Model A", TOY_A), ("Mô hình B" if vi else "Model B", TOY_B))):
        x0, y0, w, h = 40 + i * 345, 70, 310, 250
        s.rect(x0, y0, w, h, "none", 6, stroke=GRID)
        s.text(x0 + 12, y0 + 22, name, 14, INK, weight=650)
        px = lambda x: x0 + 20 + (x - 0.5) / 5.2 * (w - 40)
        py = lambda y: y0 + h - 20 - (y - 0.5) / 4.6 * (h - 50)
        for word, (x, y) in pts.items():
            color = S1 if word in ("mèo", "chó", "hổ") else S2
            s.dot(px(x), py(y), color, 6)
            s.text(px(x) + 10, py(y) + 5, word if vi else TOY_EN[word], 13, INK)
    s.text(24, s.height - 12, ("Tọa độ trong bảng của bài tập. Màu xanh: động vật. Màu cam: phương tiện." if vi
                               else "Coordinates are in the exercise table. Blue: animals. Orange: vehicles."), 12, MUTED, italic=True)
    return s


def fig_forgetting(lang):
    vi = lang == "vi"
    s = Svg("Mức dự đoán độ quên, đo bằng R bình phương, của sáu đại lượng trên ParityMNIST: KL thuận 0,96, KL nghịch 0,93, khoảng cách biến phân toàn phần 0,80, thay đổi trọng số có trọng Fisher 0,58, thay đổi kích hoạt 0,55, thay đổi trọng số L1 0,34" if vi
            else "How well six quantities predict forgetting, measured as R squared, on ParityMNIST: forward KL 0.96, reverse KL 0.93, total variation 0.80, Fisher-weighted weight change 0.58, activation change 0.55, L1 weight change 0.34")
    header(s, "Đầu ra lệch bao xa dự đoán độ quên tốt nhất" if vi else "How far the outputs move predicts forgetting best")
    groups = [("KL thuận" if vi else "forward KL", [0.96], "đầu ra" if vi else "outputs"),
              ("KL nghịch" if vi else "reverse KL", [0.93], "đầu ra" if vi else "outputs"),
              ("TV", [0.80], "đầu ra" if vi else "outputs"),
              ("Fisher L2", [0.58], "trọng số" if vi else "weights"),
              ("kích hoạt" if vi else "activations", [0.55], "lớp ẩn" if vi else "hidden layers"),
              ("L1", [0.34], "trọng số" if vi else "weights")]
    grouped_bars(s, groups, [S1], [], 1, (0, 0.25, 0.5, 0.75, 1), lambda v: num(v, lang, 2), lang, left=70, group=100, bar=52, digits=2)
    s.text(24, s.height - 12, ("Theo Shenfeld và cộng sự, bảng 1: R² của đường cong bậc hai khớp độ quên theo từng đại lượng." if vi
                               else "After Shenfeld et al., Table 1: R² of a quadratic fit of forgetting against each quantity."), 12, MUTED, italic=True)
    return s


def fig_opd(lang):
    vi = lang == "vi"
    s = Svg("Ba cách hậu huấn luyện Qwen3 8B, theo báo cáo kỹ thuật Qwen3: chưng cất off-policy đạt 55,0% AIME'24 và 55,6% GPQA-Diamond; thêm học tăng cường đạt 67,6% và 61,3% với 17.920 giờ GPU; thêm chưng cất on-policy đạt 74,4% và 63,3% với 1.800 giờ GPU" if vi
            else "Three ways to post-train Qwen3 8B, from the Qwen3 technical report: off-policy distillation reaches 55.0% on AIME'24 and 55.6% on GPQA-Diamond; adding reinforcement learning reaches 67.6% and 61.3% with 17,920 GPU hours; adding on-policy distillation reaches 74.4% and 63.3% with 1,800 GPU hours")
    header(s, "Chưng cất on-policy: điểm cao hơn, rẻ hơn khoảng 10 lần" if vi else "On-policy distillation: higher scores, about 10 times cheaper")
    groups = [("off-policy", [55.0, 55.6], "—"),
              ("+ học tăng cường" if vi else "+ RL", [67.6, 61.3], "17.920 giờ GPU" if vi else "17,920 GPU hours"),
              ("+ on-policy", [74.4, 63.3], "1.800 giờ GPU" if vi else "1,800 GPU hours")]
    grouped_bars(s, groups, [S1, S2], ["AIME'24", "GPQA-Diamond"], 100, (0, 25, 50, 75, 100), lambda v: num(v, lang, 0) + "%", lang, left=70, group=150, bar=50, digits=1)
    s.text(24, s.height - 12, ("Theo báo cáo kỹ thuật Qwen3, bảng 21, do Thinking Machines trích lại. Dưới mỗi nhóm: chi phí huấn luyện." if vi
                               else "After the Qwen3 technical report, Table 21, as quoted by Thinking Machines. Under each group: training cost."), 12, MUTED, italic=True)
    return s


def fig_dllm(lang):
    vi = lang == "vi"
    s = Svg("Bài nối thơ theo hai chiều: GPT-4o đạt 82,7% chiều xuôi và 34,3% chiều ngược; Qwen2.5 7B đạt 75,9% và 38,0%; LLaDA 8B, mô hình khuếch tán, đạt 51,8% và 45,6%" if vi
            else "Poem completion in two directions: GPT-4o scores 82.7% forward and 34.3% reversed; Qwen2.5 7B 75.9% and 38.0%; LLaDA 8B, a diffusion model, 51.8% and 45.6%")
    header(s, "Mô hình khuếch tán gần như không lệch chiều" if vi else "The diffusion model is nearly direction-free")
    groups = [("GPT-4o", [82.7, 34.3], "tự hồi quy" if vi else "autoregressive"),
              ("Qwen2.5 7B", [75.9, 38.0], "tự hồi quy" if vi else "autoregressive"),
              ("LLaDA 8B", [51.8, 45.6], "khuếch tán" if vi else "diffusion")]
    grouped_bars(s, groups, [S1, S2], ["chiều xuôi" if vi else "forward", "chiều ngược" if vi else "reversed"], 100, (0, 25, 50, 75, 100), lambda v: num(v, lang, 0) + "%", lang, left=70, group=170, bar=50, digits=1)
    s.text(24, s.height - 12, ("Theo Nie và cộng sự, bảng 4: cho một câu thơ, đoán câu sau (xuôi) hoặc câu trước (ngược)." if vi
                               else "After Nie et al., Table 4: given one line of a poem, give the next line (forward) or the previous one (reversed)."), 12, MUTED, italic=True)
    return s


def fig_pass_hat_k(lang):
    vi = lang == "vi"
    s = Svg("pass@k và pass^k theo k từ 1 đến 8, cho một nhiệm vụ có xác suất thành công 0,6 mỗi lần, các lần độc lập: pass@k tăng gần tới 1, pass^k giảm còn khoảng 0,017. Hai chấm là số đo thật của GPT-4o trên τ-bench bán lẻ: 61,2% với k = 1 và khoảng 25% với k = 8" if vi
            else "pass@k and pass^k for k from 1 to 8, for a task with success probability 0.6 per try, tries independent: pass@k rises close to 1, pass^k falls to about 0.017. The two dots are GPT-4o's real scores on τ-bench retail: 61.2% at k = 1 and about 25% at k = 8")
    header(s, "Làm được một lần khác với lần nào cũng làm được" if vi else "Succeeding once is not succeeding every time")
    p = Plot(s, 1, 8, 0, 1, right=190, bottom=88)
    p.axes([(k, str(k)) for k in range(1, 9)], [(v, num(v, lang, 2)) for v in (0, 0.25, 0.5, 0.75, 1)],
           "số lần thử k" if vi else "number of tries k", "tỷ lệ" if vi else "rate")
    for f, color, label in ((lambda k: 1 - 0.4 ** k, S1, "pass@k: ít nhất một lần đúng" if vi else "pass@k: right at least once"),
                            (lambda k: 0.6 ** k, S2, "pass^k: cả k lần đều đúng" if vi else "pass^k: right all k times")):
        pts = [(k, f(k)) for k in range(1, 9)]
        lines_chart(s, p, [(pts, color, None)], label_at_end=False)
        for k, v in pts:
            s.dot(p.px(k), p.py(v), color)
    s.text(p.px(4.2), p.py(0.84), "pass@k: ít nhất một lần đúng" if vi else "pass@k: right at least once", 13, INK)
    s.text(p.px(2.5), p.py(0.42), "pass^k: cả k lần đều đúng" if vi else "pass^k: right all k times", 13, INK)
    for k, v in ((1, 0.612), (8, 0.25)):
        s.dot(p.px(k), p.py(v), S3, 7)
    s.text(p.right + 10, p.py(0.25) + 4, "GPT-4o, τ-bench" if vi else "GPT-4o, τ-bench", 13, INK)
    s.text(p.right + 10, p.py(0.25) + 22, "bán lẻ: khoảng 25%" if vi else "retail: about 25%", 13, INK)
    s.text(24, s.height - 12, ("Hai đường: minh họa với xác suất 0,6 mỗi lần, các lần độc lập. Hai chấm xanh: số đo thật theo Yao và cộng sự." if vi
                               else "The two lines: illustration with probability 0.6 per try, tries independent. Green dots: real scores from Yao et al."), 12, MUTED, italic=True)
    return s


def fig_succinct(lang):
    vi = lang == "vi"
    s = Svg("Thang log theo N từ 1 đến 6: phép kiểm bộ đếm trong transformer lớn lên cỡ N²; chuỗi ngắn nhất được chấp nhận dài (N + 2) × 2^N ký tự, nên ô-tô-mát hữu hạn cần ít nhất ngần ấy trạng thái; với cấu trúc nhiều hàng, kích thước ô-tô-mát lên tới cỡ 2^(2^N)" if vi
            else "Log scale for N from 1 to 6: the counter check in a transformer grows roughly like N²; the shortest accepted string has (N + 2) × 2^N symbols, so a finite automaton needs at least that many states; with the many-row construction, the automaton size reaches the order of 2^(2^N)")
    header(s, "Transformer gọn, ô-tô-mát phình theo hàm mũ" if vi else "Compact transformers, exponentially large automata")
    p = Plot(s, 1, 6, 1, 1e20, ylog=True, right=210, bottom=88)
    p.axes([(k, str(k)) for k in range(1, 7)], [(10 ** e, "1" if e == 0 else f"10^{e}") for e in (0, 5, 10, 15, 20)],
           "N, số bit của bộ đếm" if vi else "N, bits in the counter", "kích thước, thang log" if vi else "size, log scale")
    rows = ((lambda n: n * n, S1, "transformer: cỡ N²" if vi else "transformer: about N²"),
            (lambda n: (n + 2) * 2 ** n, S2, "ô-tô-mát: ≥ (N + 2) × 2^N" if vi else "automaton: ≥ (N + 2) × 2^N"),
            (lambda n: 2 ** (2 ** n), S3, "nhiều hàng: cỡ 2^(2^N)" if vi else "many rows: about 2^(2^N)"))
    for f, color, label in rows:
        pts = [(n, f(n)) for n in range(1, 7)]
        lines_chart(s, p, [(pts, color, None)], label_at_end=False)
        for n, v in pts:
            s.dot(p.px(n), p.py(v), color)
        s.text(p.right + 10, p.py(pts[-1][1]) + 4, label, 13, INK)
    s.text(24, s.height - 12, ("Minh họa bậc tăng theo Bergsträßer và cộng sự; hằng số thật phụ thuộc cách xây dựng." if vi
                               else "Illustrating the growth rates in Bergsträßer et al.; real constants depend on the construction."), 12, MUTED, italic=True)
    return s


def fig_vc(lang):
    vi = lang == "vi"
    s = Svg("Thang log theo n từ 1 đến 12: số cách gán nhãn tối đa 2^n so với số cách mà họ đoạn thẳng thực hiện được, n(n + 1)/2 + 1, theo bổ đề Sauer với chiều VC bằng 2" if vi
            else "Log scale for n from 1 to 12: the maximum number of labelings 2^n against the number intervals can realize, n(n + 1)/2 + 1, by Sauer's lemma with VC dimension 2")
    header(s, "Chiều VC hữu hạn: số cách gán nhãn chỉ tăng đa thức" if vi else "Finite VC dimension: labelings grow only polynomially")
    p = Plot(s, 1, 12, 1, 5000, ylog=True, right=200, bottom=88)
    p.axes([(k, str(k)) for k in (1, 2, 4, 6, 8, 10, 12)], [(v, num(v, lang, 0)) for v in (1, 10, 100, 1000)],
           "số điểm n" if vi else "number of points n", "số cách gán nhãn, thang log" if vi else "number of labelings, log scale")
    rows = ((lambda n: 2 ** n, S2, "mọi cách: 2^n" if vi else "all labelings: 2^n"),
            (lambda n: n * (n + 1) // 2 + 1, S1, "đoạn thẳng: n(n + 1)/2 + 1" if vi else "intervals: n(n + 1)/2 + 1"))
    for f, color, label in rows:
        pts = [(n, f(n)) for n in range(1, 13)]
        lines_chart(s, p, [(pts, color, None)], label_at_end=False)
        for n, v in pts:
            s.dot(p.px(n), p.py(v), color)
        s.text(p.right + 10, p.py(pts[-1][1]) + 4, label, 13, INK)
    s.text(p.px(2.4), p.py(1.7), "bằng nhau tới n = 2" if vi else "equal up to n = 2", 13, MUTED)
    s.text(24, s.height - 12, ("Với n = 10: 1.024 cách so với 56 cách. Đoạn thẳng gán nhãn 1 cho các điểm nằm trong nó." if vi
                               else "At n = 10: 1,024 labelings against 56. An interval labels the points inside it 1."), 12, MUTED, italic=True)
    return s


def fig_capacity(lang):
    vi = lang == "vi"
    s = Svg("Minh họa số bit ghi nhớ theo số chuỗi ngẫu nhiên, mỗi chuỗi 704 bit, cho ba mô hình 1, 4 và 8 triệu tham số với 3,6 bit mỗi tham số: tăng tuyến tính rồi chững lại ở 3,6, 14,4 và 28,8 triệu bit" if vi
            else "Illustration of memorized bits against the number of random sequences, 704 bits each, for three models with 1, 4 and 8 million parameters at 3.6 bits per parameter: rising linearly, then levelling off at 3.6, 14.4 and 28.8 million bits")
    header(s, "Mỗi tham số nhớ được khoảng 3,6 bit" if vi else "Each parameter stores about 3.6 bits")
    p = Plot(s, 0, 60, 0, 32, right=190, bottom=88)
    p.axes([(k, num(k, lang, 0)) for k in (0, 10, 20, 30, 40, 50, 60)], [(v, str(v)) for v in (0, 8, 16, 24, 32)],
           "số chuỗi ngẫu nhiên, nghìn" if vi else "random sequences, thousands", "bit đã nhớ, triệu" if vi else "bits memorized, millions")
    for params, color in ((8, S1), (4, S2), (1, S3)):
        cap = params * 3.6
        knee = cap * 1e6 / 704 / 1000
        pts = [(0, 0), (knee, cap), (60, cap)]
        lines_chart(s, p, [(pts, color, None)], label_at_end=False)
        s.dot(p.px(knee), p.py(cap), color)
        s.text(p.right + 10, p.py(cap) + 4, (f"{params} triệu tham số: {num(cap, lang, 1)}" if vi else f"{params}M parameters: {num(cap, lang, 1)}"), 13, INK)
    s.text(24, s.height - 12, ("Minh họa theo Morris và cộng sự: mỗi chuỗi 64 token, từ vựng 2.048, nên chứa 64 × 11 = 704 bit." if vi
                               else "Illustration after Morris et al.: each sequence has 64 tokens from a vocabulary of 2,048, so it holds 64 × 11 = 704 bits."), 12, MUTED, italic=True)
    return s


def fig_probe(lang):
    vi = lang == "vi"
    s = Svg("Minh họa đầu dò tuyến tính trên hai chiều của kích hoạt: điểm trung thực nằm một bên đường ranh, điểm lừa dối nằm bên kia; sau huấn luyện, một số kích hoạt của câu trả lời lừa dối trôi sang phía trung thực" if vi
            else "Illustration of a linear probe on two dimensions of the activations: honest points lie on one side of the boundary, deceptive points on the other; after training, some activations of deceptive answers drift to the honest side")
    header(s, "Đầu dò đọc kích hoạt, và cách mô hình né nó" if vi else "A probe reads activations, and how a model dodges it")
    p = Plot(s, 0, 10, 0, 10, right=230, bottom=88)
    p.axes([(k, str(k)) for k in (0, 5, 10)], [(v, str(v)) for v in (0, 5, 10)], "chiều 1" if vi else "dimension 1", "chiều 2" if vi else "dimension 2")
    s.line(p.px(1), p.py(10), p.px(10), p.py(1), MUTED, 2, "6 4")
    honest = [(1.5, 2), (2.5, 3.2), (2, 4.5), (3.5, 2.2), (1.2, 5.6), (3.2, 4.1), (4.4, 1.4)]
    decept = [(7, 8), (8.2, 6.8), (6.5, 9), (8.8, 8.6), (7.8, 9.3), (9.2, 7.4)]
    drift = [(5.0, 3.6), (4.4, 4.8), (5.6, 2.9)]
    for pts, color in ((honest, S1), (decept, S2), (drift, S3)):
        for x, y in pts:
            s.dot(p.px(x), p.py(y), color, 6)
    for (x0, y0), (x1, y1) in zip([decept[2], decept[0], decept[1]], [drift[1], drift[0], drift[2]]):
        s.line(p.px(x0), p.py(y0), p.px(x1), p.py(y1), S3, 1.4, "3 3")
    s.text(p.right + 10, p.py(8), "lừa dối: đầu dò bắt được" if vi else "deceptive: probe fires", 13, INK)
    s.text(p.right + 10, p.py(5.2), "lừa dối nhưng kích hoạt" if vi else "deceptive, activations", 13, INK)
    s.text(p.right + 10, p.py(5.2) + 18, "trôi qua ranh giới" if vi else "drifted past the line", 13, INK)
    s.text(p.right + 10, p.py(2.4), "trung thực" if vi else "honest", 13, INK)
    for y, color in ((8, S2), (5.2, S3), (2.4, S1)):
        s.dot(p.right + 2, p.py(y), color, 6)
    s.text(24, s.height - 12, ("Minh họa, không phải số đo thật. Đường đứt: ranh giới quyết định của đầu dò hồi quy logistic." if vi
                               else "Illustration, not real measurements. Dashed line: the logistic-regression probe's decision boundary."), 12, MUTED, italic=True)
    return s


def fig_fair(lang):
    vi = lang == "vi"
    s = Svg("Tỉ lệ dương tính giả theo tỉ lệ nền p, khi giá trị dự đoán dương bằng 0,6 hoặc 0,7 và tỉ lệ âm tính giả bằng 0,3, theo đẳng thức của Chouldechova: hai nhóm có tỉ lệ nền 39% và 51% buộc phải có tỉ lệ dương tính giả khác nhau, khoảng 0,30 và 0,49" if vi
            else "False positive rate against the base rate p, with positive predictive value 0.6 or 0.7 and false negative rate 0.3, from Chouldechova’s identity: two groups with base rates of 39% and 51% must have different false positive rates, about 0.30 and 0.49")
    header(s, "Cùng độ chính xác, khác tỉ lệ nền, khác lỗi" if vi else "Same precision, different base rate, different errors")
    p = Plot(s, 0.1, 0.6, 0, 0.8, right=200, bottom=88)
    p.axes([(k / 10, num(k / 10, lang, 1)) for k in range(1, 7)], [(v / 10, num(v / 10, lang, 1)) for v in (0, 2, 4, 6, 8)],
           "tỉ lệ nền p của nhóm" if vi else "group base rate p", "tỉ lệ dương tính giả" if vi else "false positive rate")
    f = lambda q, ppv: q / (1 - q) * (1 - ppv) / ppv * 0.7
    for ppv, color in ((0.6, S1), (0.7, S2)):
        pts = [(q / 100, f(q / 100, ppv)) for q in range(10, 61, 2)]
        lines_chart(s, p, [(pts, color, None)], label_at_end=False)
        s.text(p.right + 10, p.py(f(0.6, ppv)) + 4, (f"PPV = {num(ppv, lang, 1)}" if vi else f"PPV = {num(ppv, lang, 1)}"), 13, INK)
    for q in (0.39, 0.51):
        s.line(p.px(q), p.py(0), p.px(q), p.py(f(q, 0.6)), MUTED, 1.2, "4 4")
        s.dot(p.px(q), p.py(f(q, 0.6)), S1)
        s.text(p.px(q) - 6, p.py(f(q, 0.6)) - 10, num(f(q, 0.6), lang, 2), 13, INK, anchor="end")
    s.text(24, s.height - 12, ("Tỉ lệ âm tính giả cố định 0,3. Tỉ lệ nền 39% và 51% lấy từ dữ liệu COMPAS trong bài của Chouldechova." if vi
                               else "False negative rate fixed at 0.3. Base rates of 39% and 51% are from the COMPAS data in Chouldechova’s paper."), 12, MUTED, italic=True)
    return s


def fig_laplace(lang):
    vi = lang == "vi"
    s = Svg("Hai phân phối Laplace với ε = 1, một quanh số đếm 100 của tập dữ liệu D, một quanh 101 của tập D′ có thêm một người; hai đường gần trùng nhau, và tại mọi điểm tỉ số của chúng nằm giữa 1/e và e" if vi
            else "Two Laplace distributions with ε = 1, one around the count 100 of dataset D, one around 101 of dataset D′ with one more person; the curves nearly overlap, and at every point their ratio lies between 1/e and e")
    header(s, "Nhiễu Laplace che đi một người" if vi else "Laplace noise hides one person")
    p = Plot(s, 96, 105, 0, 0.5, right=200, bottom=88)
    p.axes([(k, str(k)) for k in range(96, 106, 1)], [(v / 10, num(v / 10, lang, 1)) for v in range(0, 6)],
           "kết quả công bố" if vi else "published result", "mật độ" if vi else "density")
    import math
    for mu, color, lab in ((100, S1, "D: đếm đúng 100" if vi else "D: true count 100"), (101, S2, "D′: thêm một người" if vi else "D′: one more person")):
        pts = [(x / 20, 0.5 * math.exp(-abs(x / 20 - mu))) for x in range(96 * 20, 105 * 20 + 1)]
        lines_chart(s, p, [(pts, color, None)], label_at_end=False)
        s.text(p.right + 10, p.py(0.5) + (6 if mu == 100 else 28), lab, 13, INK)
        s.line(p.right - 4, p.py(0.5) + (2 if mu == 100 else 24), p.right + 6, p.py(0.5) + (2 if mu == 100 else 24), color, 3)
    s.text(24, s.height - 12, ("ε = 1, thang nhiễu 1/ε = 1. Tại mọi điểm, tỉ số hai mật độ nằm giữa 1/e ≈ 0,37 và e ≈ 2,72." if vi
                               else "ε = 1, noise scale 1/ε = 1. At every point, the ratio of the two densities lies between 1/e ≈ 0.37 and e ≈ 2.72."), 12, MUTED, italic=True)
    return s


def fig_adv(lang):
    vi = lang == "vi"
    s = Svg("Minh họa: với mô hình tuyến tính, nhiễu ε nhân dấu của trọng số làm điểm số đổi ε × 0,1 × n, tăng theo số chiều n; với ε = 0,007, ảnh MNIST 784 chiều đổi khoảng 0,55, ảnh 224 × 224 × 3 có 150.528 chiều đổi khoảng 105, vượt xa biên 5" if vi
            else "Illustration: for a linear model, noise ε times the sign of the weights changes the score by ε × 0.1 × n, growing with the dimension n; with ε = 0.007, a 784-dimensional MNIST image shifts by about 0.55, a 224 × 224 × 3 image with 150,528 dimensions by about 105, far past a margin of 5")
    header(s, "Nhiễu nhỏ ở mỗi chiều, cộng lại thành lớn" if vi else "Small noise per dimension adds up to a lot")
    p = Plot(s, 10, 1e6, 0.01, 1000, xlog=True, ylog=True, right=200, bottom=88)
    sup = {1: "10", 2: "10²", 3: "10³", 4: "10⁴", 5: "10⁵", 6: "10⁶"}
    p.axes([(10 ** k, sup[k]) for k in range(1, 7)], [(10.0 ** k, num(10.0 ** k, lang, 2 if k < 0 else 0)) for k in range(-2, 4)],
           "số chiều n của đầu vào" if vi else "input dimension n", "điểm số đổi bao nhiêu" if vi else "change in score")
    f = lambda n: 0.007 * 0.1 * n
    lines_chart(s, p, [([(10, f(10)), (1e6, f(1e6))], S1, None)], label_at_end=False)
    s.line(p.px(10), p.py(5), p.px(1e6), p.py(5), S2, 1.6, "6 4")
    s.text(p.right + 10, p.py(5) + 4, "biên 5: đủ để đổi lớp" if vi else "margin 5: enough to flip", 13, INK)
    s.text(p.right + 10, p.py(f(1e6)) + 4, "ε = 0,007" if vi else "ε = 0.007", 13, INK)
    for n, lab in ((784, "MNIST"), (150528, "ImageNet")):
        s.dot(p.px(n), p.py(f(n)), S1)
        s.text(p.px(n) + 8, p.py(f(n)) + 18, f"{lab}: {num(f(n), lang, 2 if n < 1000 else 0)}", 13, INK)
    s.text(24, s.height - 12, ("Minh họa theo lập luận tuyến tính của Goodfellow và cộng sự, giả sử trọng số trung bình có độ lớn 0,1." if vi
                               else "Illustration of Goodfellow et al.’s linearity argument, assuming weights of average magnitude 0.1."), 12, MUTED, italic=True)
    return s


def fig_bellman(lang):
    vi = lang == "vi"
    s = Svg("Giá trị của năm ô trên một hành lang, phần thưởng 1 khi bước vào đích ở bên phải ô 5, hệ số chiết khấu 0,9: ô 5 bằng 1, ô 4 bằng 0,9, ô 3 bằng 0,81, ô 2 bằng 0,729, ô 1 bằng 0,656" if vi
            else "Values of five cells along a corridor, with reward 1 for stepping into the goal to the right of cell 5 and discount 0.9: cell 5 is 1, cell 4 is 0.9, cell 3 is 0.81, cell 2 is 0.729, cell 1 is 0.656")
    header(s, "Phương trình Bellman: giá trị lan ngược từ đích" if vi else "The Bellman equation: value spreads back from the goal")
    groups = [((f"ô {k}" if vi else f"cell {k}"), [round(0.9 ** (5 - k), 3)], ("cách đích " if vi else "steps: ") + str(6 - k)) for k in range(1, 6)]
    grouped_bars(s, groups, [S1], [], 1, (0, 0.25, 0.5, 0.75, 1), lambda v: num(v, lang, 3 if v < 0.8 and v not in (0, 0.25, 0.5, 0.75) else 2), lang, left=70, group=120, bar=60, digits=3)
    s.text(24, s.height - 12, ("V(ô) = 0 + 0,9 × V(ô bên phải); bước vào đích được 1. Đi sang trái chỉ làm xa đích nên không bao giờ tốt hơn." if vi
                               else "V(cell) = 0 + 0.9 × V(cell to the right); stepping into the goal earns 1. Moving left only takes you further away, so it is never better."), 12, MUTED, italic=True)
    return s


def fig_arc(lang):
    vi = lang == "vi"
    s = Svg("Độ chính xác trên ARC-AGI-2 theo chi phí mỗi bài, thang logarit: giải Kaggle cao nhất 24% với 0,20 đô la, Gemini 3 Pro 31% với 0,81 đô la, thêm vòng tinh chỉnh của Poetiq 54% với 31 đô la; người thử làm đúng 66% số lượt" if vi
            else "Accuracy on ARC-AGI-2 against cost per task, log scale: the top Kaggle entry 24% at $0.20, Gemini 3 Pro 31% at $0.81, with Poetiq’s refinement loop 54% at $31; human testers succeeded on 66% of attempts")
    header(s, "ARC-AGI-2: điểm tăng, nhưng chi phí tăng nhanh hơn" if vi else "ARC-AGI-2: scores rise, but costs rise faster")
    p = Plot(s, 0.1, 100, 0, 100, xlog=True, right=200, bottom=88)
    p.axes([(v, (num(v, lang, 2 if v < 1 else 0))) for v in (0.1, 1, 10, 100)], [(v, f"{v}%") for v in (0, 25, 50, 75, 100)],
           "chi phí mỗi bài, đô la" if vi else "cost per task, dollars", "độ chính xác" if vi else "accuracy")
    s.line(p.px(0.1), p.py(66), p.px(100), p.py(66), S2, 1.6, "6 4")
    s.text(p.right + 10, p.py(66) + 4, "người thử: 66% lượt" if vi else "human testers: 66%", 13, INK)
    pts = [(0.20, 24, "Kaggle 24%"), (0.81, 31, "Gemini 3 Pro 31%"), (31, 54, "+ Poetiq 54%")]
    lines_chart(s, p, [([(0.81, 31), (31, 54)], S1, None)], label_at_end=False)
    for x, y, lab in pts:
        s.dot(p.px(x), p.py(y), S1 if x > 0.5 else S3, 6)
        s.text(p.px(x) + 10, p.py(y) + 18, lab, 13, INK)
    s.text(24, s.height - 12, ("Theo báo cáo kỹ thuật ARC Prize 2025 và bài báo ARC-AGI-2." if vi
                               else "After the ARC Prize 2025 technical report and the ARC-AGI-2 paper."), 12, MUTED, italic=True)
    return s


def fig_lora(lang):
    vi = lang == "vi"
    s = Svg("Số tham số cần huấn luyện cho một ma trận 12.288 × 12.288 của GPT-3: tinh chỉnh toàn bộ cần khoảng 151 triệu, LoRA hạng r cần r × 24.576, chẳng hạn 98.304 với r = 4, ít hơn khoảng 1.536 lần" if vi
            else "Trainable parameters for one 12,288 × 12,288 matrix of GPT-3: full fine-tuning needs about 151 million, LoRA of rank r needs r × 24,576, for example 98,304 at r = 4, about 1,536 times fewer")
    header(s, "LoRA: học một bản cập nhật hạng thấp" if vi else "LoRA: learning a low-rank update")
    p = Plot(s, 1, 1000, 1e4, 1e9, xlog=True, ylog=True, right=200, bottom=88)
    sup = {4: "10⁴", 5: "10⁵", 6: "10⁶", 7: "10⁷", 8: "10⁸", 9: "10⁹"}
    p.axes([(v, num(v, lang, 0)) for v in (1, 10, 100, 1000)], [(10.0 ** k, sup[k]) for k in range(4, 10)],
           "hạng r" if vi else "rank r", "tham số cần huấn luyện" if vi else "trainable parameters")
    full = 12288 * 12288
    s.line(p.px(1), p.py(full), p.px(1000), p.py(full), S2, 2, "6 4")
    s.text(p.right + 10, p.py(full) + 4, "toàn bộ: ≈ 151 triệu" if vi else "full: ≈ 151 million", 13, INK)
    lines_chart(s, p, [([(1, 24576), (1000, 24576000)], S1, None)], label_at_end=False)
    s.text(p.right + 10, p.py(24576000) + 4, "LoRA: r × 24.576" if vi else "LoRA: r × 24,576", 13, INK)
    s.dot(p.px(4), p.py(98304), S1)
    s.text(p.px(4) + 10, p.py(98304) + 18, ("r = 4: 98.304" if vi else "r = 4: 98,304"), 13, INK)
    s.text(24, s.height - 12, ("Với ma trận d × k, LoRA thay cập nhật d × k bằng tích B × A, B có d × r và A có r × k số." if vi
                               else "For a d × k matrix, LoRA replaces the d × k update with the product B × A, where B has d × r and A has r × k entries."), 12, MUTED, italic=True)
    return s


def fig_hle(lang):
    vi = lang == "vi"
    s = Svg("Độ chính xác và sai số hiệu chuẩn trên Humanity's Last Exam theo bảng xếp hạng của nhóm tác giả: GPT-4o 2,7% và 89%, o1 8,0% và 83%, Gemini 2.5 Pro 21,6% và 72%, GPT-5 25,3% và 50%, Gemini 3 Pro 38,3% và 57,2%" if vi
            else "Accuracy and calibration error on Humanity's Last Exam from the authors' leaderboard: GPT-4o 2.7% and 89%, o1 8.0% and 83%, Gemini 2.5 Pro 21.6% and 72%, GPT-5 25.3% and 50%, Gemini 3 Pro 38.3% and 57.2%")
    header(s, "Điểm tăng, nhưng mô hình vẫn tự tin quá mức" if vi else "Scores rise, but models stay overconfident")
    groups = [("GPT-4o", [2.7, 89], ""), ("o1", [8.0, 83], ""), ("Gemini 2.5 Pro", [21.6, 72], ""), ("GPT-5", [25.3, 50], ""), ("Gemini 3 Pro", [38.3, 57.2], "")]
    grouped_bars(s, groups, [S1, S2], ["độ chính xác" if vi else "accuracy", "sai số hiệu chuẩn" if vi else "calibration error"], 100, (0, 25, 50, 75, 100), lambda v: num(v, lang, 0) + "%", lang, left=60, group=92, bar=36, digits=1)
    s.text(24, s.height - 12, ("Theo bảng xếp hạng tại lastexam.ai; sai số hiệu chuẩn càng thấp càng tốt." if vi
                               else "From the leaderboard at lastexam.ai; lower calibration error is better."), 12, MUTED, italic=True)
    return s


def fig_lottery(lang):
    vi = lang == "vi"
    s = Svg("Tỉ lệ trọng số còn lại khi mỗi vòng tỉa 20%: 51,3% sau 3 vòng, 21,1% sau 7 vòng, 3,6% sau 15 vòng; trên Lenet với MNIST, mạng con 21,1% học nhanh nhất, còn mạng con 3,6% lùi về mức của mạng gốc" if vi
            else "Share of weights left when each round prunes 20%: 51.3% after 3 rounds, 21.1% after 7 rounds, 3.6% after 15 rounds; on Lenet with MNIST, the 21.1% subnetwork learns fastest, while the 3.6% subnetwork falls back to the original network's level")
    header(s, "Tỉa dần 20% mỗi vòng" if vi else "Pruning 20% per round")
    p = Plot(s, 0, 16, 0, 100, right=230, bottom=88)
    p.axes([(k, str(k)) for k in (0, 4, 8, 12, 16)], [(v, f"{v}%") for v in (0, 25, 50, 75, 100)],
           "số vòng tỉa" if vi else "pruning rounds", "trọng số còn lại" if vi else "weights remaining")
    pts = [(n, 100 * 0.8 ** n) for n in range(0, 17)]
    lines_chart(s, p, [(pts, S1, None)], label_at_end=False)
    notes = [(3, "51,3%: nhanh hơn mạng gốc" if vi else "51.3%: faster than original"),
             (7, "21,1%: học nhanh nhất" if vi else "21.1%: learns fastest"),
             (15, "3,6%: lùi về mức mạng gốc" if vi else "3.6%: back to original level")]
    for n, lab in notes:
        y = 100 * 0.8 ** n
        s.dot(p.px(n), p.py(y), S2 if n == 7 else S1, 6)
    s.text(p.right + 10, p.py(80), notes[0][1], 13, INK)
    s.text(p.right + 10, p.py(55), notes[1][1], 13, INK)
    s.text(p.right + 10, p.py(30), notes[2][1], 13, INK)
    s.text(24, s.height - 12, ("Theo Frankle và Carbin, Lenet trên MNIST: tỉa lặp, sau mỗi vòng đặt trọng số còn lại về giá trị khởi tạo ban đầu." if vi
                               else "After Frankle and Carbin, Lenet on MNIST: iterative pruning, resetting the surviving weights to their initial values after each round."), 12, MUTED, italic=True)
    return s


def fig_implicit(lang):
    vi = lang == "vi"
    s = Svg("Gradient descent trên bài toán một phương trình hai ẩn x₁ + 2x₂ = 4: mọi điểm trên đường thẳng đều khớp; bắt đầu từ gốc tọa độ, nó đi thẳng tới (0,8; 1,6), lời giải có chuẩn nhỏ nhất; bắt đầu từ (3; 0), nó tới (3,2; 0,4)" if vi
            else "Gradient descent on one equation in two unknowns, x₁ + 2x₂ = 4: every point on the line fits; starting from the origin, it goes straight to (0.8, 1.6), the minimum-norm solution; starting from (3, 0), it reaches (3.2, 0.4)")
    header(s, "Cùng khớp dữ liệu, gradient descent chọn lời giải nào" if vi else "All fit the data: which solution does gradient descent pick")
    p = Plot(s, 0, 4, 0, 2.5, right=230, bottom=88)
    p.axes([(k, str(k)) for k in range(0, 5)], [(v, num(v, lang, 1)) for v in (0, 0.5, 1, 1.5, 2, 2.5)], "x₁", "x₂")
    s.line(p.px(0), p.py(2), p.px(4), p.py(0), S2, 2.2)
    s.text(p.right + 10, p.py(2.2), "x₁ + 2x₂ = 4: mọi điểm đều khớp" if vi else "x₁ + 2x₂ = 4: every point fits", 13, INK)
    for (x0, y0), (x1, y1), color in (((0, 0), (0.8, 1.6), S1), ((3, 0), (3.2, 0.4), S3)):
        s.line(p.px(x0), p.py(y0), p.px(x1), p.py(y1), color, 2, "5 4")
        s.dot(p.px(x0), p.py(y0), color)
        s.dot(p.px(x1), p.py(y1), color, 6)
    s.text(p.right + 10, p.py(1.4), ("từ (0; 0) tới (0,8; 1,6):" if vi else "from (0, 0) to (0.8, 1.6):"), 13, INK)
    s.text(p.right + 10, p.py(1.4) + 18, ("chuẩn nhỏ nhất ≈ 1,79" if vi else "smallest norm ≈ 1.79"), 13, INK)
    s.text(p.right + 10, p.py(0.6), ("từ (3; 0) tới (3,2; 0,4):" if vi else "from (3, 0) to (3.2, 0.4):"), 13, INK)
    s.text(p.right + 10, p.py(0.6) + 18, ("chuẩn ≈ 3,22" if vi else "norm ≈ 3.22"), 13, INK)
    s.text(24, s.height - 12, ("Mỗi bước, gradient của ½(x₁ + 2x₂ − 4)² song song với (1; 2), nên mọi bước đều đi theo hướng (1; 2)." if vi
                               else "At each step, the gradient of ½(x₁ + 2x₂ − 4)² is parallel to (1, 2), so every step moves in the direction (1, 2)."), 12, MUTED, italic=True)
    return s


FIGURES = {
    "t12-ham-kich-hoat.svg": fig_activation,
    "t13-lan-truyen-nguoc.svg": fig_backprop,
    "t15-attention.svg": fig_attention,
    "t16-chi-phi-ngu-canh.svg": fig_context,
    "t17-luat-co-gian.svg": fig_scaling,
    "t18-bradley-terry.svg": fig_bradley_terry,
    "t19-bieu-do-tin-cay.svg": fig_reliability,
    "t20-recall-at-k.svg": fig_recall,
    "t21-vong-lap-agent.svg": fig_agent_loop,
    "t21-chuoi-buoc.svg": fig_chain,
    "t22-chen-lenh.svg": fig_injection,
    "t23-pheu-chat-luong.svg": fig_funnel,
    "t24-moe.svg": fig_moe,
    "t25-giai-ma-suy-doan.svg": fig_speculative,
    "t26-tri-nho-trang-thai.svg": fig_decay,
    "t27-bo-phieu.svg": fig_vote,
    "t28-clip.svg": fig_clip,
    "t29-khuech-tan.svg": fig_diffusion,
    "t30-da-agent.svg": fig_multi_agent,
    "t31-giam-kep.svg": fig_double_descent,
    "t32-dot-sinh.svg": fig_emergence,
    "t33-chong-chap.svg": fig_superposition,
    "t34-buc-tuong-du-lieu.svg": fig_data_wall,
    "t35-do-dai-nhiem-vu.svg": fig_horizon,
    "t36-goodhart.svg": fig_goodhart,
    "t38-do-sau-tuan-tu.svg": fig_depth,
    "t39-cham-diem.svg": fig_scoring,
    "t40-sup-do-mo-hinh.svg": fig_collapse,
    "t41-watermark.svg": fig_watermark,
    "t42-ban-do-gioi-han.svg": fig_limits_map,
    "t43-alphafold.svg": fig_rmsd,
    "t45-giam-sat-suy-nghi.svg": fig_monitor,
    "t46-tinh-toan-suy-luan.svg": fig_test_time,
    "t47-chung-cat.svg": fig_soft_targets,
    "t49-the-gioi-khoi.svg": fig_blocks,
    "t50-be-khoa.svg": fig_best_of_n,
    "t52-mai-sac.svg": fig_sharpen,
    "t54-quen-co-chu-dich.svg": fig_unlearn,
    "t55-rope.svg": fig_rope,
    "t56-nhan-biet-danh-gia.svg": fig_eval_awareness,
    "t58-diem-cao-nhat.svg": fig_max_noise,
    "t60-mo-hinh-video.svg": fig_video,
    "t61-tim-lo-hong.svg": fig_cyber,
    "t62-khoang-cach-don-vi.svg": fig_unit_distance,
    "t63-tang-toc-nghien-cuu.svg": fig_rd_speed,
    "t64-nhieu-agent.svg": fig_parallel_agents,
    "t65-hoc-trong-ngu-canh.svg": fig_icl_gd,
    "t66-so-mu-co-gian.svg": fig_manifold,
    "t67-ria-on-dinh.svg": fig_stability,
    "t68-lech-can-chinh.svg": fig_emergent_misalignment,
    "t69-che-do-luoi.svg": fig_lazy,
    "t70-hai-khoi.svg": fig_two_blocks,
    "t71-suy-luan-an.svg": fig_latent,
    "t72-bieu-dien-chung.svg": fig_platonic,
    "t73-du-doan-do-quen.svg": fig_forgetting,
    "t74-chung-cat-on-policy.svg": fig_opd,
    "t75-khuech-tan-van-ban.svg": fig_dllm,
    "t76-do-tin-cay.svg": fig_pass_hat_k,
    "t77-transformer-gon.svg": fig_succinct,
    "t78-chieu-vc.svg": fig_vc,
    "t79-dung-luong-nho.svg": fig_capacity,
    "t80-dau-do-lua-doi.svg": fig_probe,
    "t81-cong-bang-nhom.svg": fig_fair,
    "t82-rieng-tu-vi-phan.svg": fig_laplace,
    "t83-vi-du-doi-khang.svg": fig_adv,
    "t84-bellman-alphazero.svg": fig_bellman,
    "t85-arc-agi.svg": fig_arc,
    "t86-lora.svg": fig_lora,
    "t87-ky-thi-cuoi.svg": fig_hle,
    "t88-ve-so.svg": fig_lottery,
    "t89-thien-lech-ngam.svg": fig_implicit,
}

if __name__ == "__main__":
    for lang, folder in OUT.items():
        for name, make in FIGURES.items():
            make(lang).save(folder / name)
    print(f"{len(FIGURES)} hình × {len(OUT)} bản")
