## 项目概述
验证码识别服务，接收 base64 编码的图片请求，使用 ddddocr 进行 OCR 识别并返回验证码文本。

## 技术栈
- Python 3.12
- FastAPI（HTTP 框架）
- ddddocr（验证码识别引擎）
- uvicorn（ASGI 服务器）
- uv（包管理）

## 目录结构
```
/workspace/projects/
├── .coze              # 平台配置
├── pyproject.toml     # Python 项目配置
├── app/
│   └── main.py        # FastAPI 服务入口
└── scripts/
    ├── setup.sh       # 构建脚本（安装依赖）
    └── http_run.sh    # 运行脚本
```

## 关键入口 / 核心模块
- `app/main.py`：服务入口，包含所有 API 路由
  - `GET /api/health`：健康检查
  - `POST /api/captcha/recognize`：验证码识别，接收 `{ "image": "base64..." }` 返回 `{ "code": "xxxx" }`

## 运行与预览
- 非预览型项目（backend），通过 `scripts/http_run.sh` 启动
- 监听 0.0.0.0:5000，支持 PORT 环境变量

## 部署
- `deploy.profile.kind = "service"`, `flavor = "web"`
- build: `scripts/setup.sh`（uv 安装依赖）
- run: `scripts/http_run.sh -p 5000`

## 用户偏好与长期约束
- 使用 uv 管理 Python 依赖
- 端口 5000

## 常见问题和预防
- ddddocr 首次加载模型可能较慢，后续请求正常
- base64 数据支持带 data URI 前缀（如 `data:image/png;base64,...`）和不带前缀两种格式
