# 数据字典

主表：`data/processed/projects.csv`。采用 UTF-8 编码，字段名固定，缺失值留空。

| 字段 | 类型/格式 | 必填 | 说明 |
|---|---|---:|---|
| `record_id` | 文本 | 是 | 仓库内部唯一编号。建议由年份、项目系列、类别和批准号/来源序号组成；不可随意变更。 |
| `year` | 4位年份 | 是 | 立项年份。应由名单标题、批准号或官方来源核定。 |
| `fund_name` | 文本 | 是 | 例如“国家社会科学基金”。 |
| `series` | 文本 | 是 | 项目系列，例如“年度项目”“高校思想政治理论课研究专项”。 |
| `category` | 文本 | 是 | 重点项目、一般项目、青年项目等；不要把“专项名称”和“类别”混为一列。 |
| `discipline` | 文本 | 否 | 原名单中的涉及学科，尽量保留原始写法；规范化映射另行保存。 |
| `title` | 文本 | 是 | 课题名称，保留原始题名，不擅自改写。 |
| `applicant` | 文本 | 否 | 申请人/负责人，按来源原文录入。 |
| `institution` | 文本 | 否 | 责任单位/工作单位，按来源原文录入。 |
| `approval_number` | 文本 | 否 | 批准号；原始名单未提供时留空。 |
| `source_serial` | 文本 | 否 | 原始名单中的序号，不作为批准号使用。 |
| `source_id` | 文本 | 是 | 对应 `docs/SOURCE_REGISTER.csv` 的 `source_id`。 |
| `source_file` | 文本 | 是 | 仓库内原始文件相对路径。 |
| `source_page` | 文本 | 否 | PDF页码；Excel来源则留空。 |
| `source_sheet` | 文本 | 否 | Excel工作表名称。 |
| `source_row` | 文本 | 否 | Excel原始行号。 |
| `source_url` | URL | 否 | 官方发布页面或来源链接；未核实前留空。 |
| `verification_status` | 枚举 | 是 | `verified` / `needs_review` / `unverified` / `duplicate_candidate`。 |
| `notes` | 文本 | 否 | 录入说明、缺失字段、异常情况。 |

## 人工编码表

`data/annotations/project_tags.csv` 使用长表结构，一条课题可以有多条标签记录：

- `record_id`：对应主表项目。
- `coding_scheme`：编码方案版本，例如 `topic-v1`。
- `tag_type`：如关键词、主题、理论资源、研究对象、研究方法等。
- `tag_value`：具体标签。
- `evidence`：支持该编码的题名片段或来源证据。
- `coder`、`coded_at`：编码人和日期。
- `notes`：判断说明。

官方名单未公布的关键词或标签，必须标注为研究者编码，不得写成官方字段。
