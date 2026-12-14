# Review Helper

把课件、阅读材料或笔记做成离线交互复习页。生成器使用 Python 3.9+ 标准库，无需 API 密钥或安装依赖。界面可切换中文和英文，内容支持 Unicode。建议用新版 Chrome 或 Edge 打开。完整文件夹可作为项目根目录发布，请只分享本目录，排除个人课程资料。

## 先试运行 / Quick start

在本文件夹打开终端，运行以下命令。macOS 或 Linux 可把 python 换成 python3。

    python scripts/build.py example.json demo.html

双击 demo.html。示例只演示两种英语时态。实际使用时把 example.json 换成模型生成的 course.json。HTML 可独立复制，搜索、筛选、点图、拖动、缩放、回忆卡和进度保存都在浏览器内完成。移动文件或切换浏览器前导出进度。

## 与不同模型一起用 / Model-neutral workflow

支持 SKILL.md 的客户端可将完整目录放在客户端指定的技能目录中，目录名 review-helper。其他助手可直接读取 SKILL.md、README.md 和 example.json。无需专用插件。只有聊天功能时，上传这三个文件和课件，复制下方提示词，再将回复保存为 UTF-8 的 course.json，在本地运行生成器。材料过长就按单元分批提取，再合并去重，检查所有 ID。仅向可信的服务提供有权分享的资料。

> 按 SKILL.md 处理随附材料。课程为___，范围___，用中文解释并保留英文术语。按 README 的数据格式只返回完整 JSON，不能访问的资料明确列入 note。同时生成 en 字段中的英文版课程内容。先核对页码、例题和推理方向，给所有主题建立有条件的连线，提供分支题、对比和自测。若能执行脚本，请直接生成并测试 HTML。

Read SKILL.md, this schema and example.json alongside the source material. Produce UTF-8 course.json, then run python scripts/build.py course.json review.html. Any assistant capable of reading the sources and writing JSON can participate. A chat-only model needs a local build step. Choose 中文 CHI or ENG in the header.

## 数据格式 / Schema

- title 课程标题，key 唯一进度标识，note 范围与缺失说明。字段为纯文本，公式用 Unicode。勿写 HTML。
- nodes 每行固定 17 项，顺序为 [id, 分组, 单元, PDF起页, PDF止页, 短标题, 原文术语, 公式或核心命题, 前提与直觉, 推导, 例题及步骤, 易错点或反例, 自测题, 答案与理由, 类别, 重点0或1, 实验名]。英文 ID 仅用字母数字下划线和短横线。页码从1开始。无页码时按段编号并说明。自编内容请标明。
- edges 每行 [起点id, 终点id, 类型编号, 条件或关系说明]。0 前置，1 推出，2 应用，3 等价，4 易混，5 分类。概览每组取首个主题，详图展示一组，聚焦跨组查看。
- routes 可选，每项为 [二选一问题, 是分支, 否分支]，分支继续嵌套或写目标 id。pairs 可选，每项为 [比较标题, id1, id2]。
- 实验名默认空字符串。内置数学演示 gd、newton、convex、cone、kkt、hessian、smooth、strong，分别对应步长、牛顿迭代、弦、切锥、乘子、曲率、光滑上界、强凸下界。其他科目如需新演示，同步扩展 build.py 的白名单和 assets/review.html 的 lab 函数。不要将模型返回的代码作为数据执行。
- 可选参数 --pages pages.json 接收对象，键为单元，值为按物理页排序的 WebP 图片纯 Base64 字符串数组。缺省仍可看来源范围。仅在获准时嵌入原页。
- 快速检查每单元的页码、所有关联、答案、手机布局和离线打开。示例数据、自测反馈不能代表考试预测。请勿公开带私人笔记或受限课件的成品。
可选 locator 指定来源单位，例如 PDF、段落、章节。默认显示页。

## 语言设置 / Language settings

点击页首的 中文 CHI 或 ENG 即时切换。语言偏好保存在当前浏览器，两个版本共用进度、星标与错题。可用两种语言搜索。课件原图保持原样。旧版单语数据仍可使用，未提供翻译时只切换界面。

For a bilingual course, keep Chinese content at the top level and add an en object containing title, note, nodes, edges, routes and pairs. See example.json. The optional locator can also be translated. Use identical IDs, ordering, page ranges, priorities, lab codes and branch structure. Translate group, unit and category names consistently. Keep key and pages only at the top level. The builder checks alignment. Without en, the interface switches while the supplied content remains unchanged. No online translation or API calls are used.
