# ontology-lab

Kiểm toán số học chính xác (phân số `Fraction`, thư viện chuẩn thuần)
abstract arXiv:2612.48057 — *"Does the Decision Change When the Agent
Does? A Shared Decision Ontology for LLM Agents"* (Huynh, Vu, Nguyen,
Huynh — MiiN Labs, nộp 30/12/2026). Repo này **không** chạy hệ gốc;
chỉ kiểm chứng những gì suy ra được — và không suy ra được — từ các
con số in trong abstract chính thức.

## Số liệu abstract in ra

Bốn nghiên cứu: **17 model** trên SOPBench và **4 model** trên
tau^2-bench (phát lại theo rule do agent soạn); **4 agent** trên
**200 bug Apache Jira**; **3 agent** trên **207 phê duyệt** doanh
nghiệp.

- Vi phạm policy giảm từ **3,4-38,7%** xuống **0,6-1,7%** trên 17 model.
- Đồng thuận ưu tiên Jira tăng **kappa 0,27 -> 0,82**.
- Một agent vẫn khác reference ở **28,5%** phê duyệt.
- **31/296** gói rule do agent soạn qua mọi kiểm tra tự động vẫn sai.
- Định tính, không số: nơi không có rule agent không an toàn hơn và
  không chính xác hơn; đọc ontology mang phần lớn gain; cổng ngoài
  cùng rule khớp core về tỉ lệ lỗi.

Abstract không in: số case SOPBench mỗi model hay ghép cặp từng
model, bất kỳ con số nào của nghiên cứu tau^2-bench, độ phủ rule,
loại kappa/phân bố nhãn ưu tiên/CI, tỉ lệ khác reference của 2 agent
còn lại, tổng gói rule đã soạn/bị kiểm tra loại, độ chính xác tuyệt
đối trước/sau.

## Phát hiện chính

1. **Khoảng vi phạm nén 32,1x nhưng không về 0.** Độ rộng khoảng
   35,3 -> 1,1 điểm phần trăm, max/min 11,38x -> 2,83x. Không cần
   ghép cặp từng model: model thấp nhất trước (3,4%) giảm ít nhất
   1,7 điểm (≥50% tương đối) vì sau tối đa 1,7%; model cao nhất
   (38,7%) giảm 37,0-38,1 điểm. Nhưng vi phạm dư 0,6-1,7% ở mọi
   model nghĩa là core xác định không xóa hết vi phạm — phần dư phải
   nằm ở case không rule hoặc agent báo sai đầu vào, và abstract
   không in độ phủ để tách hai nguồn: nếu case có rule vi phạm 0%
   thì dư 1,7% tương thích với 50% case không rule (vi phạm ngoài
   rule 3,4%) tới 4,4% (vi phạm ngoài rule 38,7%).
2. **Mẫu số SOPBench ít nhất 349 case/model nếu dùng chung tập case.**
   Mẫu số chung nhỏ nhất khớp cả 4 đầu mút làm tròn 1 chữ số
   (3,4/38,7/0,6/1,7%) là 349 (đếm 12/135/2/6), tổng 5.933 quyết
   định cho 17 model. Abstract không in mẫu số thật nên CI của từng
   % không dựng được.
3. **Kappa 0,27 -> 0,82 đóng 75,3% khoảng trống tới 1, nhưng không
   đổi ra tỉ lệ đồng thuận được.** Cùng kappa 0,82: xác suất đồng
   thuận ngẫu nhiên p_e = 0,2 cho đồng thuận quan sát 85,6%, p_e =
   0,8 cho 96,4%. Abstract không in phân bố nhãn, loại kappa (cặp
   hay Fleiss — nếu theo cặp là 6 cặp x 200 bug = 1.200 so sánh
   không độc lập), hay CI.
4. **28,5% của 207 là đúng 59 case.** Đếm duy nhất khớp làm tròn;
   Wilson 95% [22,8; 35,0]%. Hai agent còn lại không in tỉ lệ nên
   không biết 59/207 là agent tệ nhất hay điển hình, và reference
   đúng tới đâu cũng không nêu.
5. **Kiểm tra tự động để lọt 10,47% gói sai.** 31/296, Wilson 95%
   [7,5; 14,5]%, kỳ vọng ~105 gói sai mỗi 1.000 gói qua kiểm tra.
   Đây là tỉ lệ sai *trong số đã qua* kiểm tra; tổng gói soạn và số
   bị loại không in nên độ nhạy/độ chính xác của chính bộ kiểm tra
   không suy ra được. Một nghiên cứu trong bốn (tau^2-bench, 4
   model) đóng góp 0 con số vào abstract.

## Chạy

```bash
python3 -m unittest -v
python3 benchmark.py
```

## English summary

Exact-arithmetic audit (stdlib `Fraction`) of the arXiv:2612.48057
abstract. The SOPBench violation range compresses 32.1x in width
(35.3 to 1.1 points) yet never reaches zero (0.6-1.7% residual), the
smallest shared case denominator matching all four rounded endpoints
is 349 per model, kappa 0.27 to 0.82 closes 75.3% of the gap to 1 but
maps to 85.6% or 96.4% observed agreement depending on unreported
marginals, 28.5% of 207 approvals is exactly 59 cases (Wilson 95%
[22.8; 35.0]%), and 31/296 = 10.47% of rule packages passing every
automatic check are still wrong. The original system was not run.
