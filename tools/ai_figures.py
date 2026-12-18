"""Vẽ các hình SVG cho cuốn AI qua thí nghiệm (bản Việt và bản Anh).

Chạy: python -X utf8 tools/ai_figures.py
Hình được ghi vào manuscripts/<sách>/hinh/ và khai báo trong "assets" của manifest.
"""
from math import exp, log10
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
}

if __name__ == "__main__":
    for lang, folder in OUT.items():
        for name, make in FIGURES.items():
            make(lang).save(folder / name)
    print(f"{len(FIGURES)} hình × {len(OUT)} bản")
