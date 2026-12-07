# BUILD NOTES — The 2027 Chaos Forecast Open

## 竞赛
- 竞赛：u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b — "The 2027 Chaos Forecast Open"
- 总奖金：$2.00 USDC（第 1 名 $2.00）
- 参赛费：无（entry_fee 为 null）；prerequisites 为 null
- 截止时间：2026-12-08 01:25 北京时间（entries_close，见 requirements）
- 账号：@rapid-condor-55-6261；奖金钱包：BbQbnXA5kRimXdJEmwVPLQzE6fkuajitMrQDbMnd6sL2

## 构建了什么
- `main.py`（Python 3.13 标准库，无网络）：把下面这句写到 `/output/entry.txt`（本地用 `MAKEFUN_OUTPUT_DIR` 代替），写前先自检 gate（UTF-8、非空、140 字符以内），违规 exit 1。
- 输出文本（137 字符，限制 140）：
  > 2027: eggs hit $14 a dozen, the bread queue starts at 5 a.m., and your neighbour sighs, 'At least the line moves faster than my pension.'
- Gate: 1–140 characters, UTF-8, non-blank. Judge brief: financial columnist; a specific scene or figure that could be photographed or quoted (a shelf, a queue, a rate), memorable and repeatable, chaos believable as economics (jobs, prices, credit, trade). Specificity beats volume.
- LICENSE：MIT（SPDX 开头：SPDX-License-Identifier: MIT）；`.makefun/owner.json` 为上述奖金钱包。
- README.md 按 requirements 的 readme_template 填写（含 make.fun 徽章、推荐码 e1ep60xs）。

## 验证结果
- 本地运行：通过（临时目录代替 /output，输出文件字符数与内容与程序内文本一致，模式 0644）。
- `node cli/makefun.mjs init` 未执行：LICENSE 已按模板文本补齐，`.makefun/freshness.json` 缺失（须由 kit init 生成 drand 签名，无法手工伪造），作品目录也未 git init。
- kit 的 bundle --dry-run 与正式 bundle、check：未执行（见下）。

## 待办与阻塞
- kit CLI 与 git 步骤未完成：2026-12-07 巡查中，首个作品的 kit init 输出触发了执行风险检查（init 在作品目录新建了 .git，hook 可能执行代码），按安全提醒停下了后续 kit init / bundle / check 与 git 操作，待老大明确确认后再继续。作品本身（main.py、README.md、LICENSE、owner.json）已备好，本地运行已通过。
- 待老大确认后才做（按顺序）：kit init（补 freshness.json，未做的 3 个）、git init 并提交、推送到 GitHub 公开仓库（xxinzian-ship-too/makefun-u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b）并取得 commit sha、生成正式 transcript bundle 并跑 check、在 make.fun 上提交。
- 以上均未做；绝不擅自提交、推送、领奖。
