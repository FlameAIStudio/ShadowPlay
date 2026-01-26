# 🎭 ShadowPlay — Hand-Controlled Shadow Puppet Theater
# 🎭 皮影戏 · 手势控制皮影剧场

An interactive shadow-puppet experience controlled by your hands. 

This project uses computer vision to turn real-world gestures into a digital shadow theater — inspired by traditional shadow play, reimagined with modern web technology.

---

一个由你的双手控制的交互式皮影体验。

本项目使用计算机视觉技术，将真实世界的手势转化为数字皮影戏——灵感源自传统皮影艺术，用现代网页技术重新演绎。

### [🚀 Live Demo Used (在线体验)](https://FlameAIStudio.github.io/ShadowPlay/)

![Preview](./ShadowPlay-Preview.gif)

---

## ✨ What is this?
## ✨ 这是什么？

ShadowPlay lets you control a digital puppet using your hands in front of a camera. 

Finger positions, gestures, and movement are translated into joints, strings, and motion — just like a real shadow-puppet stage.

This is not a game. 

It's a **digital ritual toy** — something to play, perform, and explore with.

---

影戏让你用摄像头前的双手控制数字皮影人偶。

手指位置、手势和动作被转化为关节、牵线和运动——就像真实的皮影戏台。

这不是一个游戏。

它是一个**数字仪式玩具**——用来把玩、表演和探索的东西。

---

## 🎮 How to Use
## 🎮 如何使用

1. Open `index.html` in a modern browser (Chrome recommended)
2. Allow camera access
3. Hold your hand in front of the camera
4. Move your fingers to control the puppet

> Good lighting and a clear background will improve tracking accuracy.

---

1. 在现代浏览器中打开 `index.html`（推荐使用 Chrome）
2. 允许摄像头访问
3. 将手放在摄像头前
4. 移动手指来控制皮影

> 良好的光照和清晰的背景会提高追踪精度。

---

## 🖐 Controls
## 🖐 控制方式

- Your **fingers** act as puppet joints 
- Movement controls the puppet body and limbs 
- Depth and distance affect string tension and pose

No keyboard, no mouse — just your hands.

---

- 你的**手指**充当皮影关节
- 移动控制皮影的身体和四肢
- 深度和距离影响牵线张力和姿态

无需键盘，无需鼠标——只用你的双手。

---

## 🧠 How it works
## 🧠 工作原理

- Hand tracking via browser-based computer vision 
- A custom **puppet rig system** maps fingers to joints 
- Canvas rendering creates the shadow-play effect 
- Real-time gesture → motion → shadow

All processing runs locally in your browser.

---

- 通过浏览器内置的计算机视觉进行手部追踪
- 自定义的**皮影骨架系统**将手指映射到关节
- Canvas 渲染创造皮影效果
- 实时手势 → 动作 → 影像

所有处理都在你的浏览器本地运行。

---

## 📁 Project Structure
## 📁 项目结构

```
.
├─ index.html          # Main application / 主应用
├─ puppet.js           # Puppet logic & hand-to-rig mapping / 皮影逻辑与手势映射
├─ assets/
│  └─ images/          # Visual assets / 视觉资源
└─ README.md
```

---

## ⚠️ Notes
## ⚠️ 注意事项

- Camera permission is required
- Works best in Chrome or Edge
- Not optimized for mobile devices

---

- 需要摄像头权限
- 在 Chrome 或 Edge 浏览器中效果最佳
- 未针对移动设备优化

---

## 👤 About the Author | 作者

**Flame (FlameAIStudio)**

🏷️ **Global Indie Dev | AI Explorer | Traditional Culture Enthusiast | ENTP**
✍️ **Dev Logs | Growth Insights | AI Experiments | Daily Inspiration**

🏷️ **出海开发者｜AI探索者｜传统文化爱好者｜ENTP**
✍️ **开发实录｜增长复盘｜AI实验｜日常灵感**

- [![GitHub](https://img.shields.io/badge/GitHub-FlameAIStudio-181717?logo=github&logoColor=white)](https://github.com/FlameAIStudio)
- [![Website](https://img.shields.io/badge/Website-flameai.net-4285F4?logo=google-chrome&logoColor=white)](https://www.flameai.net/)
- [![Xiaohongshu](https://img.shields.io/badge/小红书-福雷姆_Flame-FF2442?logo=xiaohongshu&logoColor=white)](https://xhslink.com/m/4hpU0mLDqkm)
- [![Douyin](https://img.shields.io/badge/抖音-flameai-000000?logo=tiktok&logoColor=white)](https://v.douyin.com/wdahg7Imp6M/)


<table>
  <tr>
    <td align="center">
      <img src="./assets/wechat_qr.jpg" width="200" />
      <br />
      公众号
    </td>
    <td align="center">
      <img src="./assets/douyin_qr.jpg" width="200" />
      <br />
      抖音
    </td>
    <td align="center">
      <img src="./assets/xiaohongshu_qr.jpg" width="200" />
      <br />
      小红书
    </td>
  </tr>
</table>

---

由 **Flame (FlameAIStudio)** 创作

独立产品开发者 & 传统文化爱好者。

我构建网页产品、视觉实验和开源项目，探索现代技术如何重新诠释传统结构和仪式体验。

- GitHub: https://github.com/FlameAIStudio 
- 网站: https://www.flameai.net/

---

## 📄 License
## 📄 许可证

MIT — free to use, modify, remix, and share.

MIT — 自由使用、修改、重混和分享。
