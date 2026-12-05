# pairwise-image-crop-history

## 领域

应用开发

## 主题

图片裁剪历史与导出

## 说明

撤销按操作栈、导出按当前状态、旋转按元数据。

## 目录

- `mobile/__init__.py`
- `mobile/crophist.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_crophist.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
