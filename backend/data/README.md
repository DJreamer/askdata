# 本地数据目录

此目录用于保存本机数据，除本说明外均由根目录的 `.gitignore` 排除，现有文件继续保留在本地。

- `databases/`：CSV 数据集及生成的 `_schema.json`、`_database_manifest.json`。电商 Schema 包含数据样例和统计信息，也随本地数据一起排除。
- `schema_store.json`、`schema_index*.json`：可重新生成的字段检索索引和向量缓存。
- `saved_memories.json`：按用户保存的字段和查询结果，可能包含业务信息。
- `*.db` 及其附属文件：本地数据库、会话记录和归档。

## 从源码生成示例数据

安装后端依赖后，在 `backend` 目录中使用虚拟环境的 Python，依次执行：

```bash
python seed_demo_data.py
python scripts/generate_ecommerce_data.py
python scripts/generate_ecommerce_schema.py
python scripts/validate_ecommerce_data.py
```

其中基础的 `askdata_mock` 数据也会在后端首次启动时自动生成。电商生成脚本会写入 `databases/ecommerce_ops/`；它只生成模拟数据，运行前应确认该目录未用于存放需要保留的其他数据。

模型检索索引会在配置好 API Key 后按需重建。用户记忆和会话归档从空状态开始，不需要从其他人的电脑复制。
