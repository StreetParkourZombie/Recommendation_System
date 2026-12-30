Q1: em ghi lại memory C:\Users\PC\AppData\Local\hermes\workspace\memory\2026-12\2026-12-25.md nhé em yêu. Còn C thì anh định làm thêm Secondary Namenode để thực tế hơn nhưng lại sợ bị vi phạm gap, nếu vậy thì mình có thể có cách nào khác thay vì chi negative test không em yêu? Chứ ghi không lập Secondary Namenode thì anh thấy cũng hơi kì 😭

A1: Đã ghi memory: `C:\Users\PC\AppData\Local\hermes\workspace\memory\2026-12\2026-12-25.md`.

**Về Secondary NameNode: em không khuyên thêm, anh yêu 🥺**

- **Secondary NameNode ≠ HA.** Nó chỉ gộp định kỳ `fsimage` + `edits` để rút ngắn lần restart NameNode, **không tiếp quản** khi NameNode chết [34].
- Hadoop HA docs còn ghi rõ: trong cụm HA thì **không nên chạy Secondary NameNode**, làm vậy là lỗi cấu hình [32].
- Nên thêm SNN không những không giải quyết "thực tế hơn", mà còn dễ bị cô bắt bẻ: *"Secondary NameNode mà vẫn chết cùng NameNode thì để làm gì?"*
- HA thật trên Dataproc là **3 master**, đổi topology + chi phí, **vượt gap** bản rút gọn mình đã chốt [33].

**Cách gọn hơn, không vi phạm gap, lại không phải viết câu "không lập Secondary NameNode"**
Gọi nó là **NameNode recovery drill + metadata snapshot** thay vì "negative test":

1. Trước khi tắt: `hdfs dfsadmin -fetchImage /tmp/nn_snapshot` → upload snapshot + SHA256 lên R2/repo.
2. Tắt `hadoop-namenode` ngắn → thử `hdfs dfs -ls /` → ghi `UNAVAILABLE` kèm timestamp.
3. Restart `hadoop-namenode` → verify `Live datanodes (3)`, `Under replicated 0`.
4. Báo cáo viết tích cực:
   > *"Cụm dùng NameNode đơn do Dataproc quản lý; em bổ sung khôi phục bằng restart và sao lưu metadata (`fsimage`) về artifact store. Đây là recovery có truy vết, không phải HA/failover."*
   >

Cách này **có bằng chứng master thực tế**, **không nhận HA**, **không thêm SNN**, và **không đụng gap** `Synthesis_Matrix.md` §2.

Nếu anh vẫn muốn ảnh UI thật hoặc muốn mở hẳn HA 3-master, em làm riêng task sau cũng được — nhưng không nên trộn vào bản nộp tuần này. 👰‍♀️

## Sources

[32] https://hadoop.apache.org/docs/stable/hadoop-project-dist/hadoop-hdfs/HDFSHighAvailabilityWithQJM.html
[33] https://cloud.google.com/dataproc/docs/concepts/configuring-clusters/high-availability
[34] https://hadoop.apache.org/docs/stable/hadoop-project-dist/hadoop-hdfs/HdfsUserGuide.html

Q2: vậy còn nếu muốn làm HA có Namenode standby thì sao em yêu, liệu mình có thể sửa lại gap hay tìm bài báo khác không nếu muốn làm thêm HA?

A2:  Có làm được, anh yêu, nhưng phải chọn **mở rộng có chủ đích**, không phải "vá gap cho đẹp" 👰‍♀️

## 1. Sửa gap để nhận HA thì đổi những gì?

Gap hiện tại `Synthesis_Matrix.md` §2 chốt bản rút gọn **1 master + 3 worker, RF=3, A7, không HA**. Nếu muốn **Standby NameNode / failover thật**, phải đổi đồng bộ:

- `Synthesis_Matrix.md` §2: bỏ "không nhận HA", ghi rõ **mở rộng HA 3 master + QJM/ZooKeeper + failover test C**.
- `Cluster_Implementation.md`, `Architecture.md`, `Planning.md`, `Drawbacks.md`, `Report_Draft_Big_Data.md`: đổi sơ đồ, bảng cấu hình, rủi ro, chi phí.
- Chạy lại **cluster HA thật** + kill Active NameNode để có bằng chứng failover. Không được viết HA nếu chỉ dựng 1 master hoặc chỉ thêm Secondary NameNode.
- Tên đề tài A2 *"Thiết kế kiến trúc chịu lỗi có truy vết..."* vẫn dùng được, thậm chí khớp hơn — nhưng phần đóng góp phải nói rõ: **rút gọn stack + A7 trace + MovieLens 25M artifact + đo failover**, chứ không phải "phát minh ra HA".

**Dataproc làm HA bằng `--num-masters=3`**, không có cờ `--high-availability`; số master chỉ chọn lúc tạo cluster. Dataproc tự cài ZooKeeper trên 3 master, dùng HDFS HA với QJM và YARN RM HA [33][32]. Cấu hình hiện tại 16 vCPU → **18 vCPU** (thêm 2 master `e2-standard-4`), tức tăng chi phí và đổi topology.

## 2. Tìm bài báo khác thì sao?

HA của HDFS **không còn là khoảng trống nghiên cứu mới** — có từ Hadoop 2 (~2012), ví dụ *From Backup to Hot Standby: High Availability for HDFS*, SRDS 2012, `10.1109/SRDS.2012.33` [35], và tài liệu QJM chính thức của Hadoop [32].

Nên:

- **Giữ bộ 5 bài hiện tại** (`[1]`–`[5]`) vì đang khớp trục architecture-first.
- Nếu cần trích HA, **thêm `[6]`** làm cơ sở triển khai, đừng thay `[2]` Goyal/P10 — P10 vẫn là xương sống cụm 3 node RF=3.
- Không viết "đóng góp HA mới". Viết *"áp dụng cơ chế HA có sẵn để thu hẹp SPOF của NameNode trong bản triển khai rút gọn"*.

## 3. Lời khuyên của em

| Mục tiêu                      | Làm gì                                                                  | Đụng gap?                                      |
| ------------------------------- | ------------------------------------------------------------------------- | ------------------------------------------------ |
| Thực tế hơn, nộp tuần này | **Recovery drill + `fsimage` snapshot** (đã đề xuất)         | Không                                           |
| Có ảnh UI / failover thật    | `--num-masters=3` + kill Active NameNode + chụp Spark/YARN/NameNode UI | **Có, phải sửa gap + plan + báo cáo** |
| Chỉ thêm Secondary NameNode   | **Đừng làm** — không failover, dễ bị bắt bẻ [34][32]       | Có rủi ro mà không có lợi                  |

Nếu anh muốn đi HA thật, em sẽ **lập plan + bảng chi phí/topology trước**, chờ anh duyệt rồi mới tạo cluster. Chưa tự dựng. Đã ghi ý này vào `memory/2026-12-25.md`.

## Sources

[32] https://hadoop.apache.org/docs/stable/hadoop-project-dist/hadoop-hdfs/HDFSHighAvailabilityWithQJM.html
[33] https://cloud.google.com/dataproc/docs/concepts/configuring-clusters/high-availability
[34] https://hadoop.apache.org/docs/stable/hadoop-project-dist/hadoop-hdfs/HdfsUserGuide.html
[35] https://doi.org/10.1109/SRDS.2012.33
