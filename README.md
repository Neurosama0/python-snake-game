# 贪吃蛇（Python + Pygame）

> 一个 94 行写完的贪吃蛇小游戏，用来练 Pygame 的事件循环、碰撞判定与游戏主循环。
>
> A compact 94-line Snake game built with Pygame: 50×50 grid, WASD control,
> wrap-around edges, self-collision game over.

## 玩法

| 操作 | 按键 |
|---|---|
| 上 / 下 / 左 / 右 | `W` / `S` / `A` / `D` |

- 吃到红点，长度 +1
- 撞到自己 → 游戏结束，屏幕显示「游戏结束」和最终长度，2 秒后自动退出
- 从边缘走出去会从对面穿回来（穿墙，不会死）

## 运行

```bash
pip install pygame
python 贪吃蛇.py
```

需要 Python 3（开发环境为 3.12）。

## 实现要点

| 点 | 做法 |
|---|---|
| 场地 | 500×500 像素窗口，坐标都是 10 的整数倍 → 逻辑上是 50×50 的格子 |
| 帧率 | `clock.tick(20)`，每秒 20 帧，速度与机器性能无关 |
| 移动 | 蛇身**从尾到头**逐节继承前一节的位置（`copy.deepcopy`），再把头按方向推进一格 |
| 方向互斥 | 按下方向键时检查反方向状态，避免一帧内 180° 掉头把自己撞死 |
| 穿墙 | 坐标越界后取模回绕（`>=500 → 0`，`<0 → 490`） |
| 食物 | 在网格内随机生成；吃到后重新生成，并做「不与蛇身重叠」的检查 |
| 碰撞 | 每一步结束后判断 `head in body[1:]` |
| 计分 | 直接显示蛇身长度（`长度 %d`） |

## 已知限制

- **字体是 Windows 专属**：用了 `SysFont('microsoftyahei')`，在 Linux / macOS 上会回退到默认字体，功能不受影响但字形不同
- 无音效、无暂停、无最高分记录
- 蛇身移动用逐节 `deepcopy`，蛇很长时是 O(n²)；改成 `collections.deque` 头插尾删会更省
- 食物生成有一层 `len(snake_list) < 2500` 的保护，满屏时是边界情况

## License

[MIT](LICENSE)
