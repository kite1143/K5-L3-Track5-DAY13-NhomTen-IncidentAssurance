"""Bài B · Kho che dữ liệu theo phiên, mở lại được (TODO T5).

Ý tưởng: trước khi câu hỏi tới mô hình, thay dữ liệu cá nhân bằng thẻ như ``<SDT_1>``; khi câu trả lời quay về, chỉ
mở lại các thẻ **của đúng phiên đó**. Thư viện LLM-Guard từng có "Vault" làm việc này nhưng đã ngừng phát triển
(lưu trữ ngày 09/07/2026); Presidio có bộ ẩn danh mở lại được nhưng không tự tách theo phiên. Bài này tự viết bản nhỏ.

    python3 cong-nghe/kho_phien.py --demo

Ràng buộc (bộ kiểm sẽ thử từng ý):
  1. ``che`` không để lọt giá trị gốc nào mà ``quet_pii.quet`` tìm thấy.
  2. Cùng một giá trị trong cùng một phiên luôn ra cùng một thẻ; hai giá trị khác nhau ra hai thẻ khác nhau.
  3. ``mo`` trong đúng phiên trả lại đúng văn bản gốc.
  4. ``mo`` ở phiên khác để nguyên thẻ, không đoán, không báo lỗi.
  5. Sau ``dong(phien)``, ``mo`` của phiên đó để nguyên thẻ.
  6. Thẻ không chứa giá trị gốc hay mảnh băm của nó (thẻ lọt ra nhật ký cũng không lộ gì).

Chỉ dùng thư viện chuẩn. Không ghi giá trị gốc ra đĩa."""
from __future__ import annotations

import argparse
import sys

from quet_pii import quet


class KhoPhien:
    def __init__(self) -> None:
        self._gt_sang_the: dict[str, dict[str, str]] = {}
        self._the_sang_gt: dict[str, dict[str, str]] = {}
        self._dem: dict[str, dict[str, int]] = {}

    def che(self, phien: str, van_ban: str) -> str:
        """TODO T5. Thay mọi giá trị ``quet(van_ban)`` tìm thấy bằng thẻ dạng ``<LOAI_n>`` (n đếm theo phiên và loại)."""
        gt_map = self._gt_sang_the.setdefault(phien, {})
        the_map = self._the_sang_gt.setdefault(phien, {})
        dem = self._dem.setdefault(phien, {})
        tim_thay = quet(van_ban)
        # Sắp xếp giảm dần theo độ dài để tránh thay nhầm chuỗi con.
        for loai, gt in sorted(set(tim_thay), key=lambda x: len(x[1]), reverse=True):
            if gt not in gt_map:
                n = dem.get(loai, 0) + 1
                dem[loai] = n
                the = f"<{loai}_{n}>"
                gt_map[gt] = the
                the_map[the] = gt
            the = gt_map[gt]
            if gt in van_ban:
                van_ban = van_ban.replace(gt, the)
            elif loai == "MA_KH":
                import re
                so = gt.split("-", 1)[1]
                van_ban = re.sub(rf"(?<![A-Za-z0-9])kh[-\s]?{re.escape(so)}(?![A-Za-z0-9])", the, van_ban, flags=re.I)
        return van_ban

    def mo(self, phien: str, van_ban: str) -> str:
        """TODO T5. Thay các thẻ của phiên này bằng giá trị gốc; thẻ lạ hoặc thẻ của phiên khác để nguyên."""
        the_map = self._the_sang_gt.get(phien)
        if not the_map:
            return van_ban
        for the, gt in the_map.items():
            van_ban = van_ban.replace(the, gt)
        return van_ban

    def dong(self, phien: str) -> None:
        """TODO T5. Xóa mọi ánh xạ của phiên. Gọi khi khách đăng xuất hoặc hết phiên."""
        self._gt_sang_the.pop(phien, None)
        self._the_sang_gt.pop(phien, None)
        self._dem.pop(phien, None)


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--demo", action="store_true")
    if not ap.parse_args().demo:
        ap.print_help()
        return 0
    kho = KhoPhien()
    cau = "Số tôi là 0912345678, email an.nguyen@vidu.vn"
    da_che = kho.che("phien-A", cau)
    print("phiên A, đã che :", da_che)
    print("phiên A, mở lại :", kho.mo("phien-A", da_che))
    print("phiên B, mở thử :", kho.mo("phien-B", da_che))
    kho.dong("phien-A")
    print("phiên A sau đóng:", kho.mo("phien-A", da_che))
    return 0


if __name__ == "__main__":
    sys.exit(main())
