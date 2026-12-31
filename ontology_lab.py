"""Kiểm toán số học chính xác (Fraction) abstract arXiv:2612.48057.

"Does the Decision Change When the Agent Does? A Shared Decision
Ontology for LLM Agents" (Huynh, Vu, Nguyen, Huynh — MiiN Labs, nộp
30/12/2026). Bốn nghiên cứu: 17 model trên SOPBench, 4 model trên
tau^2-bench (phát lại theo rule do agent soạn), 4 agent trên 200 bug
Apache Jira, 3 agent trên 207 phê duyệt doanh nghiệp. Vi phạm policy
3,4-38,7% -> 0,6-1,7% (17 model); kappa ưu tiên Jira 0,27 -> 0,82;
một agent vẫn khác reference ở 28,5% phê duyệt; 31/296 gói rule do
agent soạn qua mọi kiểm tra tự động vẫn sai. Repo không chạy hệ gốc.
"""
import math
from fractions import Fraction

MODELS_SOP, MODELS_TAU2 = 17, 4
AGENTS_JIRA, BUGS_JIRA = 4, 200
AGENTS_APPROVAL, APPROVALS = 3, 207
VIOL_BEFORE = (Fraction(34, 10), Fraction(387, 10))   # % min, max
VIOL_AFTER = (Fraction(6, 10), Fraction(17, 10))      # % min, max
KAPPA_BEFORE, KAPPA_AFTER = Fraction(27, 100), Fraction(82, 100)
DIFFER_PCT = Fraction(285, 10)                        # 28,5%
PACKAGES_WRONG, PACKAGES_PASSED = 31, 296


def range_width(rng):
    return rng[1] - rng[0]


def width_compression():
    """Độ rộng khoảng vi phạm trước/sau (điểm phần trăm)."""
    return range_width(VIOL_BEFORE) / range_width(VIOL_AFTER)


def max_min_ratio(rng):
    return rng[1] / rng[0]


def pairing_free_bounds():
    """Giới hạn giảm vi phạm không cần biết ghép cặp từng model.

    Model vi phạm thấp nhất trước (3,4%) sau tối đa 1,7% nên giảm ít
    nhất 1,7 điểm = 50% tương đối. Model cao nhất trước (38,7%) sau
    trong [0,6; 1,7]% nên giảm trong [37,0; 38,1] điểm.
    """
    low_model_min_drop = VIOL_BEFORE[0] - VIOL_AFTER[1]
    high_model_drop = (VIOL_BEFORE[1] - VIOL_AFTER[1],
                       VIOL_BEFORE[1] - VIOL_AFTER[0])
    return low_model_min_drop, high_model_drop


def counts_rounding_to(n, pct):
    """Các k sao cho 100*k/n làm tròn 1 chữ số thập phân thành pct."""
    half = Fraction(5, 100)
    lo = (pct - half) * n / 100
    hi = (pct + half) * n / 100
    return [k for k in range(n + 1) if lo <= k < hi]


def min_common_denominator(limit=5000):
    """Mẫu số chung nhỏ nhất khớp cả 4 đầu mút % vi phạm.

    Nếu 17 model chạy cùng một tập case SOPBench và các % in ra là
    tỉ lệ đếm làm tròn 1 chữ số, số case mỗi model ít nhất là giá trị
    này; abstract không in mẫu số.
    """
    targets = VIOL_BEFORE + VIOL_AFTER
    for n in range(1, limit + 1):
        hits = [counts_rounding_to(n, t) for t in targets]
        if all(hits):
            return n, hits
    return None, []


def differ_count():
    """Số case duy nhất k với 100*k/207 làm tròn thành 28,5%."""
    return counts_rounding_to(APPROVALS, DIFFER_PCT)


def wilson(k, n, z=1.959964):
    p = k / n
    d = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return centre - half, centre + half


def kappa_observed_agreement(kappa, p_expected):
    """p_o = p_e + kappa*(1-p_e): cùng kappa, khác p_e thì p_o khác."""
    return p_expected + kappa * (1 - p_expected)


def kappa_gap_closed():
    """Phần khoảng trống tới kappa=1 được đóng: (0,82-0,27)/(1-0,27)."""
    return (KAPPA_AFTER - KAPPA_BEFORE) / (1 - KAPPA_BEFORE)


def jira_pair_comparisons():
    """Cặp agent x bug nếu kappa tính theo cặp: C(4,2)*200."""
    return AGENTS_JIRA * (AGENTS_JIRA - 1) // 2 * BUGS_JIRA


def uncovered_share(residual_pct, uncovered_violation_pct):
    """Nếu case có rule vi phạm 0% thì phần case không rule suy ra.

    residual = share * uncovered_rate (cả hai theo %). Abstract không
    in độ phủ rule nên đây là bảng điều kiện, không phải ước lượng.
    """
    return residual_pct / uncovered_violation_pct


def wrong_package_rate():
    return Fraction(PACKAGES_WRONG, PACKAGES_PASSED)
