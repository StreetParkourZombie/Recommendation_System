$f='docs\Project\Main\Big_Data\report\Big_Data\MauBaoCao_Latex_Test\chuong4.tex'
$t=Get-Content $f -Raw
$anchor='\section{Kết quả chạy pipeline trên GCP}'
$insert=@'
\section{Đánh giá chất lượng gợi ý}
\label{sec:ch4_recsys_metrics}

Bảng~\ref{tab:ch4_ndcg_metrics} trình bày metric NDCG@10 từ lượt GCP 003. Số user được tính khác nhau giữa các model ở temporal global: MostPopular có 30.910 user, còn ALS có 6.262 user. Vì thế, mean trong hai dòng này mô tả coverage riêng từng model, không phải so sánh trên cùng tập user. Phép Wilcoxon trong artifact thống kê dùng ghép theo user và chỉ giữ 6.262 user có kết quả ở cả hai model.

\begin{table}[H]
\centering
\caption{NDCG@10 và coverage theo model, split}
\label{tab:ch4_ndcg_metrics}
\small
\begin{tabular}{llrrrr}
\hline
\textbf{Split} & \textbf{Model} & \textbf{Số user} & \textbf{Mean} & \textbf{Median} & \textbf{NDCG dương (\%)} \\
\hline
Leave-one-out & MostPopular & 96.003 & 0,01828 & 0 & 3,84 \\
Leave-one-out & ALS & 96.003 & 0,00000 & 0 & 0,00 \\
Random 80/20 & MostPopular & 158.741 & 0,08537 & 0 & 45,50 \\
Random 80/20 & ALS & 158.741 & 0,000004 & 0 & 0,004 \\
Temporal global & MostPopular & 30.910 & 0,28850 & 0,23365 & 74,67 \\
Temporal global & ALS & 6.262 & 0,000213 & 0 & 0,208 \\
\hline
\end{tabular}
\end{table}

Hình~\ref{fig:ch4_ndcg} đặt cạnh nhau mean NDCG@10 và tỷ lệ user có điểm lớn hơn 0; Hình~\ref{fig:ch4_coverage} cho thấy số user được tính metric. Ở hai split đầu, MostPopular có mean và tỷ lệ dương cao hơn ALS trong artifact. Với temporal global, không nên đọc chênh lệch mean như so sánh trực tiếp vì coverage khác nhau; kết quả paired chỉ phản ánh 6.262 user chung. Metric thấp của ALS cần giữ nguyên như quan sát, không suy luận nguyên nhân nếu chưa kiểm tra sâu hơn thiết kế candidate và protocol.

\begin{figure}[H]
\centering
\includegraphics[width=\textwidth]{figures/Fig 4.1 - NDCG metrics.png}
\caption{Mean NDCG@10 và tỷ lệ user có điểm dương theo split/model}
\label{fig:ch4_ndcg}
\end{figure}

\begin{figure}[H]
\centering
\includegraphics[width=0.88\textwidth]{figures/Fig 4.2 - Metric coverage.png}
\caption{Số user được tính NDCG@10 theo split/model}
\label{fig:ch4_coverage}
\end{figure}

Phép kiểm định paired trong wilcoxon_summary.csv dùng mẫu ghép theo user; với temporal global, summary ghi 6.262 user, mean MostPopular 0,04673 và mean ALS 0,000213. Đây là thống kê trên tập ghép, khác mean all-available ở bảng trên. Không dùng p-value đơn lẻ để khẳng định khác biệt có ý nghĩa thực tiễn; cách chia dữ liệu và coverage vẫn giới hạn diễn giải.

'@
$t=$t.Replace($anchor,$insert+$anchor)
Set-Content $f $t -Encoding utf8
Set-Location 'docs\Project\Main\Big_Data\report\Big_Data\MauBaoCao_Latex_Test'
latexmk -xelatex -interaction=nonstopmode -file-line-error main.tex

