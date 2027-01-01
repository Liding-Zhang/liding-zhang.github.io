<h1 id="-selected-projects">🌏 <span class="lang-en">Selected Projects</span><span class="lang-zh">代表项目</span></h1>

<style>
.demo-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr); /* 桌面端 3 列 */
  gap: 0.2rem; /* 行列间距 */
}

/* 手机端窄屏：2 列 */
@media (max-width: 768px) {
  .demo-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

.demo-grid .demo-item {
  position: relative;
  width: 100%;
  padding-top: 56.25%; /* 16:9 高宽比 */
}

.demo-grid .demo-item img {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: auto;
  object-fit: cover;
}

.demo-grid .demo-item p {
  text-align: center;
  margin: 0.5rem 0 0 0;
  word-break: break-word;
}
</style>

<div class="demo-grid">
  <div class="demo-item">
    {% include project-animation.html name="central" width="600" height="338" alt="Small demo section at AI.BAY conference" zh_alt="AI.BAY 大会开幕式上的机器人演示" first_row=true %}
    <p><span class="lang-en">Small demo section in <u>AI.BAY</u> conference opening at the Deutsches Museum in Munich</span><span class="lang-zh">在慕尼黑德意志博物馆举行的 <u>AI.BAY</u> 大会开幕式上演示机器人系统</span></p>
  </div>
  <div class="demo-item">
    {% include project-animation.html name="collective" width="600" height="338" alt="Collective Learning demonstration at an ICRA talk" zh_alt="ICRA 报告中的集体学习演示" first_row=true %}
    <p><span class="lang-en">Collaborating with <a href="https://www.leopoldina.org/mitgliederverzeichnis/mitglieder/member/Member/show/sami-haddadin/" target="_blank"><b>Prof. Sami Haddadin</b></a> to present Collective Learning at ICRA talk</span><span class="lang-zh">与 <a href="https://www.leopoldina.org/mitgliederverzeichnis/mitglieder/member/Member/show/sami-haddadin/" target="_blank"><b>Sami Haddadin</b></a> 教授在 ICRA 报告中共同演示集体学习</span></p>
  </div>
  <div class="demo-item">
    {% include project-animation.html name="gearbox" width="600" height="338" alt="Robot manipulator assembling a gearbox transmission" zh_alt="机械臂组装变速箱" first_row=true %}
    <p><span class="lang-en">Robot manipulator assembling a gearbox transmission using multiple tools</span><span class="lang-zh">机械臂使用多种工具组装变速箱</span></p>
  </div>
  <div class="demo-item">
    {% include project-animation.html name="pddl" width="600" height="338" alt="Ontology-based intralogistics assembly planning demonstration" zh_alt="基于本体的厂内物流装配规划演示" %}
    <p><span class="lang-en">Collaborating with <a href="https://www.professoren.tum.de/vogel-heuser-birgit" target="_blank"><b>Prof. Birgit Vogel-Heuser</b></a> on ontology-based intralogistics assembly planning</span><span class="lang-zh">与 <a href="https://www.professoren.tum.de/vogel-heuser-birgit" target="_blank"><b>Birgit Vogel-Heuser</b></a> 教授合作研究基于本体的厂内物流装配规划</span></p>
  </div>
  <div class="demo-item">
    {% include project-animation.html name="darko_cable" width="800" height="450" alt="AGV fleet collaborating with a DARKO robot" zh_alt="自动导引车与 DARKO 机器人协作" %}
    <p><span class="lang-en">Fleet management through <u>multi-robot collaboration</u> with AGVs and DARKO robot</span><span class="lang-zh">通过自动导引车（AGV）与 DARKO 机器人的<u>多机协作</u>实现车队管理</span></p>
  </div>
  <div class="demo-item">
    {% include project-animation.html name="cableRouting" width="600" height="338" alt="Tactile-based cable routing demonstration" zh_alt="基于触觉的线缆布设演示" %}
    <p><span class="lang-en">Tactile-based cable routing and force error handling with Kejia Chen and <a href="https://www.ce.cit.tum.de/air/people/prof-dr-ing-habil-alois-knoll/" target="_blank"><b>Prof. Alois Knoll</b></a></span><span class="lang-zh">与 Kejia Chen 和 <a href="https://www.ce.cit.tum.de/air/people/prof-dr-ing-habil-alois-knoll/" target="_blank"><b>Alois Knoll</b></a> 教授合作研究基于触觉的线缆布设与力误差处理</span></p>
  </div>
</div>

<!-- llm darko -->
<div class='paper-box'><div class='paper-box-image'><a href="https://drapandiger.github.io/GODHS/">{% include project-animation.html name="llm_darko" alt="Language-enhanced mobile manipulation demonstration" zh_alt="语言增强的移动操作演示" width="800" height="450" %}</a></div>
<div class='paper-box-text' markdown="1">

<strong style="font-size: 1.1em;">**<span class="lang-en">Language-Enhanced Mobile Manipulation for Efficient Object Search in Indoor Environments</span><span class="lang-zh">利用语言增强移动操作，实现室内环境中的高效物体搜索</span>**</strong>


<u>Liding Zhang</u>, Zeqi Li, Kuanqi Cai, Qian Huang, Zhenshan Bing, Alois Knoll

<span class="lang-en">2025 IEEE IROS Workshop on Edge AI for Robotics</span><span class="lang-zh">2025 年 IEEE IROS 机器人边缘人工智能研讨会</span> [[openReview](https://openreview.net/forum?id=3vKbeZbleY)]

<span class="lang-en">2025 IEEE International Conference on Cyborg and Bionic Systems (CBS 2025)</span><span class="lang-zh">2025 年 IEEE 人机融合与仿生系统国际会议（CBS 2025）</span>

[[arXiv](https://arxiv.org/pdf/2508.20899)] [[doi](https://doi.org/10.1109/CBS65871.2025.11267741)] [[{% include bilingual.html en="video" zh="视频" %}](https://www.youtube.com/watch?v=iU6U3HwSC9U&feature=youtu.be)] [[{% include bilingual.html en="site" zh="项目主页" %}](https://drapandiger.github.io/GODHS/)]
</div>
</div>
