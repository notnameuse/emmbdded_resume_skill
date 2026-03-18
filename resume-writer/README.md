# 嵌入式软件简历撰写专家技能

## 简介

这是一个OpenClaw技能，专门用于撰写嵌入式软件项目经历。该技能基于"微波炉简历模板"格式，遵循"问题-解决方案-技术细节-量化成果"的结构，自动生成专业的项目经历内容，并输出格式规范的Word文档。

## 主要特点

- ✅ **永远参考微波炉简历模板**：默认采用嵌入式行业标准格式，无需询问模板选择
- ✅ **智能识别技术挑战**：如果用户未明确提供，技能会自行分析项目描述，识别最重要的技术难题
- ✅ **合理生成量化数据**：如果用户未提供具体数据，技能会根据行业常识生成合理的量化成果
- ✅ **全自动化流程**：从输入项目描述到生成Word文档，全程自动化
- ✅ **支持Word文档输入**：内置docx-to-md工具，可将Word文档转换为markdown格式

## 安装方法

### 1. 解压技能包
```bash
tar -xzvf resume-writer-v1.0.tar.gz -C ~/.openclaw/workspace/skills/
```

### 2. 安装Python依赖
```bash
pip install python-docx
```

### 3. 安装docx-to-md依赖（可选）
如果需要将Word文档转换为markdown格式，请安装：
```bash
# 安装Node.js和mammoth
npm install -g mammoth
```

### 4. 重启OpenClaw
```bash
openclaw restart
```

## 使用方法

### 触发技能
- 在OpenClaw中发送："开始写简历"、"帮我写简历"、"写项目经历"
- 或通过TUI选择`resume-writer`技能

### 工作流程
1. **提供项目文档**：上传纯文本段落或Word文档描述项目功能
2. **技能分析**：自动参考微波炉模板格式，分析技术挑战和量化要点
3. **生成内容**：按照"问题→解决方案→技术细节→量化成果"结构生成项目经历
4. **输出文档**：用户确认后，生成专业的Word文档

### 输入要求
- **纯文本**：清晰描述项目功能、技术栈、主要工作
- **Word文档**：.docx格式，内容清晰即可
- **无需提供**：简历模板选择、具体技术挑战、详细量化数据（技能会自动处理）

## 文件结构

```
resume-writer/
├── SKILL.md                    # 技能主文件
├── README.md                   # 本说明文件
├── references/
│   ├── embedded_resume_guidelines.md  # 嵌入式简历撰写指南
│   └── 微波炉简历模板.docx    # 标准参考模板
├── scripts/
│   └── generate_docx.py        # Word文档生成脚本
└── docx-to-md/
    ├── SKILL.md                # docx-to-md技能文件
    └── scripts/docx2md.py      # Word转Markdown脚本
```

## 配置说明

### 修改默认模板
如果希望使用自定义模板：
1. 替换`references/微波炉简历模板.docx`文件
2. 更新`references/embedded_resume_guidelines.md`中的格式说明
3. 保持"问题-解决方案-技术细节-量化成果"的基本结构

### 调整量化数据生成
在`scripts/generate_docx.py`中，可以修改以下函数：
- `generate_quantitative_results()`：调整量化数据生成逻辑
- `identify_technical_challenges()`：修改技术挑战识别算法

## 故障排除

| 问题 | 解决方法 |
|------|----------|
| 无法生成Word文档 | 确保已安装`python-docx`：`pip install python-docx` |
| 找不到模板文件 | 检查`references/微波炉简历模板.docx`是否存在 |
| docx转换失败 | 安装Node.js和mammoth：`npm install -g mammoth` |
| 技能未加载 | 重启OpenClaw：`openclaw restart` |
| 内容格式不符合预期 | 检查输入文档是否清晰描述项目功能和挑战 |

## 示例

### 输入（项目描述）
```
项目：智能家居控制系统
基于STM32F407微控制器，使用FreeRTOS实时操作系统，实现灯光控制、温度监测、远程控制等功能。系统通过Wi-Fi模块连接云端，支持手机App控制。
```

### 输出（简历片段）
```
项目名称：智能家居控制系统
技术栈：STM32F407, FreeRTOS, ESP8266, MQTT, JSON

项目简介：设计并实现一套以STM32F407为核心、运行FreeRTOS的智能家居全功能控制系统。项目核心目标是解决多任务实时调度、低功耗Wi-Fi通信、设备状态同步等技术难题...

主要工作：
1. 问题/挑战：FreeRTOS任务调度优先级冲突导致关键任务响应延迟...
2. 解决方案：采用静态优先级分配和信号量同步机制...
3. 技术细节：精确配置任务堆栈大小为1024字节，使用消息队列传递控制命令...
4. 量化成果：关键任务响应时间从200ms降低至50ms，系统稳定性提升40%...
```

## 更新日志

### v1.0 (2026-03-17)
- 初始版本发布
- 基于微波炉简历模板格式
- 支持自动识别技术挑战
- 支持智能生成量化数据
- 内置docx-to-md转换工具

## 技术支持

如有问题或建议，请联系技能开发者或在OpenClaw社区讨论。

---

**提示**：定期查看`references/微波炉简历模板.docx`，了解最新的嵌入式简历撰写标准和行业最佳实践。