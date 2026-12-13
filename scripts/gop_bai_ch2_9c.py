#!/usr/bin/env python3
"""Helper gộp các bài CÙNG LỆNH (cùng mức, cùng mạch, không TN/lời văn/ví dụ)
cho 4 phiếu chương II Đại số 9C (Thầy chốt 12/12/2026).

Nguyên tắc:
- Gọi ở cuối build_seed()/dung_seed()/lap_seed() — SAU khi SymPy và ghép lời giải Gemini chạy xong.
- Bảo toàn 100% nội dung đề, nguồn [[nguon:...]], lời giải, đáp số (nếu có) và mã dang_id (nối bằng '+').
- Đánh lại số Bài 1..N liên tục và cập nhật mọi tham chiếu "Bài X--Y" / "Bài X" trong
  "Đích của buổi học" và teacher_note.
"""
from __future__ import annotations

import re
import string

_NGUON_RE = re.compile(r"\s*\[\[nguon:([^\]]+)\]\]")
_THE_RE = re.compile(r"\[(NB|TH|VD|VDC)\]")
# Tách các ý a) [NB] ... / 1) [NB] ... trong statement
_ITEM_SPLIT_RE = re.compile(
    r"(?:^|\[\[br\]\]|\\qquad\s*|;\s*|\s+)(?=(?:[a-z]|[1-9])\)\s*\[(?:NB|TH|VD|VDC)\])"
)
_ITEM_HEAD_RE = re.compile(r"^(?:[a-z]|[1-9])\)\s*(\[(?:NB|TH|VD|VDC)\])\s*(.+)$", re.DOTALL)

# Tiền tố lệnh phổ biến cho bài đơn (1 ý)
_DEFAULT_PREFIX_RE = re.compile(
    r"^(?:"
    r"Giải\s+(?:các\s+)?(?:bất\s+)?phương\s+trình(?:\s+sau)?\s*:?\s*"
    r"|Phân\s+tích\s+(?:các\s+)?đa\s+thức(?:\s+sau)?\s+thành\s+nhân\s+tử\s*:?\s*"
    r"|Tính\s*:\s*"
    r"|Không\s+thực\s+hiện\s+phép\s+tính,\s+hãy\s+so\s+sánh\s*:\s*"
    r")",
    re.IGNORECASE,
)

# Tách các ý a) ... / 1) ... trong solution (chỉ đầu dòng hoặc sau [[br]] + optional \hspace*{...})
_SOL_SPLIT_RE = re.compile(
    r"(?:^|(?<=\[\[br\]\]))(?:\\hspace\*\{[^}]*\})?\s*(?=(?:[a-z]|[1-9])\)\s+)"
)
_SOL_HEAD_RE = re.compile(r"^(?:\\hspace\*\{[^}]*\})?\s*(?:[a-z]|[1-9])\)\s*(.+)$", re.DOTALL)


def _tach_statement(stmt: str, strip_re: re.Pattern[str]) -> tuple[list[tuple[str, str]], list[str]]:
    """Trả về ([(tag, body), ...], [nguon, ...])."""
    nguons: list[str] = []
    for m in _NGUON_RE.finditer(stmt):
        for part in m.group(1).split(";"):
            p = part.strip()
            if p and p not in nguons:
                nguons.append(p)
    clean = _NGUON_RE.sub("", stmt).strip()

    # Kiểm tra xem có ý nhỏ `a) [NB]` hay `1) [NB]` không
    if re.search(r"(?:^|\[\[br\]\]|\s)(?:[a-z]|[1-9])\)\s*\[(?:NB|TH|VD|VDC)\]", clean):
        # Bỏ phần lệnh dẫn trước ý đầu tiên
        m_first = re.search(r"(?:^|\[\[br\]\]|\s)((?:[a-z]|[1-9])\)\s*\[(?:NB|TH|VD|VDC)\])", clean)
        assert m_first, f"Không tìm thấy ý đầu trong: {clean[:80]}"
        tail = clean[m_first.start(1):]
        # Tách từng ý: tìm mọi vị trí bắt đầu của `x) [BAND]`
        starts = [m.start() for m in re.finditer(r"(?:^|(?<=[\s\]\;]))(?:[a-z]|[1-9])\)\s*\[(?:NB|TH|VD|VDC)\]", tail)]
        # Dự phòng nếu trước `b)` là `\qquad `
        starts = [m.start(1) for m in re.finditer(r"(?:^|(?:\[\[br\]\]|\\qquad|;|\s))((?:[a-z]|[1-9])\)\s*\[(?:NB|TH|VD|VDC)\])", tail)]
        items: list[tuple[str, str]] = []
        for idx, s_pos in enumerate(starts):
            e_pos = starts[idx + 1] if idx + 1 < len(starts) else len(tail)
            chunk = tail[s_pos:e_pos].strip()
            # Xoá các dấu nối cuối chunk: \qquad, [[br]], ;, .
            chunk = re.sub(r"(?:\\qquad|\[\[br\]\]|\s)+$", "", chunk)
            chunk = re.sub(r"[;\.]\s*$", "", chunk).strip()
            mh = _ITEM_HEAD_RE.match(chunk)
            assert mh, f"Không phân tích được ý: {chunk!r}"
            items.append((mh.group(1), mh.group(2).strip()))
        return items, nguons

    # Bài đơn 1 ý
    mt = _THE_RE.search(clean)
    assert mt, f"Bài thiếu thẻ mức [NB]/[TH]/[VD]: {clean[:80]}"
    tag = mt.group(0)
    body = _THE_RE.sub("", clean, count=1).strip()
    body = strip_re.sub("", body).strip()
    body = re.sub(r"[;\.]\s*$", "", body).strip()
    assert body, f"Rỗng thân bài sau khi bỏ lệnh: {clean!r}"
    return [(tag, body)], nguons


def _tach_solution(sol: str, n_items: int) -> list[str]:
    sol = sol.strip()
    if n_items == 1:
        return [re.sub(r"^(?:\\hspace\*\{[^}]*\})\s*", "", sol)]
    # Tìm các vị trí bắt đầu của ý `a) ` / `1) `
    matches = list(re.finditer(
        r"(?:^|\[\[br\]\])((?:\\hspace\*\{[^}]*\})?\s*(?:[a-z]|[1-9])\)\s+)",
        sol,
    ))
    assert len(matches) == n_items, f"Số ý lời giải ({len(matches)}) ≠ số ý đề ({n_items}): {sol[:120]!r}"
    parts: list[str] = []
    for i, m in enumerate(matches):
        start = m.start(1)
        end = matches[i + 1].start() if i + 1 < len(matches) else len(sol)
        chunk = sol[start:end].strip()
        chunk = re.sub(r"(?:\[\[br\]\])+$", "", chunk).strip()
        mh = _SOL_HEAD_RE.match(chunk)
        assert mh, f"Không tách được đầu ý lời giải: {chunk[:80]!r}"
        parts.append(mh.group(1).strip())
    return parts


def _tach_answer(ans: str, n_items: int) -> list[str]:
    ans = ans.strip()
    if not ans:
        return []
    if n_items == 1:
        return [ans]
    parts = [p.strip() for p in ans.split(" · ")]
    assert len(parts) == n_items, f"Số ý đáp số ({len(parts)}) ≠ số ý đề ({n_items}): {ans!r}"
    return [re.sub(r"^(?:[a-z]|[1-9])\)\s*", "", p) for p in parts]


def _cap_nhat_tham_chieu(text: str, old_to_new: dict[int, int]) -> str:
    """Cập nhật `Bài X--Y`, `Bài X–Y`, `Bài X` (ngoài [[nguon:...]])."""
    # Tách theo [[nguon:...]] để không sửa "Bài 1" trong nguồn SGK
    chunks = re.split(r"(\[\[nguon:[^\]]+\]\])", text)

    def _repl_range(m: re.Match[str]) -> str:
        a, sep, b = int(m.group(1)), m.group(2), int(m.group(3))
        na, nb = old_to_new.get(a, a), old_to_new.get(b, b)
        return f"Bài {na}" if na == nb else f"Bài {na}{sep}{nb}"

    def _repl_single(m: re.Match[str]) -> str:
        a = int(m.group(1))
        return f"Bài {old_to_new.get(a, a)}"

    out = []
    for ch in chunks:
        if ch.startswith("[[nguon:"):
            out.append(ch)
            continue
        ch = re.sub(r"Bài\s+(\d+)(--|–|-)(\d+)", _repl_range, ch)
        ch = re.sub(r"Bài\s+(\d+)(?!(?:--|–|-)\d)", _repl_single, ch)
        out.append(ch)
    return "".join(out)


def gop_bai_cung_lenh(seed: dict, nhom: list[dict]) -> dict:
    """Gộp các nhóm bài trong `nhom` ngay trên `seed` và đánh lại số Bài 1..N."""
    # Map label cũ → (stage_idx, block_idx)
    def _index_labels():
        idx = {}
        for si, st in enumerate(seed["stages"]):
            for bi, b in enumerate(st["blocks"]):
                if b.get("type") == "problem":
                    idx[b["label"]] = (si, bi)
        return idx

    # Lưu vết số bài cũ của từng object block để tạo map old_to_new chính xác
    block_old_nums: dict[int, list[int]] = {}
    for st in seed["stages"]:
        for b in st["blocks"]:
            if b.get("type") == "problem":
                m = re.match(r"Bài\s+(\d+)\.", b["label"])
                assert m, f"Nhãn bài lạ: {b['label']!r}"
                block_old_nums[id(b)] = [int(m.group(1))]

    for cfg in nhom:
        labels: list[str] = cfg["labels"]
        lenh: str = cfg["lenh"]
        per_line: int = cfg.get("per_line", 2)
        strip_re = re.compile(cfg["strip_re"], re.IGNORECASE) if "strip_re" in cfg else _DEFAULT_PREFIX_RE

        idx = _index_labels()
        locs = [idx[lab] for lab in labels]
        si0 = locs[0][0]
        assert all(si == si0 for si, _ in locs), f"Các bài không cùng chặng: {labels}"
        bis = [bi for _, bi in locs]
        assert bis == list(range(bis[0], bis[0] + len(bis))), f"Các bài không liên tiếp (vướng tiêu đề/ví dụ?): {labels}"

        blocks = seed["stages"][si0]["blocks"]
        grp = [blocks[bi] for bi in bis]

        # Kiểm tra bất biến: cùng mức, cùng tier, không TN
        levels = {b["level"] for b in grp}
        tiers = {b["tier"] for b in grp}
        assert len(levels) == 1, f"Không được gộp bài khác mức: {labels} -> {levels}"
        assert len(tiers) == 1, f"Không được gộp bài khác tier: {labels} -> {tiers}"
        assert not any(b.get("options") for b in grp), f"Không được gộp câu trắc nghiệm: {labels}"

        all_items: list[tuple[str, str]] = []
        all_sols: list[str] = []
        all_ans: list[str] = []
        all_nguons: list[str] = []
        has_ans = any(b.get("answer") for b in grp)

        for b in grp:
            items, nguons = _tach_statement(b["statement"], strip_re)
            for ng in nguons:
                if ng not in all_nguons:
                    all_nguons.append(ng)
            sols = _tach_solution(b["solution"], len(items))
            all_items.extend(items)
            all_sols.extend(sols)
            if has_ans:
                all_ans.extend(_tach_answer(b.get("answer", ""), len(items)))

        assert len(all_items) <= 26, f"Quá 26 ý trong một bài gộp: {labels} ({len(all_items)})"
        letters = string.ascii_lowercase[:len(all_items)]

        # Dựng statement theo định dạng 2 cột thẳng hàng (Thầy chốt 12/12/2026)
        _FRAC_RE = re.compile(r"\\d?frac\b")
        lines: list[str] = []
        row_has_frac: list[bool] = []
        for i in range(0, len(all_items), per_line):
            row_items = []
            for j in range(i, min(i + per_line, len(all_items))):
                tag, body = all_items[j]
                is_last = (j == len(all_items) - 1)
                punct = "." if is_last else ";"
                if body.endswith((".", "?", ";")):
                    punct = ""
                row_items.append(f"{letters[j]}) {tag} {body}{punct}")
            has_frac = any(_FRAC_RE.search(it) for it in row_items)
            row_has_frac.append(has_frac)
            if per_line == 2:
                # \parbox[t] giữ thẳng cột trái/phải và tự xuống dòng gọn nếu ý dài
                is_last_row = (i + per_line >= len(all_items))
                pad_top = r"\rule{0pt}{14pt}" if has_frac else ""
                pad_bot = r"\vspace{3pt}" if (has_frac and not is_last_row) else ""
                left = rf"\parbox[t]{{0.48\linewidth}}{{\raggedright {pad_top}{row_items[0]}{pad_bot}}}"
                if len(row_items) == 2:
                    right = rf"\parbox[t]{{0.48\linewidth}}{{\raggedright {pad_top}{row_items[1]}{pad_bot}}}"
                    lines.append(left + r"\hfill" + right)
                else:
                    lines.append(left)
            else:
                lines.append(r"\qquad ".join(row_items))
        sep_head = r"\\*[3pt]" if len(lines) >= 2 else "[[br]]"
        stmt_merged = f"{lenh}{sep_head}" + "[[br]]".join(lines)
        if all_nguons:
            stmt_merged += f" [[nguon:{'; '.join(all_nguons)}]]"

        sol_merged = "[[br]]".join(f"{ch}) {s}" for ch, s in zip(letters, all_sols))
        dang_merged = "+".join(b["dang_id"] for b in grp if b.get("dang_id"))

        merged = dict(grp[0])
        merged["dang_id"] = dang_merged
        merged["statement"] = stmt_merged
        merged["solution"] = sol_merged
        if has_ans:
            merged["answer"] = " · ".join(f"{ch}) {a}" for ch, a in zip(letters, all_ans))

        # Gộp danh sách số bài cũ
        old_nums = [n for b in grp for n in block_old_nums[id(b)]]
        block_old_nums[id(merged)] = old_nums

        # Thay thế slice trong blocks
        blocks[bis[0]:bis[-1] + 1] = [merged]

    # Đánh lại số Bài 1..N và xây map old_to_new
    old_to_new: dict[int, int] = {}
    new_num = 0
    for st in seed["stages"]:
        for b in st["blocks"]:
            if b.get("type") == "problem":
                new_num += 1
                b["label"] = f"Bài {new_num}."
                for on in block_old_nums[id(b)]:
                    old_to_new[on] = new_num

    # Cập nhật tham chiếu Bài N trong teacher_note và đoạn mở đầu practice1 ("Đích của buổi học")
    for st in seed["stages"]:
        if st.get("teacher_note"):
            st["teacher_note"] = _cap_nhat_tham_chieu(st["teacher_note"], old_to_new)
        if st.get("kind") == "practice1":
            for b in st["blocks"]:
                if b.get("type") == "para" and not b.get("variant"):
                    b["text"] = _cap_nhat_tham_chieu(b["text"], old_to_new)

    _can_cot_vi_du(seed)
    return seed


_VD_SOL_SPLIT_RE = re.compile(
    r"(\[\[br\]\]\s*\{\\sffamily\\bfseries\\color\{brand\}(?:Phân\s*tích|Lời\s*giải)\})"
)
_FRAC_RE = re.compile(r"\\d?frac\b")


def _can_cot_vi_du(seed: dict) -> None:
    """Căn 2 cột thẳng hàng + dãn nhẹ dòng phân số cho phần ĐỀ của các Ví dụ có ý a), b)…"""
    for st in seed["stages"]:
        for b in st["blocks"]:
            if b.get("type") != "noted" or b.get("variant") != "example":
                continue
            txt = b.get("text", "")
            m_sol = _VD_SOL_SPLIT_RE.search(txt)
            de_part = txt[:m_sol.start()] if m_sol else txt
            sol_part = txt[m_sol.start():] if m_sol else ""

            # Chỉ căn cột nếu phần đề có ít nhất 2 ý a), b)… và chưa có \parbox
            if r"\parbox" in de_part:
                continue
            if not re.search(r"(?:^|\[\[br\]\]|\s)a\)\s+", de_part):
                continue
            if not re.search(r"(?:^|\[\[br\]\]|\\qquad|\s)b\)\s+", de_part):
                continue

            # Tách [[nguon:...]] ở cuối phần đề
            nguons = [m.group(0) for m in _NGUON_RE.finditer(de_part)]
            de_clean = _NGUON_RE.sub("", de_part).strip()

            m_first = re.search(r"(?:^|\[\[br\]\]|\s)(a\)\s+)", de_clean)
            if not m_first:
                continue
            head = de_clean[:m_first.start(1)].strip()
            head = re.sub(r"(?:\[\[br\]\]|\s)+$", "", head)
            tail = de_clean[m_first.start(1):]

            starts = [m.start(1) for m in re.finditer(r"(?:^|(?:\[\[br\]\]|\\qquad|;|\s))([a-z]\)\s+)", tail)]
            if len(starts) < 2:
                continue
            items: list[str] = []
            for idx, s_pos in enumerate(starts):
                e_pos = starts[idx + 1] if idx + 1 < len(starts) else len(tail)
                chunk = tail[s_pos:e_pos].strip()
                chunk = re.sub(r"(?:\\qquad|\[\[br\]\]|\s)+$", "", chunk)
                chunk = re.sub(r"[;\.]\s*$", "", chunk).strip()
                items.append(chunk)

            lines: list[str] = []
            for i in range(0, len(items), 2):
                row = []
                for j in range(i, min(i + 2, len(items))):
                    is_last = (j == len(items) - 1)
                    punct = "." if is_last else ";"
                    it = items[j]
                    if it.endswith((".", "?", ";")):
                        punct = ""
                    row.append(f"{it}{punct}")
                has_frac = any(_FRAC_RE.search(x) for x in row)
                is_last_row = (i + 2 >= len(items))
                pad_top = r"\rule{0pt}{14pt}" if has_frac else ""
                pad_bot = r"\vspace{3pt}" if (has_frac and not is_last_row) else ""
                left = rf"\parbox[t]{{0.48\linewidth}}{{\raggedright {pad_top}{row[0]}{pad_bot}}}"
                if len(row) == 2:
                    right = rf"\parbox[t]{{0.48\linewidth}}{{\raggedright {pad_top}{row[1]}{pad_bot}}}"
                    lines.append(left + r"\hfill" + right)
                else:
                    lines.append(left)

            sep_head = r"\\*[3pt]" if len(lines) >= 2 else "[[br]]"
            new_de = f"{head}{sep_head}" + "[[br]]".join(lines)
            if nguons:
                new_de += "".join(nguons)
            b["text"] = new_de + sol_part
