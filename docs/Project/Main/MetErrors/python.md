# Error Log — Python, Jupyter Kernel, PySpark & Thư viện

Nhật ký lỗi môi trường Python, xung đột kernel Jupyter và khác biệt API PySpark 4.2.

Format: `### [YYYY-MM-DD] [Category] Title` -> Vấn đề / Nguyên nhân / Giải pháp

---

## 1. Jupyter Kernel & Môi trường thực thi

### [2026-11-15] [Kernel] `AssertionError: PySpark missing in this kernel`

- **Vấn đề:** Khi mở notebook trên Jupyter Server (`http://localhost:8888/`), kernel mặc định báo lỗi:
  ```python
  assert packages["pyspark"] is not None, "PySpark missing in this kernel"
  # AssertionError: PySpark missing in this kernel
  ```
- **Nguyên nhân:**
  1. Jupyter Server ưu tiên tìm cấu hình kernel trong user AppData (`C:\Users\PC\AppData\Roaming\jupyter\kernels` và `Python\share\jupyter\kernels\python3`).
  2. File `kernel.json` mặc định của `python3` trỏ tới lệnh `python` không tường minh, vốn tự động phân giải về môi trường `.venv` của dự án khác (Deep Learning) thay vì môi trường chứa PySpark 4.2.0.
  3. Notebook được lưu dưới dạng file `.executed.ipynb` mang trạng thái lỗi cũ từ kernel trước đó.
- **Giải pháp:**
  - Khởi tạo virtual environment cô lập cho dự án tại `D:\Master Exers\Big Data\Recomendation_System\.venv` với cờ `--system-site-packages` (kế thừa PySpark 4.2.0 và JDK 24 từ host).
  - Đăng ký kernel tường minh: `python -m ipykernel install --prefix "d:\Master Exers\Big Data\Recomendation_System\.venv" --name "recsys-project-venv" --display-name "Python 3.14 (BigData RecSys .venv)"`.
  - Cập nhật file cấu hình `kernel.json` của user trỏ trực tiếp đến `python.exe` chuẩn của Python 3.14 host.
  - Xóa kernel rác `venv-dl` trong AppData.
  - Xóa các file trung gian `.executed.ipynb` và chọn đúng kernel `Python 3.14 (BigData RecSys .venv)` trong Jupyter UI.

---

## 2. Thay đổi API PySpark 4.2 so với 3.x

### [2026-11-03] [PySpark] `percentile_approx` nhận quantile dạng thập phân 0.0 - 1.0

- **Vấn đề:** Trong Spark 3.x, một số hàm chấp nhận phần trăm 0-100, nhưng trong Spark 4.2:
  ```python
  F.expr("percentile_approx(timestamp, 0.8)")  # Đúng
  F.expr("percentile_approx(timestamp, 80)")   # Báo lỗi ngoài phạm vi [0.0, 1.0]
  ```
- **Giải pháp:** Luôn sử dụng tỷ lệ chuẩn hóa `[0.0, 1.0]` cho mọi hàm tính quantile/percentile.

### [2026-11-03] [PySpark] Hàm `F.slice` trả về mảng thay vì số

- **Vấn đề:** Khi cần lấy tổng của top phần tử từ mảng trong PySpark:
  ```python
  # Trong PySpark 4.x:
  F.aggregate(F.slice(arr, 1, n), 0.0, lambda acc, x: acc + x)
  ```
- **Giải pháp:** Kết hợp `F.aggregate` với lambda function để cộng dồn mảng thay vì ép kiểu trực tiếp.

### [2026-11-03] [PySpark] pandas 3.0.3 cảnh báo tương thích

- **Vấn đề:** PySpark 4.2.0 phát cảnh báo khi làm việc cùng pandas phiên bản $\ge 3.0.0$:
  ```
  UserWarning: PySpark does not yet support pandas 3.0+.
  ```
- **Giải pháp:** Dùng PySpark thuần (`pyspark.sql.functions`) cho toàn bộ tác vụ aggregation và filtering trên 25M dòng. Chỉ chuyển sang pandas (`.toPandas()`) ở bước cuối cùng khi dữ liệu đã được tổng hợp thành bảng nhỏ (< 1.000 dòng).

---

## 3. Quản lý Bộ nhớ & Top-K RecSys

### [2026-11-15] [Spark] `Uncaught exception in thread executor-heartbeater` — `PartitionKeyedAccumulator.byPartition()` null

- **Vấn đề:** Khi chạy notebook 08 (fit ALS 3 split liên tiếp), log phát ra:
  ```
  ERROR Utils: Uncaught exception in thread executor-heartbeater
  java.lang.NullPointerException: Cannot invoke "java.util.concurrent.ConcurrentHashMap.isEmpty()"
    because the return value of "org.apache.spark.sql.util.PartitionKeyedAccumulator.byPartition()" is null
    at org.apache.spark.sql.util.PartitionKeyedAccumulator.isZero(...)
    at org.apache.spark.executor.Executor.$anonfun$reportHeartBeat$2(...)
  ```
- **Nguyên nhân:** bug ở tầng Spark 4.2.0 internal — accumulator được tạo trên driver nhưng chưa init trên executor khi heartbeat chạy. Liên quan việc mở/đóng nhiều SparkSession hay dùng `getActiveSession()` tái sử dụng session giữa các notebook trong cùng kernel.
- **Hậu quả thực tế: NONE.** Notebook vẫn `COMPLETED`, cả 5 checkpoint PASS, artifact đủ và NDCG khớp baseline từng con số. Đây là log ồn, không phải lỗi dữ liệu.
- **Cách xử lý:** Không cần sửa. Ghi lại vì (a) sẽ gặp lại, (b) nếu đọc log thấy dòng này thì **không** kết luận notebook hỏng — kiểm tra `manifest.json` `status` và `checkpoints` trước.
- **Giảm nhiễu (tùy chọn):** restart kernel giữa các notebook, hoặc chạy từng notebook bằng tiến trình riêng (`scripts/run_notebook.py 08` thay vì chạy nối trong một kernel).

---

### [2026-11-03] [OOM] Hàm `recommendForAllUsers` gây tràn bộ nhớ trên 162.541 users

- **Vấn đề:** Tính toán ma trận đầy đủ $162.541 \times 59.047 \approx 9,6 \times 10^9$ giá trị dự đoán khiến Spark driver/executor bị OOM.
- **Giải pháp:**
  - Trích xuất ma trận hệ số tiềm ẩn (latent factors): `userFactors` ($162.541 \times 16$) và `itemFactors` ($59.047 \times 16$).
  - Sử dụng NumPy chunking: Nhân ma trận theo từng khối 2.000 user (`U[start:end] @ V.T`) và dùng `np.argpartition` để trích xuất Top-10 trong bộ nhớ RAM cực nhanh, tránh tạo DataFrame khổng lồ trong Spark.


---

## 4. CUDA / GPU benchmark (2026-11-25)

### [2026-11-25] [CUDA] Host `python` có torch nhưng `cuda.is_available() = False`

- **Vấn đề:** Chạy benchmark bằng `python` host → không thấy GPU.
- **Nguyên nhân:** torch host là bản CPU; wheel CUDA nằm trong `.venv`.
- **Giải pháp:** luôn dùng `.\.venv\Scripts\python.exe` (`2.14.1+cu126`, CUDA 12.6). Script có guard `if not torch.cuda.is_available(): raise SystemExit("CUDA required for this benchmark")`.

### [2026-11-25] [CUDA] SASRec device-side assert: `scatter gather kernel index out of bounds`

- **Vấn đề:** `ScatterGatherKernel.cu:204 Assertion idx_dim >= 0 && idx_dim < index_size failed` khi benchmark SASRec_CE.
- **Nguyên nhân:** benchmark đưa raw `movieId` vào `sasrec.build_sequences`, nhưng `make_model` cấp embedding theo **vị trí vocab 0..n-1** (CE label cũng 0-based). Raw id vượt `n_items`.
- **Giải pháp:** map `movieId -> vocab_pos` trước khi build sequence: `np.asarray([vocab_pos[int(i)] for i in item_np])`. Không patch `_mask_seen`; canonical `src/audit/sasrec.py` giữ nguyên.

### [2026-11-25] [CUDA] `NotImplementedError: aten::as_strided ... SparseCsrCUDA`

- **Vấn đề:** `torch.sparse.mm(r.T, r)` trên CUDA trả CSR; in/áp dụng phép toán sparse khác → lỗi backend.
- **Giải pháp:** `.coalesce().to_sparse_coo()` trước khi đọc `indices()`/`values()`.

### [2026-11-25] [CUDA OOM] ItemKNN co-count cấp phát ~44.6 GB cho ma trận item×item

- **Vấn đề:** Full 3 split, `torch.sparse.mm` + chuyển dense toàn catalog trên RTX 4050 6 GB → `memory allocation failed ... 44642074624 bytes (free: 836763648, total: 6438780928)`.
- **Nguyên nhân:** công thức cosine全catalog cần ma trận ~59k×59k; không vừa VRAM laptop.
- **Giải pháp:** item-blocked co-count (`block=2048` item): mỗi block tính `R_itm @ R_usr` riêng, lấy top-100 rồi merge vào `nbr_idx/nbr_w`; không bao giờ cấp phát ma trận đầy. Smoke PASS 7,47 s. Đây là implementation đo chi phí, không thay `src/audit/itemknn.py` canonical (scipy sparse trên driver).

---

## 5. Lỗi logic mô hình (không phải lỗi môi trường)

### [2026-11-26] [SASRec] Lệch mục tiêu 1 bước trong `SeqData.batch` — model học "copy input"

- **Vấn đề (trước sửa):** SASRec+CE cho NDCG@10 `0,0163 / 0,0188 / 0,0067`, thấp hơn MostPopular `0,0852 / 0,0455 / 0,0183` và ItemKNN `0,2679 / 0,1409 / 0,0461`. Nghi vấn ban đầu "SOTA yếu hơn bản chất" là sai. Sau sửa, NDCG@10 `0,1570 / 0,1596 / 0,0904` (dẫn temporal + LOO, thua ItemKNN/ALS ở random).
- **Dấu hiệu nhận biết (dùng lại được cho mọi mô hình sequence):**
  1. `CrossEntropyLoss` epoch 1 → 2 tụt từ `3,10618` xuống `0,0947`, trong khi mức đoán đều (uniform) là `ln(n_items) = ln(38328) ≈ 10,554`. Loss **thấp hơn** cả mức ngẫu nhiên là bất khả thi nếu bài toán đúng.
  2. NDCG@10 tập validation **giảm** dần theo epoch: `0,0053 → 0,00253 → 0,00198`. Học đúng thì phải tăng.
  3. `best_epoch = 1` ở cả 3 split, `epochs_run = 4` (patience 3 kích hoạt ngay) — model không học được gì thêm.
  4. Novelty cao (`11,70`) + coverage cao (`0,136`) + bias ratio thấp (`6,96`) cùng lúc: sau khi mask item đã xem, model xếp hạng gần như tùy ý.
- **Nguyên nhân:** trong `src/audit/sasrec.py::SeqData.batch`, `x[b] = seg + 1` (item tại vị trí `j`) nhưng `y[b] = seg` (cùng item tại vị trí `j`). Với causal self-attention, vị trí `j` đọc được chính embedding input của nó → bài toán trở thành **identity/copy**, không phải next-item. Eval lại đúng (`truth = x[:, -1]`, `xt = x[:, :-1]`) nên mục tiêu train và eval lệch nhau: train tối ưu copy, eval đòi dự đoán item kế tiếp.
- **Giải pháp:** dịch mục tiêu 1 bước, vị trí cuối không có item kế tiếp thì gán `-1` để bị mask:
  ```python
  nxt = np.full(n, -1, dtype=np.int64)
  if n > 1:
      nxt[:-1] = seg[1:]
  y[b, width - n:] = nxt
  ```
  `train_model` đã lọc `valid = target >= 0` trước khi gọi `CrossEntropyLoss`, nên `-1` không lọt vào loss — không cần đổi `ignore_index`.
- **Kiểm chứng:** user có sequence `[3,7,11,12,20]` → `x = [4,8,12,13,21]`, `y = [7,11,12,20,-1]`; thoả `y[j] == x[j+1] - 1` với `j < n-1` và `y[n-1] == -1`. User ngắn `[5,6,9]` padding đúng: `x = [0,0,6,7,10]`, `y = [-1,-1,6,9,-1]`.
- **Truy vết:** run lỗi cũ giữ nguyên, **không ghi đè**: `runs/20261118_144646_13_sasrec_ce_8225755a` và `runs/20261120_005943_13_sasrec_ce_f31d7945`. Run sửa: `runs/20261126_122314_13_sasrec_ce_9ff61016`; compare `20261126_134605_09_compare_and_reversal_6b0b99be`; paired `20261126_134612_12_paired_stats_54c01e2b`.
- **Bài học:** với mô hình tự hồi quy, luôn so loss với `ln(n_items)` và kiểm tra **chiều** của đường validation. Loss thấp bất thường + val giảm = lệch mục tiêu, không phải "học tốt".
