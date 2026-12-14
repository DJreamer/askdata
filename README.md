# AskData Studio

AskData Studio 是一个本地运行的自然语言问数项目。前端使用 Vue 3，后端使用 FastAPI 和 LangGraph；系统能够检索字段级 Schema、生成并执行 SQL，并以表格和文字形式返回结果。

## 环境要求

- Python 3.11
- Node.js 20.19 或更高版本
- 可用的大模型、Embedding 和 Rerank API Key

以下命令均从项目根目录开始执行，不依赖固定的本机路径。

## 安装环境

### 后端

Windows PowerShell：

```powershell
cd backend
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

macOS 或 Linux：

```bash
cd backend
python3.11 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
cp .env.example .env
```

编辑 `backend/.env`，至少填写 API Key。默认配置使用 `text-embedding-v4` 和 `qwen3-rerank`：

```env
LLM_API_KEY=your-api-key
LLM_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
LLM_MODEL=qwen3.7-plus
EMBEDDING_MODEL=text-embedding-v4
RERANK_MODEL=qwen3-rerank
```

### 前端

```powershell
cd frontend
npm ci
```

## 初始化示例数据

数据库文件、CSV、检索索引、保存的问答结果和会话归档均保留在本地，不提交到 GitHub。仓库保留生成脚本；首次下载源码后，在 `backend` 目录中执行以下命令，生成电商示例数据及字段 Schema：

Windows PowerShell：

```powershell
.\.venv\Scripts\python.exe scripts/generate_ecommerce_data.py
.\.venv\Scripts\python.exe scripts/generate_ecommerce_schema.py
.\.venv\Scripts\python.exe scripts/validate_ecommerce_data.py
```

macOS 或 Linux：

```bash
./.venv/bin/python scripts/generate_ecommerce_data.py
./.venv/bin/python scripts/generate_ecommerce_schema.py
./.venv/bin/python scripts/validate_ecommerce_data.py
```

这些脚本生成可复现的模拟数据（50 张电商表），不需要调用模型 API。基础的 `askdata_mock` 数据会在后端首次启动时自动生成，也可运行 `seed_demo_data.py` 提前生成。模型检索索引会在配置好 API Key 后按需重建。详细说明见 [本地数据目录](backend/data/README.md)。

## 启动服务

分别打开两个终端。

后端（Windows）：

```powershell
cd backend
.\.venv\Scripts\python.exe run.py
```

后端（macOS 或 Linux）：

```bash
cd backend
./.venv/bin/python run.py
```

前端：

```powershell
cd frontend
npm run dev
```

启动后访问：

- 前端页面：`http://127.0.0.1:5173`
- API 文档：`http://127.0.0.1:8000/docs`
- 健康检查：`http://127.0.0.1:8000/api/health`

## 使用方法

使用内置的本地演示账号登录：

- 管理员：`admin` / `admin123`
- 电商运营用户：`sales` / `sales123`（访问 `ecommerce_ops`）

登录后可直接输入问题，例如：

- 查询本月各地区销售额
- 按客户等级统计本月销售额
- 对比本月各地区销售额和销售目标

右侧的“查询字段”用于明确本次 SQL 必须使用的字段；保存的结果表用于后续问答和综合分析。查询完成后可以查看 SQL、翻页、导出 Excel，并按需保存字段或结果。

## 上传 GitHub

项目根目录的 `.gitignore` 已配置好上传范围：

| 提交到仓库 | 仅保留本地 |
| --- | --- |
| 前后端源码、测试、数据生成脚本 | `backend/data/` 中的数据、索引、问答结果、会话归档（保留目录说明） |
| `backend/.env.example`、`frontend/.env.example` | `.env`、`.env.local` 等真实配置，以及私钥文件 |
| `backend/requirements.txt`、`frontend/package.json`、`frontend/package-lock.json` | 所有 `node_modules/`、虚拟环境、`.node/`、`.python311/` |
| README 和项目构建配置 | `dist/`、编译缓存、日志、`.vscode/` 等本机文件 |

根目录的 `start` 是本地命令备忘，根目录的 `package-lock.json` 是没有对应 `package.json` 的空锁文件，两者均已忽略。前端真正使用的锁文件会正常提交。

在项目根目录执行以下命令可预览将上传的文件；命令只列出文件，不会暂存或提交：

```bash
git ls-files --cached --others --exclude-standard
```

上传时通过 Git 提交源码；直接在网页拖入整个项目目录不会应用 `.gitignore`。真实 API Key 只填写到本地 `.env`，模板中保留占位符。
