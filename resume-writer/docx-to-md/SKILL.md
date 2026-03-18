---
name: docx-to-md
description: 将 Word 文档（.docx）转换为 Markdown 格式（.md）。当用户需要转换 Word 文档为 Markdown、批量处理 docx 文件、或提取文档内容时需要使用。支持保留标题、代码块、注释、表格和图片。
---

# DOCX to Markdown Converter - Word 文档转换助手

## 触发场景

当用户提出以下需求时使用此 skill：
- "把 Word 文档转成 Markdown"
- "转换 .docx 文件为 .md 格式"
- "帮我处理这个 Word 文档"
- "提取 Word 文档内容"

## 工作流程

### 第一步：确认输入文件

1. **获取文件路径** - 询问或确认 Word 文档的位置
   ```bash
   # 如果文件在 workspace 目录
   ls -la /root/.openclaw/workspace/*.docx
   
   # 或者让用户提供完整路径
   ```

2. **确认转换需求** - 询问用户是否有特殊要求
   - 图片处理方式（嵌入/忽略/单独保存）
   - 代码块是否需要特殊格式
   - 输出文件位置

### 第二步：检查环境依赖

确保 `mammoth` 已安装：

```bash
which mammoth || npm install -g mammoth
```

### 第三步：执行转换

**方式一：使用 mammoth 命令行（推荐）**

```bash
cd /root/.openclaw/workspace
mammoth "输入文件.docx" "输出文件.md" --output-format=markdown
```

**方式二：使用 Python 脚本**

```bash
python3 /root/.openclaw/workspace/skills/docx-to-md/scripts/docx2md.py "输入文件.docx"
```

### 第四步：后处理清理

删除 mammoth 生成的不必要反斜杠：

```bash
# 批量删除反斜杠
sed -i 's/\\//g' "输出文件.md"
```

或使用脚本自动处理（脚本已内置此功能）。

### 第五步：验证输出

1. **检查文件是否生成**
   ```bash
   ls -la *.md
   ```

2. **预览内容确认格式**
   ```bash
   head -50 输出文件.md
   ```

3. **确认关键元素**
   - ✅ 标题层级正确
   - ✅ 代码块格式完整
   - ✅ 注释保留
   - ✅ 表格内容正常
   - ✅ 图片引用（如有）

## 转换效果说明

### 保留的元素

| 元素 | 处理方式 |
|------|----------|
| 标题（H1-H6） | 转换为 `#` `##` `###` 等 |
| 粗体/斜体 | 转换为 `**text**` `/text*` |
| 列表 | 转换为 `-` 或 `1.` 格式 |
| 代码块 | 保留代码格式，可用 ``` 包裹 |
| 注释 | 保留 `//` 或 `/* */` 格式 |
| 表格 | 转换为 Markdown 表格 |
| 链接 | 转换为 `[text](url)` 格式 |
| 图片 | 内嵌 base64 或保留引用 |

### 常见问题处理

**问题 1：反斜杠过多**
```bash
# 解决方案
sed -i 's/\\//g' file.md
```

**问题 2：表格格式错乱**
- mammoth 对复杂表格支持有限
- 可手动调整或告知用户表格需简化

**问题 3：图片未显示**
- 检查原 Word 文档是否包含图片
- mammoth 默认内嵌 base64 图片

## 脚本使用说明

### 基本用法

```bash
# 简单转换（输出同名 .md 文件）
python3 scripts/docx2md.py document.docx

# 指定输出路径
python3 scripts/docx2md.py document.docx output.md
```

### 脚本功能

- ✅ 自动调用 mammoth 转换
- ✅ 自动清理不必要的反斜杠
- ✅ 错误处理和友好提示
- ✅ 支持自定义输出路径

## 注意事项

1. **依赖安装** - 首次使用需安装 mammoth：
   ```bash
   npm install -g mammoth
   ```

2. **文件编码** - 确保 Word 文档为 UTF-8 编码

3. **复杂格式** - 某些复杂格式（如文本框、艺术字）可能无法完美转换

4. **大文件处理** - 大文件转换可能需要较长时间

5. **图片处理** - 图片会内嵌为 base64，可能导致 .md 文件较大

## 输出示例

转换后的 Markdown 文件结构：

```markdown
__文档标题__

# <a id="heading_0"></a>1. 章节标题

## <a id="heading_1"></a>1.1 子标题

正文内容段落...

// 代码注释
typedef struct {
    uint8_t  scs;
    uint8_t  priority;
} CellSchedCtx;

- 列表项 1
- 列表项 2

| 列 1 | 列 2 |
|------|------|
| 数据 | 数据 |
```

## 快速命令参考

```bash
# 安装依赖
npm install -g mammoth

# 转换文档
mammoth input.docx output.md --output-format=markdown

# 清理反斜杠
sed -i 's/\\//g' output.md

# 验证文件
head -50 output.md
```
