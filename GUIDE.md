# 主页维护

此目录是 `codeBear-1/codeBear-1` 公开个人主页仓库的完整内容。

修改 `profile.json` 中的名称、文案和项目，运行 `python build-profile.py` 生成 README 和插画。只使用 Python 标准库；无需额外依赖、密码或个人访问令牌。所有 SVG 均为独立矢量图，不依赖外部图片服务。手机和深浅色主题有独立版本。

贡献图来自 GitHub 公开日历，按 GitHub 原始活动等级着色；“活跃日”表示有贡献的日期数量，不是提交总数，也不读取私有仓库。抓取失败时脚本退出，保留上一次成功的页面。

设计参考 https://github.com/ccch1mneyyy 的留白、衬线排版与分区结构。文案、熊与山水插画为本页重新制作，没有使用对方照片或个人身份资料。展示的 Fork 明确标注为学习项目。

`.github/workflows/update-profile.yml` 每日更新公开贡献图，也可在 Actions 页面手动运行。仅当生成文件变化时提交。
