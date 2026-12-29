# 离线核对报告回执

一次比较一个已批准的交付范围，例如某份报告的公开阅读页。先从已审交付版本取得完整文件清单和各文件的 SHA-256，再从独立的原始正文读回记录取得同范围回执。两份记录放在包外。没有实际读回、只查了响应头、读回中断或仍有失败项时，保留原状态，不生成完整回执。不要从计划复制摘要充当读回结果。

下面是格式示例，摘要与时间均为示意值。第一份是计划，第二份为回执。版本、范围和文件名精确匹配。时间用真正核对正文时的 UTC，精确到秒。

~~~json
{"report_id":"R1","version":"2","scope":"reader-online","files":{"index.html":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"}}
~~~

~~~json
{"report_id":"R1","version":"2","scope":"reader-online","files":{"index.html":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"},"evidence":"full-body","checked_at":"2026-05-01T00:00:00Z"}
~~~

从模块根运行以下命令。将示例中的 24 换成本次约定的有效小时数。恰好到达时限仍有效，超过时限要保留原回执并重新核对。

~~~sh
python validation/check_readback.py ../approved.json ../receipt.json --max-age-hours 24
~~~

- 退出码 0 表示两份记录在指定范围内相符且仍在时限内。
- 退出码 1 表示身份、范围、时间或文件不符。按输出中的 missing、extra、changed 和 issues 定位原因。未来时间要先核对时钟。
- 退出码 2 表示输入有误。只接受示例字段、非空文件表和小写 SHA-256。旧记录无法证明读回范围时保留为历史证据。

脚本不会联网、打开清单所列的文件、验证记录的来源、更新回执或执行部署。离线匹配无法证明网站此刻可访问。按[清单维护](../game-research/backlog-maintenance.md)分别记录研究、本地接收和线上核对结果。

## Offline use

Compare one approved report file map with an independently recorded, complete body readback. Keep the original UTC check time. Use the command above with an explicit age limit in hours. Exit codes 0, 1 and 2 mean matching records within the limit, discrepancies and invalid inputs respectively. The script does not fetch files, authenticate evidence or establish current availability.
