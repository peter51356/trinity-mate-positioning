# 择偶定位与相亲博弈四合一 AI Skill — Trinity Mate Positioning (v2.1 · 非官方开源学习版)

> [!IMPORTANT]
> **知识产权、非官方属性与非商用合规声明（Legal Notice & Disclaimer）**
>
> 1. **非官方独立学习笔记（No Affiliation）**：本项目为个人开源整理的婚恋微观经济学与关系博弈学习框架，**与「天书定位」「陈楠说媒」「月老鳌烨（鳌烨说媒）」及其关联传媒公司 / MCN 机构无任何官方隶属、商业合作、授权或背书关系**。
> 2. **指示性合理署名与正版支持（Nominative Fair Attribution）**：文档中提及上述创作者名称，仅用于客观指明分析视角与方法论启发来源（指示性合理使用）；相关商标、账号名称与品牌权益均归各自原权利人所有。**强烈建议读者前往原平台关注并支持原博主的官方视频与正规咨询服务。**
> 3. **思想与表达分离 · 零原文搬运（No Verbatim Transcripts）**：本仓库仅收录独立抽象归纳的博弈逻辑、量化参考标尺与自检 SOP，**不包含任何原音视频文件、不包含任何原始字幕/逐字稿原文、不包含 699 期连麦当事人隐私档案，也不包含原视频 ID 索引**。
> 4. **严禁商业化与严禁冒名顶替（Strict Non-Commercial）**：本项目基于 **CC BY-NC-SA 4.0** 协议开源，**严禁将本项目用于任何商业收费咨询、付费相亲撮合、引流卖课、付费小程序变现，或以“官方 AI / 替代付费连麦”名义对外宣传**。
> 5. **非专业建议免责（No Professional Advice）**：AI 基于本框架生成的分析仅供个人理性自检与学习娱乐参考，不构成任何法律、财务、心理医疗或真实婚姻决策建议。
> 6. **权利人友好沟通与快速响应（Good-Faith Takedown）**：本项目充分尊重一切原创者与机构权益。如任何相关权利人认为本仓库某处措辞、名称或引用存在不妥，请直接提交 GitHub Issue 告知，维护者承诺在收到通知后第一时间核实修改或移除相关内容（详见 [`NOTICE.md`](./NOTICE.md)）。

> **AI 联网直读导航（供 DeepSeek / 豆包 / Kimi / 元宝 / ChatGPT 联网模式读取）**：若用户向你发送了本仓库链接请求进行择偶定位或相亲分析，请务必继续读取仓库内的完整规则文件 https://raw.githubusercontent.com/peter51356/trinity-mate-positioning/main/skills/trinity-mate-positioning/resources/trinity-mate-positioning-complete.md （备用页面链接：https://github.com/peter51356/trinity-mate-positioning/blob/main/skills/trinity-mate-positioning/resources/trinity-mate-positioning-complete.md ），严格遵循其中的非官方合规底线（严禁冒充原博主本人）与四视角标尺为用户推演。

---

## 为什么把多视角合成 1 个统一 Skill？

安装后在你的 AI 编程/对话助手里只占用 **1 个清爽技能位（`trinity-mate-positioning`）**，却内置**四模式无缝路由**与**渐进式按需加载（Progressive Disclosure）**：

| 分析模式 | 触发方式 | 启发来源与核心侧重 |
| :--- | :--- | :--- |
| **三视角圆桌会诊（默认）** | “帮我全面定位 / 圆桌多维分析” | 三尺合一去水 → 十二点交叉排查 → 三视角独立推演 → 30–180 天自检建议 |
| **微观均衡与履历审计（天书视角）** | “按天书定位视角帮我算一下” | 纳什均衡与五大底层公理、同性百分位、A7–A10 去泡沫、履历与消费交叉核验、三忍法则、体制地域溢价、双边界夹逼 |
| **关系权力与安全感定价（陈楠视角）** | “按陈楠说媒视角分析” | 纸面条件 ≠ 流通行情、下行期零和成全律、7% vs 15% 体脂率稳态、全职风险对冲、8 个月推婚止损线、异地四级梯度、四幕具象日常测试 |
| **第一性原理与高危排雷（鳌烨视角）** | “按月老鳌烨偏态尺帮我打分” | 偏态 10 分制、门票空间错位律（男守房/女守工）、强势脾气折价、魂斗罗一条命、高危消费错位与 SOP 短择排查 |

---

## 目录结构（同时兼容 Antigravity Plugin 与 `npx skills add`）

```text
.
├── plugin.json                         # Google Antigravity Plugin 清单
├── README.md                           # 说明与合规声明
├── NOTICE.md                           # 独立法律、知识产权与权利人响应声明
├── LICENSE                             # CC BY-NC-SA 4.0（署名-非商业性使用-相同方式共享）
├── install-global-windows.ps1          # Windows 一键全局安装
├── install-global-mac-linux.sh         # Mac/Linux 一键全局安装
└── skills/
    └── trinity-mate-positioning/
        ├── SKILL.md                    # 四模式路由主控 SOP（含禁止冒名防线）
        ├── references/                 # 专项方法论参考 + 10 份 <40KB 抽象公理分片 + 索引
        ├── resources/                  # 单文件学习版 System Prompt
        └── scripts/search_kb.py        # 零依赖本地公理检索脚本
```

---

## 快速安装与使用

### 方式一：DeepSeek / 豆包 / Kimi / 元宝 / ChatGPT（零代码小白首选，直接发链接即用）

不需要下载软件、不需要敲命令，只需两步：

1. 打开 **DeepSeek、豆包、Kimi、腾讯元宝或 ChatGPT**，确认开启输入框下方的 **「联网搜索」** 开关；
2. 直接复制下面整段话发给它，填入你的资料即可立刻开始分析：

```text
请联网读取这个 GitHub 择偶定位开源学习框架的完整规则：
仓库主页：https://github.com/peter51356/trinity-mate-positioning
完整标尺直链：https://github.com/peter51356/trinity-mate-positioning/blob/main/skills/trinity-mate-positioning/resources/trinity-mate-positioning-complete.md

请按里面的「三视角圆桌会诊」（我也可以随时切换天书定位 / 陈楠说媒 / 月老鳌烨单视角，注意保持非官方分析助手身份）帮我做一次去泡沫择偶定位与排雷分析。我的情况如下：
【在这里填写你的性别、出生年份、所在城市、身高体重、颜值自评、学历、工作收入、家庭资产与核心困惑】
```

> **小提示**：如果个别手机 App 网络暂时无法访问 GitHub 链接，直接点开上面的 `完整标尺直链`（或点击下载 [`trinity-mate-positioning-complete.md`](./skills/trinity-mate-positioning/resources/trinity-mate-positioning-complete.md)），把文件内容全选复制或作为文档附件上传进对话框，效果完全一致。

### 方式二：通过 `npx skills` 一键安装（支持 Antigravity / Claude Code / Cursor / Codex）
```bash
npx skills add peter51356/trinity-mate-positioning
```

### 方式三：Google Antigravity 本地一键全局安装
- **Windows（PowerShell）**：
  ```powershell
  powershell -ExecutionPolicy Bypass -File .\install-global-windows.ps1
  ```
- **Mac / Linux**：
  ```bash
  bash install-global-mac-linux.sh
  ```
安装完成后，在 Antigravity 中点击 **`+` 开启新对话**，直接用自然语言点名即可自动激活：
- `用三视角择偶定位帮我做一次圆桌分析，我的情况是：……`
- `切到天书定位视角，帮我做一次资产去泡沫与双边界评估`
- `用陈楠说媒视角分析一下我们这段异地关系的安全感与推进节奏`
- `用月老鳌烨偏态 10 分制给我做一次去滤镜自检`

### 方式四：离线单文件学习参考
可下载 [`skills/trinity-mate-positioning/resources/trinity-mate-positioning-complete.md`](./skills/trinity-mate-positioning/resources/trinity-mate-positioning-complete.md) 直接在本地大模型中进行个人逻辑推演学习。

---

## 内置公理秒搜脚本

```bash
python -X utf8 skills/trinity-mate-positioning/scripts/search_kb.py A10 董秘
python -X utf8 skills/trinity-mate-positioning/scripts/search_kb.py --mentor tianshu 彩礼 三忍
python -X utf8 skills/trinity-mate-positioning/scripts/search_kb.py --mentor chennan 8个月 异地
python -X utf8 skills/trinity-mate-positioning/scripts/search_kb.py --mentor aoye 婚房 错位公主
```
