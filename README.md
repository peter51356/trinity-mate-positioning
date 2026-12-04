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

## 这个技能是怎么来的？（方法论来源与演进历程）

### 1. 整理初衷：补齐单一相亲视角的盲区
现实中的相亲与择偶讨论往往走向两个极端：要么陷入脱离筹码的“鸡汤许愿”，要么沦为只看房产年薪的机械表格。本项目试图把中文婚恋领域三套高度互补的理性分析视角抽象成可复用的结构化思维框架，形成 **「快刀破幻觉 → 精算定成交 → 博弈稳十年」** 的完整自检闭环。

### 2. 三大思想启发来源（致敬原创作者与公开深度报道）
本学习框架的底层方法论灵感分别致敬以下三类公开分享流派与主流媒体报道：

- **微观经济学与履历审计视角（灵感源自「天书定位」公开内容及《南风窗》相关专题报道）**：引入市场纳什均衡、同性别竞争池百分位、一线自住房去泡沫、利他属性定价，以及基于行业/生活常识的交叉核验，解决“算不清真实成交区间与短择泡沫”的问题。
- **深层人性心理与关系权力博弈视角（灵感源自「陈楠说媒」公开内容及《南风窗》《新周刊》相关专访）**：区分“纸面硬条件”与“真实婚恋流通行情”（纳入可支配现金流、陪伴时间与原生家庭摩擦成本），提出存量期成全式主动杠杆、安全感风险定价、8 个月推婚止损线与四幕具象日常测试，解决“纸面匹配却长期内耗拉扯”的问题。
- **第一性原理与高危红线排雷视角（灵感源自「月老鳌烨 / 鳌烨说媒」公开内容及凤凰网相关报道，兼采公开婚恋博弈讨论）**：以偏态 10 分制客观去滤镜，用“男守房、女守工”门票空间错位律、强势脾气折价模型、消费错位排查与情绪守恒短择预警，解决“既要又要错位与高危骗局排雷”的问题。

### 3. 从学习笔记到 v2.1 Agent Skill 的三次演进
- **v1.0（单视角精雕底座）**：最初整理为单流派结构化自检 SOP，确立五大底层公理、四段式标准诊断输出格式与二十类典型人物画像校准标尺。
- **v2.0（多场景规律抽象）**：结合长期公开案例观察，分 24 个专题批次将体制内、海归、创一代/二代、跨城异地、离异再婚等细分场景的博弈规律抽象归纳为结构化标尺。
- **v2.1（四合一渐进式披露与公开合规重构）**：采用开放 `SKILL.md` 标准融合为 **1 个四模式智能路由技能**，将长篇公理拆分为 10 份 `< 40 KB` 模块化分片并配套零依赖本地检索脚本 `search_kb.py`，同时完成脱敏合规清洗（零原文搬运、零隐私档案、严格 `CC BY-NC-SA 4.0` 非商用署名），实现从专业 Agent 工具（Antigravity / Claude Code / Cursor）到大众对话模型（DeepSeek / 豆包 / Kimi / 元宝）的开箱即用。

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
