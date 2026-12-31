"""In các bảng kiểm toán từ số liệu abstract arXiv:2612.48057."""
from fractions import Fraction

import ontology_lab as ol

print("Bảng 1 — Vi phạm policy SOPBench, 17 model (khoảng, không ghép cặp)")
print(f"  trước {float(ol.VIOL_BEFORE[0]):.1f}-{float(ol.VIOL_BEFORE[1]):.1f}%"
      f" (rộng {float(ol.range_width(ol.VIOL_BEFORE)):.1f} điểm,"
      f" max/min {float(ol.max_min_ratio(ol.VIOL_BEFORE)):.2f}x)")
print(f"  sau   {float(ol.VIOL_AFTER[0]):.1f}-{float(ol.VIOL_AFTER[1]):.1f}%"
      f" (rộng {float(ol.range_width(ol.VIOL_AFTER)):.1f} điểm,"
      f" max/min {float(ol.max_min_ratio(ol.VIOL_AFTER)):.2f}x,"
      f" nén độ rộng {float(ol.width_compression()):.2f}x)")
low_drop, high_drop = ol.pairing_free_bounds()
print(f"  không cần ghép cặp: model thấp nhất giảm >="
      f" {float(low_drop):.1f} điểm (>=50% tương đối);"
      f" model cao nhất giảm {float(high_drop[0]):.1f}-"
      f"{float(high_drop[1]):.1f} điểm")

print("\nBảng 2 — Mẫu số chung nhỏ nhất khớp 4 đầu mút %")
n, hits = ol.min_common_denominator()
print(f"  n = {n} case/model (đếm {hits}), tổng 17 model = {17 * n} quyết"
      " định; abstract không in mẫu số thật")

print("\nBảng 3 — Vi phạm dư > 0: phần case không rule suy ra có điều kiện")
for residual in ol.VIOL_AFTER:
    row = ", ".join(
        f"ngoài-rule {float(r):.1f}% -> phủ thiếu"
        f" {float(ol.uncovered_share(residual, r)) * 100:.1f}%"
        for r in (Fraction(34, 10), Fraction(10), Fraction(387, 10)))
    print(f"  dư {float(residual):.1f}%: {row}")

print("\nBảng 4 — Kappa Jira 0,27 -> 0,82 (200 bug, 4 agent)")
print(f"  đóng {float(ol.kappa_gap_closed()) * 100:.1f}% khoảng trống"
      f" tới 1; so sánh cặp-bug nếu tính theo cặp:"
      f" {ol.jira_pair_comparisons()}")
for pe in (Fraction(1, 5), Fraction(1, 2), Fraction(4, 5)):
    print(f"  p_e={float(pe):.1f}: p_o"
          f" {float(ol.kappa_observed_agreement(ol.KAPPA_BEFORE, pe)) * 100:.1f}%"
          f" -> {float(ol.kappa_observed_agreement(ol.KAPPA_AFTER, pe)) * 100:.1f}%")

print("\nBảng 5 — Phê duyệt: một agent khác reference 28,5% của 207")
print(f"  đếm duy nhất khớp làm tròn: {ol.differ_count()[0]}/207;"
      f" Wilson 95% [{ol.wilson(59, 207)[0] * 100:.1f};"
      f" {ol.wilson(59, 207)[1] * 100:.1f}]%; 2 agent còn lại không in")

print("\nBảng 6 — Gói rule qua kiểm tra tự động vẫn sai 31/296")
print(f"  {float(ol.wrong_package_rate()) * 100:.2f}%, Wilson 95%"
      f" [{ol.wilson(31, 296)[0] * 100:.1f};"
      f" {ol.wilson(31, 296)[1] * 100:.1f}]%;"
      f" kỳ vọng {float(ol.wrong_package_rate()) * 1000:.0f} gói sai"
      " mỗi 1.000 gói qua kiểm tra; tổng gói soạn/bị loại không in")
