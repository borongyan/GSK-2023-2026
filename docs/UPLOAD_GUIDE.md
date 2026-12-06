# GitHub 初始上传步骤

仓库：`https://github.com/borongyan/GSK-2023-2026`

目前仓库为空，需要先创建第一次提交。

## 推荐方式：GitHub Desktop + Trae

1. 在浏览器登录你自己的 GitHub 账号，打开上面的仓库。
2. 如果仓库仍为空，先点击 `Add a README` 或 `Add file`，创建一个初始 `README.md` 并提交到 `main`。也可以直接在本地初始化并第一次 push。
3. 安装并打开 GitHub Desktop，登录同一个 GitHub 账号。
4. 选择 `File → Clone repository`，选择 `borongyan/GSK-2023-2026`，克隆到电脑上的一个固定目录。
5. 解压本模板包，把模板中的文件和文件夹复制到克隆目录；出现同名 README 时，保留本模板的完整版本。
6. 将原始资料复制到相应目录：
   - 2023—2025思政专项 Excel → `data/raw/2023-2025/`
   - 2024—2025年度项目 Excel → `data/raw/2024-2025/`
   - 2026重点、青年、一般三个 PDF → `data/raw/2026/`
7. 不要把原始 ZIP 和已解压的相同文件重复上传；保留原始 Excel/PDF 即可。
8. 在 Trae 中打开这个本地仓库文件夹，后续可让 Trae 协助整理 CSV、更新文档和编写检索页面。
9. 回到 GitHub Desktop，检查变更文件清单；确认无临时文件、无错误版本后，填写提交说明，例如 `Initialize project structure and source register`。
10. 点击 `Commit to main`，再点击 `Push origin`。
11. 打开 GitHub 仓库网页，确认目录和文件都已出现。

## 命令行替代方式

在本机终端执行（需要本机 Git 已安装，并已登录/配置 GitHub 身份验证）：

```bash
git clone https://github.com/borongyan/GSK-2023-2026.git
cd GSK-2023-2026
# 把模板文件和原始资料复制到本目录

git add .
git status
git commit -m "Initialize national social science fund project database"
git push -u origin main
```

若 `git clone` 提示仓库为空，可先在 GitHub 网页创建 `README.md` 初始提交，再重新 clone；或者在本地执行 `git init -b main`、`git remote add origin ...` 后按 Git 提示完成首次 push。

## 公开仓库注意事项

- 先确认公开发布原始PDF/XLSX是否符合来源网站的使用和转载要求。
- 如果不确定是否可以转载原始文件，可只公开结构化元数据、来源名称、官方链接和文件校验信息，不公开原始PDF/XLSX。
- 不要上传账号密码、访问令牌、个人联系方式、未公开申请书、评审信息或其他非公开材料。
- 不要在未核验前添加 MIT/CC 等许可证；代码许可与数据许可应分别考虑。
