#!/usr/bin/env python3
"""So sánh hai notebook (.ipynb) từng ô, dùng cho bảng thay đổi S01.

Cách chạy:
    python diff_notebooks.py <notebook_goc.ipynb> <notebook_ban_nop.ipynb>
    python diff_notebooks.py goc.ipynb nop.ipynb --show   # in thêm nội dung ô

Cách đếm (nêu rõ trong báo cáo):
- Mỗi ô được so bằng (loại ô, nội dung source). Bỏ qua output, execution_count, metadata.
- Chỉ khác khoảng trắng ở cuối dòng hoặc cuối ô thì vẫn coi là giống nhau.
- "Ô khác bản gốc" = số ô của bản nộp bị sửa (khác một ô gốc) + số ô thêm mới.
- Các ô của bản gốc bị xóa được liệt kê riêng, không tính vào số trên.
- Trong một đoạn ô bị thay đổi, ô gốc được ghép với ô của bản nộp theo độ giống nhau về nội dung
  (từ ngưỡng 0,6 trở lên, giữ đúng thứ tự), không ghép theo vị trí. Ô không ghép được là ô thêm mới
  hoặc ô bị xóa. Cách này tránh ghép nhầm khi có ô mới chèn vào trước một ô gốc đã sửa.
  Nếu giữa hai ô đã ghép chỉ còn đúng một ô gốc chưa ghép và có ô nộp cùng loại ở cùng chỗ, ô đó được coi
  là ô gốc đã viết lại (độ giống thấp vì nội dung đổi nhiều), nên tính là ô sửa.
- Số ô của bản nộp đếm từ 0, giống cách ghi trong S01.
"""
import argparse
import difflib
import json
import sys


def load_cells(path):
    with open(path, encoding="utf-8") as f:
        nb = json.load(f)
    cells = []
    for c in nb.get("cells", []):
        src = c.get("source", "")
        if isinstance(src, list):
            src = "".join(src)
        src = "\n".join(line.rstrip() for line in src.rstrip().split("\n"))
        cells.append((c.get("cell_type", "?"), src))
    return cells


THRESHOLD = 0.6   # độ giống tối thiểu để coi hai ô là "cùng một ô đã sửa"


def similarity(x, y):
    if x[0] != y[0]:                       # khác loại ô (code / markdown) thì không ghép
        return 0.0
    return difflib.SequenceMatcher(a=x[1], b=y[1], autojunk=False).ratio()


def pair_block(a_cells, b_cells):
    """Ghép ô gốc với ô nộp trong một đoạn thay đổi, giữ thứ tự, tối đa tổng độ giống.
    Trả về danh sách cặp (chỉ số trong a_cells, chỉ số trong b_cells)."""
    na, nb = len(a_cells), len(b_cells)
    sim = [[similarity(a_cells[i], b_cells[j]) for j in range(nb)] for i in range(na)]
    best = [[0.0] * (nb + 1) for _ in range(na + 1)]
    for i in range(na - 1, -1, -1):
        for j in range(nb - 1, -1, -1):
            take = sim[i][j] + best[i + 1][j + 1] if sim[i][j] >= THRESHOLD else -1.0
            best[i][j] = max(best[i + 1][j], best[i][j + 1], take)
    pairs, i, j = [], 0, 0
    while i < na and j < nb:
        take = sim[i][j] + best[i + 1][j + 1] if sim[i][j] >= THRESHOLD else -1.0
        if take >= 0 and abs(best[i][j] - take) < 1e-12:
            pairs.append((i, j)); i += 1; j += 1
        elif abs(best[i][j] - best[i + 1][j]) < 1e-12:
            i += 1
        else:
            j += 1
    # Vòng 2: giữa hai ô đã ghép, nếu chỉ còn đúng một ô gốc chưa ghép và có ô nộp cùng loại chưa ghép
    # ở cùng chỗ, coi đó là ô gốc đã được viết lại (nội dung đổi nhiều nên độ giống thấp).
    anchors = [(-1, -1)] + sorted(pairs) + [(na, nb)]
    extra = []
    for (i0, j0), (i1, j1) in zip(anchors, anchors[1:]):
        gap_a = list(range(i0 + 1, i1))
        gap_b = list(range(j0 + 1, j1))
        if len(gap_a) == 1:
            same = [q for q in gap_b if a_cells[gap_a[0]][0] == b_cells[q][0]]
            if same:
                extra.append((gap_a[0], max(same, key=lambda q: sim[gap_a[0]][q])))
    return sorted(pairs + extra)


def preview(cell, n=70):
    kind, src = cell
    first = src.strip().split("\n")[0] if src.strip() else "(ô trống)"
    return f"[{kind}] {first[:n]}"


def main():
    ap = argparse.ArgumentParser(description="So sánh hai notebook từng ô.")
    ap.add_argument("goc", help="notebook gốc của thầy")
    ap.add_argument("nop", help="notebook bản nộp")
    ap.add_argument("--show", action="store_true",
                    help="in thêm nội dung ô khác nhau")
    args = ap.parse_args()

    a = load_cells(args.goc)
    b = load_cells(args.nop)
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)

    sua, them, xoa = [], [], []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        if tag == "replace":
            # ghép theo độ giống nội dung; ô không ghép được là ô thêm hoặc ô xóa
            if i2 - i1 == 1 and j2 - j1 == 1 and a[i1][0] == b[j1][0]:
                pairs = [(0, 0)]                 # một ô gốc đổi thành đúng một ô cùng loại: coi là viết lại ô đó
            else:
                pairs = pair_block(a[i1:i2], b[j1:j2])
            used_a = {i1 + p for p, _ in pairs}
            used_b = {j1 + q for _, q in pairs}
            for p, q in pairs:
                sua.append((i1 + p, j1 + q))
            them.extend(j for j in range(j1, j2) if j not in used_b)
            xoa.extend(i for i in range(i1, i2) if i not in used_a)
        elif tag == "insert":
            them.extend(range(j1, j2))
        elif tag == "delete":
            xoa.extend(range(i1, i2))

    sua.sort(key=lambda t: t[1]); them.sort(); xoa.sort()
    print(f"Bản gốc : {args.goc} ({len(a)} ô)")
    print(f"Bản nộp : {args.nop} ({len(b)} ô)")
    print()
    print(f"Ô bị sửa   : {len(sua)}")
    print(f"Ô thêm mới : {len(them)}")
    print(f"Ô bị xóa   : {len(xoa)} (ô của bản gốc, không tính vào số bên dưới)")
    print(f"==> Ô của bản nộp khác bản gốc (sửa + thêm): {len(sua) + len(them)}")
    print()

    print("Ô bị sửa (số ô bản nộp <- số ô bản gốc):")
    for i, j in sua:
        print(f"  {j:>3} <- {i:>3}  {preview(b[j])}")
        if args.show:
            print("      --- gốc ---\n      " + a[i][1].replace("\n", "\n      "))
            print("      --- nộp ---\n      " + b[j][1].replace("\n", "\n      "))
    print("Ô thêm mới (số ô bản nộp):")
    for j in them:
        print(f"  {j:>3}        {preview(b[j])}")
        if args.show:
            print("      " + b[j][1].replace("\n", "\n      "))
    print("Ô bị xóa (số ô bản gốc):")
    for i in xoa:
        print(f"  {i:>3}        {preview(a[i])}")
        if args.show:
            print("      " + a[i][1].replace("\n", "\n      "))

    return 0


if __name__ == "__main__":
    sys.exit(main())
