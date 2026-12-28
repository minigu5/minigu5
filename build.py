"""Claude Code 화면 모양의 cli.svg를 만든다: python3 build.py
색은 Claude Code v2.1.352 다크 테마 화면을 tmux로 캡처한 값이다."""
from html import escape
from pathlib import Path
from unicodedata import east_asian_width as eaw
CW, LH, PAD, COLS = 8, 22, 22, 74
ORANGE, DIM, WHITE, BLUE, PINK, LINE, BAR = "#d77757", "#a8a8a8", "#ffffff", "#b1b9f9", "#ff6b80", "#888888", "#323232"
TEXT, BG = "#e6e6e6", "#0c0c0c"
PROJECTS = [
    ("대곽나루", "학교 GPU 컴퓨터를 브라우저로 빌려 써요"),
    ("nuches", "그걸 다른 학교도 깔아 쓸 수 있게 만들었어요"),
    ("omm", "내 컴퓨터에서 돌아갈 AI 모델을 골라 깔아 줘요"),
    ("dshs.dev", "학교 친구들이 만든 프로그램이 모여요"),
    ("hwip", "AI 답변 수식을 한글 수식으로 바꿔 줘요"),
    ("영화대교", "영화 동아리 자리 고르고 팝콘도 시켜요"),
    ("dorm", "기숙사 어디서 LTE가 잘 터지는지 재요"),
    ("linux_agent_control", "폰으로 Claude Code를 열고 닫아요"),
]
def width(s): return sum(2 if eaw(c) in "WF" else 1 for c in s)
def text(col, row, s, fill=TEXT, bold=False):
    if any(eaw(c) in "WF" for c in s):  # 한글은 칸에 맞추면 자간이 벌어져 그대로 둔다
        return f'<text x="{PAD+col*CW}" y="{PAD+row*LH+15.5}" fill="{fill}">{escape(s)}</text>'
    out = []
    # 글꼴이 달라도 칸이 맞도록 단어마다 자리를 고정한다
    for word in s.split(" "):
        if word:
            w = width(word) * CW
            out.append(f'<text x="{PAD+col*CW}" y="{PAD+row*LH+15.5}" fill="{fill}" textLength="{w}" lengthAdjust="spacing"{" font-weight=\"700\"" if bold else ""}>{escape(word)}</text>')
        col += width(word) + 1
    return "".join(out)
QUAD = {"▐": "0101", "▛": "1110", "█": "1111", "▝": "0100", "▜": "1101", "▀": "1100"}
def mascot():
    o = [f'<rect x="{PAD+2*CW}" y="{PAD}" width="{5*CW}" height="{LH*2}" fill="#000"/>']
    for r, line in enumerate((" ▐▛███▛█", "▝▜██████▀", " ▝▝   ▝▝")):
        for c, ch in enumerate(line):
            for i, on in enumerate(QUAD.get(ch, "")):
                if on == "1":
                    o.append(f'<rect x="{PAD+c*CW+i%2*CW/2}" y="{PAD+r*LH+i//2*LH/2}" width="{CW/2+.3}" height="{LH/2+.3}" fill="{ORANGE}"/>')
    return f'<g shape-rendering="crispEdges">{"".join(o)}</g>'
def ask(row, s):
    return f'<rect x="{PAD}" y="{PAD+row*LH}" width="{COLS*CW}" height="{LH}" fill="{BAR}"/>' + text(0, row, "❯", DIM) + text(2, row, s, WHITE)
def arrows(col, row):  # ⏵⏵는 글꼴에 없는 경우가 많아 도형으로 그린다
    x, y = PAD + col*CW, PAD + row*LH + 7
    return "".join(f'<path d="M{x+d} {y}l8 5.5l-8 5.5z" fill="{PINK}"/>' for d in (0, 9))
def rule(row): return f'<rect x="{PAD}" y="{PAD+row*LH+LH/2}" width="{COLS*CW}" height="1" fill="{LINE}"/>'
steps = [(0, mascot() + text(12, 0, "minigu5", TEXT, True) + text(12, 1, "TypeScript, JavaScript, Python", DIM) + text(12, 2, "~/Project", DIM))]
steps.append((.6, ask(4, "요즘 뭐 만들어?")))
steps.append((1.3, text(2, 6, "Listed", DIM) + text(9, 6, "1", DIM, True) + text(11, 6, "directory", DIM)))
steps.append((1.9, text(0, 8, "●", WHITE) + text(2, 8, "학교에서 쓰는 거랑 이것저것 만들어요.")))
for i, (n, d) in enumerate(PROJECTS):
    steps.append((2.2 + i*.16, text(2, 10+i, n, BLUE) + text(24, 10+i, d)))
steps.append((3.8, text(0, 19, "✻ Sautéed for 2s", DIM)))
steps.append((0, rule(21) + text(0, 22, "❯") + f'<rect class="cur" x="{PAD+2*CW}" y="{PAD+22*LH+3}" width="{CW}" height="16" fill="{TEXT}"/>' + rule(23)
              + arrows(2, 24) + text(5, 24, "bypass permissions on", PINK) + text(27, 24, "(shift+tab to cycle)", DIM)))
W, H = PAD*2 + COLS*CW, PAD*2 + 25*LH
css = """text{font:13.4px ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono","Apple SD Gothic Neo","Malgun Gothic","Noto Sans CJK KR",monospace}
.s{animation:show .01s backwards}.cur{animation:blink 1.1s steps(1) infinite}
@keyframes show{from{opacity:0}}@keyframes blink{50%{opacity:0}}
@media (prefers-reduced-motion:reduce){.s,.cur{animation:none}}"""
body = "".join(f'<g class="s" style="animation-delay:{t:.2f}s">{b}</g>' if t else f"<g>{b}</g>" for t, b in steps)
Path(__file__).with_name("cli.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><style>{css}</style><rect width="{W}" height="{H}" rx="10" fill="{BG}"/>{body}</svg>\n')
