# 🌏 Selected Projects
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
    {% include project-animation.html name="central" width="600" height="338" alt="Small demo section at AI.BAY conference" first_row=true %}
    <p>Small demo section in <u>AI.BAY</u> conference opening at the Deutsches Museum in Munich</p>
  </div>
  <div class="demo-item">
    {% include project-animation.html name="collective" width="600" height="338" alt="Collective Learning demonstration at an ICRA talk" first_row=true %}
    <p>Collaborating with <a href="https://www.leopoldina.org/mitgliederverzeichnis/mitglieder/member/Member/show/sami-haddadin/" target="_blank"><b>Prof. Sami Haddadin</b></a> to present Collective Learning at ICRA talk</p>
  </div>
  <div class="demo-item">
    {% include project-animation.html name="gearbox" width="600" height="338" alt="Robot manipulator assembling a gearbox transmission" first_row=true %}
    <p>Robot manipulator assembling a gearbox transmission using multiple tools</p>
  </div>
  <div class="demo-item">
    {% include project-animation.html name="pddl" width="600" height="338" alt="Ontology-based intralogistics assembly planning demonstration" %}
    <p>Collaborating with <a href="https://www.professoren.tum.de/vogel-heuser-birgit" target="_blank"><b>Prof. Birgit Vogel-Heuser</b></a> on ontology-based intralogistics assembly planning</p>
  </div>
  <div class="demo-item">
    {% include project-animation.html name="darko_cable" width="800" height="450" alt="AGV fleet collaborating with a DARKO robot" %}
    <p>Fleet management through <u>multi-robot collaboration</u> with AGVs and DARKO robot</p>
  </div>
  <div class="demo-item">
    {% include project-animation.html name="cableRouting" width="600" height="338" alt="Tactile-based cable routing demonstration" %}
    <p>Tactile-based cable routing and force error handling with Kejia Chen and <a href="https://www.ce.cit.tum.de/air/people/prof-dr-ing-habil-alois-knoll/" target="_blank"><b>Prof. Alois Knoll</b></a></p>
  </div>
</div>

<!-- llm darko -->
<div class='paper-box'><div class='paper-box-image'><a href="https://drapandiger.github.io/GODHS/">{% include project-animation.html name="llm_darko" alt="Language-enhanced mobile manipulation demonstration" width="800" height="450" %}</a></div>
<div class='paper-box-text' markdown="1">

<strong style="font-size: 1.1em;">**Language-Enhanced Mobile Manipulation for Efficient Object Search in Indoor Environments**</strong>


<u>Liding Zhang</u>, Zeqi Li, Kuanqi Cai, Qian Huang, Zhenshan Bing, Alois Knoll

2025 IEEE IROS Workshop on Edge AI for Robotics [[openReview](https://openreview.net/forum?id=3vKbeZbleY)]

2025 IEEE International Conference on Cyborg and Bionic Systems (CBS 2025)

[[arXiv](https://arxiv.org/pdf/2508.20899)] [[doi](https://doi.org/10.1109/CBS65871.2025.11267741)] [[video](https://www.youtube.com/watch?v=iU6U3HwSC9U&feature=youtu.be)] [[site](https://drapandiger.github.io/GODHS/)]
</div>
</div>
