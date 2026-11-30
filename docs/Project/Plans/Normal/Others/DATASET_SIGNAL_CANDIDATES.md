# Ứng viên dataset tín hiệu chuỗi — thay MovieLens cho BDA363

> Lập 2026-11-30. Các trang được mở trực tiếp bằng browser; link tải được GET range thử và trả HTTP 200.
> File này chỉ đề xuất. Chưa đổi code, chưa đụng `runs/`, chưa sửa `TEMP.md`.

## 1. Chốt nhanh

| Ưu | Dataset | Quy mô thật | File | License | Dùng được không |
|---|---|---|---|---|---|
| **1** | **UCI ElectricityLoadDiagrams20112014** | 370 client × 140.256 mốc 15 phút = **51.894.720 giá trị** nếu melt; 2011–2014 | 678,1 MB text · 249,2 MB zip | **CC BY 4.0**, DOI `10.24432/C58C86` [1][7] | ✅ Khớp nhất: gấp ~2,08× ml-25m, có timestamp, tải thẳng không auth |
| **2** | **MIT-BIH Arrhythmia (PhysioNet)** | 48 bản ghi ~30 phút, 2 kênh, 360 Hz ≈ **62,2 triệu mẫu**; ~110.000 nhịp có annotation | 104,3 MB giải nén · 73,5 MB zip | **ODC-BY 1.0**, DOI `10.13026/C2F305` [6] | ✅ Nếu "tín hiệu" nghĩa là ECG waveform; góc rò rỉ theo bệnh nhân rất mạnh |
| 3 | UCI Individual Household Electric Power | 2.075.259 dòng × 9 cột, 2006–2010, ~1,25% thiếu | 126,8 MB · 19,7 MB zip | **CC BY 4.0**, DOI `10.24432/C58K54` [2] | ⚠️ Dễ nhất nhưng nhỏ hơn ml-25m ~12× |
| 4 | Traffic (PeMS) / ETT-small | Traffic 862 sensor × 17.544 giờ ≈ 15,1M giá trị [4][5]; ETT-small 70.080 điểm × 8 feature [3] | nhỏ | ETT repo yêu cầu cite Informer [3] | ⚠️ Chỉ làm benchmark phụ, không thay được 25M |

Khuyến nghị: **chọn #1** nếu giữ nguyên mục tiêu "Big Data thật, scale ≥25M, pipeline Colab". **Chọn #2** nếu anh muốn nói về tín hiệu sinh học và sẵn sàng viết lại phần gap theo hướng leakage giữa các bệnh nhân.

XXLTraffic có 23 năm dữ liệu nhưng repo công khai mới chỉ có sample `pems05.zip` và repo có license MIT (cho code), chưa rõ phần data [8] → **loại**.

## 2. Ưu tiên #1 — UCI ElectricityLoadDiagrams20112014

- Trang chính: `https://archive.ics.uci.edu/dataset/321/electricityloaddiagrams20112014` — khai báo `Time-Series`, 370 điểm/clients, file `LD2011_2014.txt` 678,1 MB [1].
- Tải trực tiếp: `https://archive.ics.uci.edu/static/public/321/electricityloaddiagrams20112014.zip` — đã thử GET range, HTTP 200, đầu file `PK\x03\x04` (zip hợp lệ) [7].
- Schema: cột đầu `yyyy-mm-dd hh:mm:ss`, các cột sau là kW của từng client; 96 mẫu/ngày; ngày đổi giờ DST có giá trị 0 hoặc gộp 2 giờ — phải ghi rõ khi tiền xử lý [1].
- Melt sang dạng dài `(timestamp, client_id, value_kw)` → **51.894.720 dòng**, đủ lớn cho HDFS + MapReduce + Spark mà không cần bịa số.
- Citation bắt buộc: Trindade, A. (2015). *ElectricityLoadDiagrams20112014*. UCI Machine Learning Repository. DOI `10.24432/C58C86` [1].
- Điểm trừ: không có `user/item`, không có popularity → **không giữ được RQ2 "thiên lệch phổ biến"** của plan cũ.

## 3. Ưu tiên #2 — MIT-BIH Arrhythmia

- 48 bản ghi ECG 2 kênh, 360 mẫu/giây/kênh, 11 bit, ~110.000 nhịp được hai bác sĩ đối chiếu; tổng 104,3 MB giải nén, ZIP 73,5 MB; tải qua `https://physionet.org/content/mitdb/1.0.0/` hoặc `wget -r -N -c -np https://physionet.org/files/mitdb/1.0.0/` [6].
- License **Open Data Commons Attribution v1.0**, open access, không cần credential [6].
- Cần `wfdb` (pip) để đọc `.dat`/`.hea`, sau đó ghi Parquet dạng `(record_id, channel, sample_index, value)`; ~62,2 triệu mẫu — ngang ml-25m.
- Split tự nhiên: random-window = rò rỉ; group theo `record_id`/bệnh nhân = sạch. Đây là analog trực tiếp của SLI hiện tại.

## 4. Phương án rẻ / benchmark

- Household Power: 2.075.259 bản ghi, 126,8 MB, ~1,25% thiếu giá trị (ô trống giữa hai dấu `;`); CC BY 4.0 [2]. Hợp làm fallback nếu Colab free thiếu RAM.
- Traffic PeMS: 862 sensor, hourly 2015–2016, giá trị occupancy `[0,1]`, file `traffic.txt.gz` trong repo [5]; bảng tổng hợp ghi 862 × 17.544 [4].
- ETT-small: mỗi bản 70.080 điểm, 8 feature, 2016/07–2018/07; repo chỉ thực sự chứa `ETT-small`, các mục ETT-large/full được nhắc trong README nhưng không có sẵn [3]. Nếu dùng phải cite Informer AAAI 2021 [3].

## 5. Ánh xạ sang `Normal/Others/TEMP.md` (giữ nguyên 4 tầng + BD00–BD09)

| Chỗ trong plan | Đổi sang (dataset #1) |
|---|---|
| `BD01_data_parquet`: `ml-25m.zip` → parquet ratings | UCI 321 zip → melt `(ts, client_id, kw)` → parquet partition theo năm |
| HDFS `/recsys/ratings/...` | `/signal/observations/part-*.parquet` |
| MapReduce Java `PopularityByYear` → 323.737 key | `MeanByHour`: key `(client_id, hour_bucket)` = sum/count; vẫn đối chiếu G3 MR vs Spark SQL = 100% |
| Split `random80_20 / temporal_global / leave_one_out` | random-window / temporal-cut / leave-one-client-out (hoặc last-window-per-client) |
| SLI = test có `ts < max(train ts)` | Giữ công thức, đổi "user" thành "client/record" |
| 5 model Random/MostPopular/ALS/ItemKNN/SASRec | SeasonalNaive / MovingAverage / Ridge / kNN-timeseries / LSTM nhỏ; không dùng ALS trực tiếp |
| NDCG@10, HR@10, coverage, Gini, popularity-bias | MAE, RMSE, MAPE/sMAPE, MAE theo từng client; **bỏ popularity-bias** |
| MongoDB / R / Streamlit | Giữ nguyên, đổi tên field + collection profile |
| `runs/*/outputs` canonical | Là số của Ratings cũ, **không trộn**; tạo `env = signal_uci321_colab`, run id mới |

## 6. Cảnh báo trước khi làm

1. Đổi dataset = đổi đề tài. Bằng chứng B1–B3 (TOIS 2022, TORS 2024, RecSys 2025/26) và citation Harper & Konstan (2015) trong `01_De_tai_va_Ke_hoach.md` / `02_Nguon_du_lieu_va_URL.md` **không còn đúng**; phải thay bằng paper leakage trong time-series forecasting và citation dataset mới.
2. Không viết lại `runs/*/outputs/**`, `comparison.json` — plan cấm; mọi số cũ giữ nguyên làm truy vết.
3. Seed 42 giữ; `K=10` đổi thành horizon `H=1` (hoặc 24 cho hourly), không được giữ tên NDCG@10.
4. MapReduce + G3 vẫn làm được nhưng phải viết lại Java job; không tái dùng `PopularityByYear`.

## 7. Có sẵn tập train/test không?

| Dataset | Train/test đi kèm? | Bằng chứng |
|---|---|---|
| **#1 UCI ElectricityLoadDiagrams** | **Không** | Trang chỉ liệt kê 1 file `LD2011_2014.txt` (678,1 MB) [1] |
| **#2 MIT-BIH Arrhythmia** | **Không** | 48 bản ghi; trang PhysioNet không công bố split — tự tách theo `record_id`/bệnh nhân [6] |
| #3 UCI Household Power | **Không** | 1 file `household_power_consumption.txt` [2] |
| #4 ETT-small | **Không có file riêng, nhưng có split chuẩn** | Thư mục chỉ 4 CSV `ETTh1/2`, `ETTm1/2` [9]; Informer cắt theo thời gian: train 12 tháng, val 4 tháng, test 4 tháng (mốc `0 → 12*30*24 → 16*30*24 → 20*30*24`, bản minute nhân 4) [10] |
| Traffic PeMS | **Không** | Repo chỉ có `traffic.txt.gz` [5]; SCINet ghi dùng cùng thiết lập benchmark MTGNN [4] → tự cắt |

Hệ quả: ml-25m vốn cũng **không** có train/test official — plan tự tạo 3 split. Với #1 anh vẫn tạo random-window / temporal-cut / leave-one-client-out như §5; không mất việc, mà chính đó là nội dung nghiên cứu.

## 8. Việc tiếp theo

Chốt #1 hay #2. Sau khi chốt mới sửa `configs/paths.py`, viết lại BD01 + job MapReduce + 3 split + metric; không làm trước khi anh chọn.

## Sources

[1] https://archive.ics.uci.edu/dataset/321/electricityloaddiagrams20112014 — UCI ElectricityLoadDiagrams20112014
[2] https://archive.ics.uci.edu/dataset/235/individual+household+electric+power+consumption — UCI Individual Household Electric Power Consumption
[3] https://github.com/zhouhaoyi/ETdataset — ETDataset GitHub (Informer)
[4] https://github.com/cure-lab/SCINet — SCINet dataset table
[5] https://github.com/laiguokun/multivariate-time-series-data — Multivariate time series data GitHub
[6] https://physionet.org/content/mitdb/1.0.0 — PhysioNet MIT-BIH Arrhythmia
[7] https://archive.ics.uci.edu/static/public/321/electricityloaddiagrams20112014.zip — UCI 321 direct ZIP
[8] https://github.com/cruiseresearchgroup/XXLTraffic — XXLTraffic GitHub
[9] https://github.com/zhouhaoyi/ETdataset/tree/main/ETT-small — ETT-small folder listing
[10] https://raw.githubusercontent.com/zhouhaoyi/Informer2020/main/data/data_loader.py — Informer data_loader.py split borders
