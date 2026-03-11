# Tender Service（AI 投标信息查询平台）

本项目为 **AI 投标信息查询平台**，由 **RuoYi-Vue3-FastAPI** 项目扩展而来。在保留「管理后台 + 权限体系 + 系统监控 + 代码生成」等通用能力的基础上，新增「招标信息管理」与「AI 智能参谋分析」能力，用于对招投标公告/项目进行检索、管理与智能解读。

## 项目组成

- `tender-service-backend`：后端服务（FastAPI + SQLAlchemy + Alembic + Redis）
- `tender-service-frontend`：管理后台前端（Vue3 + Element Plus，RuoYi 风格）
- `tender-service-backend/web`：招标信息/AI 分析前端（React + Vite + Tailwind）

## 主要功能

- 招标信息管理：列表/详情/筛选、导出 Excel
- 数据概览：Dashboard 统计
- AI 智能参谋：对单条招标项目输出摘要、关键要求、风险点与策略建议
  - 支持 SSE 流式返回（用于展示分析进度）
  - 支持历史记录查询
- 通用管理能力（继承自 RuoYi-FastAPI 体系）：用户/角色/菜单/部门/岗位/字典/参数/通知公告/日志/在线用户/缓存与服务监控/定时任务/代码生成

## 环境要求

- Python 3.12（推荐使用 uv 管理依赖）
- Node.js ≥ 18
- Redis
- MySQL 8 或 PostgreSQL 14（二选一）

## 快速开始（开发环境）

### 1）初始化数据库

- MySQL：执行 [ruoyi-fastapi.sql](file:///d:/RuJing/TenderService/tender-service-backend/sql/ruoyi-fastapi.sql)
- PostgreSQL：执行 [ruoyi-fastapi-pg.sql](file:///d:/RuJing/TenderService/tender-service-backend/sql/ruoyi-fastapi-pg.sql)

### 2）启动后端

```bash
cd tender-service-backend

# 方式一：uv（推荐）
uv sync
uv run python app.py --env=dev

# 方式二：pip
# pip install -r requirements.txt
# python app.py --env=dev
```

- 后端默认端口：`9099`
- API 根路径：`/dev-api`
- Swagger：<http://localhost:9099/dev-api/docs>

后端运行配置在 [tender-service-backend/.env.dev](file:///d:/RuJing/TenderService/tender-service-backend/.env.dev)（数据库、Redis、JWT 等）。

### 3）启动管理后台（Vue3）

```bash
cd tender-service-frontend
npm install
npm run dev
```

前端开发服务器默认端口：`5173`，已通过代理将 `/dev-api` 转发到 `http://127.0.0.1:9099`。

### 4）启动 AI 招标前端（React，可选）

```bash
cd tender-service-backend/web
npm install
npm run dev
```

前端开发服务器默认端口：`3000`，同样通过代理将 `/dev-api` 转发到后端。

## 常用访问入口

- 管理后台（Vue3）：<http://localhost:5173>
- AI 招标前端（React）：<http://localhost:3000>
- 接口文档（Swagger）：<http://localhost:9099/dev-api/docs>

## AI/模型配置

后端 AI 分析依赖模型服务配置（例如 DeepSeek），建议使用环境变量提供密钥并避免硬编码：

- `DEEPSEEK_API_KEY`：模型服务 API Key
- `DEEPSEEK_BASE_URL`：自定义 Base URL（可选）

相关实现位于 [deepseek.py](file:///d:/RuJing/TenderService/tender-service-backend/llms/deepseek.py)。

## 目录结构（概览）

```
TenderService/
├─ tender-service-backend/      # FastAPI 后端（含招标业务与 AI 分析）
├─ tender-service-frontend/     # Vue3 管理后台
└─ tender-service-backend/web/  # React 招标信息/AI 分析前端
```
