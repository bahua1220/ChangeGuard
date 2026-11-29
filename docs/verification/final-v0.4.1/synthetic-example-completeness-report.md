# ChangeGuard 潜在遗漏修改检查

基于历史共同修改规则的人工检查建议；未调用 AI。

- 仓库：D:\Codex\2026-11-23\the-topic-of-our-code-project\work\changeguard-final-v04\data\completeness_demo_repository
- 分支：refs/heads/main；tip：25cb91a2f6088aa8d6f60f721999c3b029aa8805
- 快照：ce5c0c31cbb516ce5cc29ca5；检测器：cochange-v1
- 目标提交：af345609fb3a7315085d2061eac9d59aadb28293
- 提交说明：demo: auth-only change (missing test update)
- 历史：窗口上限 500，已采集祖先 12，有效事务 11
- 阈值：共同修改至少 3 次；关联比例至少 60%；每提交最多 20 个路径

## 检查结果

发现建议人工检查的关联文件。

## 当前提交触及的路径

- src/auth.py

## 候选与解释

### 建议检查 tests/test_auth.py

- 触发文件：src/auth.py。历史中修改它的 4 条有效提交里，有 4 条也修改了该候选，关联比例 100.0%。
- 共同修改依据（最多 5 条）：de15afef265a29bad0a94bc0fbf2ed24fd086758, c9052bddb9b2137596fa7574bee3cc8254606c11, bfa5f52e68472b39e3503ce0ee3fb16df1c4692b, 84e93472028942d97076bac91609d7f26983f55e


## 范围与口径

- 只使用目标提交的祖先，并与当前快照已采集提交取交集；不使用目标本身、后续提交或同级分支。
- 历史窗口独立于页面日期、作者及模块筛选；当前提交使用完整路径列表。
- 仅学习 MODIFY 文本变更；跳过 merge、大规模提交、锁文件、生成目录和窗口内重命名/删除过的路径。
- 候选必须存在于目标提交的文件树，且没有被该提交触及。
- 关联比例 = 共同修改次数 / 触发文件的修改次数，分母限于有效历史事务；不是缺陷概率。
- 文件级历史相关性不能证明业务上必须一起修改；可能误报或漏报，未提示也不证明变更完整。
- 跳过事务：{'merge': 0, 'large': 0, 'no_text_modifications': 1}；窗口内不稳定路径：0 个。
