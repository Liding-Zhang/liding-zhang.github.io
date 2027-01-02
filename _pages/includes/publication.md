<h1 id="-selected-publications">📝 <span class="lang-en">Selected Publications</span><span class="lang-zh">代表论文</span></h1>

<div style="position: relative; display: inline-block; width: 100%;">
  <picture>
    <source srcset="images/one_page_rep-1200.webp" type="image/webp">
    <img src="images/one_page_rep.jpg" width="1873" height="1057" style="width: 100%; height: auto;" alt="Publication preview" data-zh-alt="代表论文概览" loading="lazy" decoding="async"/>
  </picture>

  <!-- 悬浮在图片上的 PDF 链接 -->
  <a href="{% if jekyll.environment == 'development' %}https://liding-zhang.github.io{% endif %}/files/Liding_Zhang_Publication_List.pdf" target="_blank" class="pdf-link"
     style="position: absolute; top: 1%; left: 0;
            background: rgba(230,245,244,0.9);
            padding: 0.4em 0.8em;
            border-radius: 6px;
            font-size: 0.9em;
            text-decoration: none;
            color: rgba(34,75,141,255);
            font-weight: bold;">
    📄 <u>{% include bilingual.html en="Full list (PDF)" zh="完整论文列表（PDF）" %}</u>
  </a>
</div>

<style>
/* 手机屏幕适配 */
@media (max-width: 768px) {
  .pdf-link {
    font-size: 0.7em;        /* 更小字体 */
    padding: 0.25em 0.5em;   /* 更小按钮 */
  }
}
</style>


## <span class="lang-en">Multi-Source Subset Optimization</span><span class="lang-zh">多源子集优化</span>
{: #multi-source-subset-optimization}

1. **<span class="lang-en">Estimated Informed Anytime Search for Sampling-Based Planning via Adaptive Sampler</span><span class="lang-zh">基于自适应采样器的采样规划：估计信息引导的随时搜索</span>**
<br /><u>Liding Zhang</u>, Kuanqi Cai, Yu Zhang, Zhenshan Bing, Chaoqun Wang, Fan Wu, Sami Haddadin, Alois Knoll
<br /> **IEEE T-ASE 2025** 
[[arXiv](https://arxiv.org/pdf/2508.21549)] 
[[{% include bilingual.html en="video" zh="视频" %}](https://youtu.be/30RsBIdexTU)]
[[doi](https://doi.org/10.1109/TASE.2025.3590084)]

2. **<span class="lang-en">Tree-Based Grafting Approach for Bidirectional Motion Planning with Local Subsets Optimization</span><span class="lang-zh">基于局部子集优化的双向运动规划树嫁接方法</span>**
<br /><u>Liding Zhang</u>, Yao Ling, Zhenshan Bing, Fan Wu, Sami Haddadin, Alois Knoll
<br /> **IEEE RA-L 2025<span class="lang-en"> (also presented at IROS 2025)</span><span class="lang-zh">（同时在 IROS 2025 作报告）</span>**
[[arXiv](https://arxiv.org/pdf/2508.19776)] 
[[{% include bilingual.html en="video" zh="视频" %}](https://youtu.be/3mfCRL5SQIU)]
[[doi](https://doi.org/10.1109/LRA.2025.3562369)]

3. **<span class="lang-en">Multi-Sets Trees (MST*): Accelerated Asymptotically Optimal Motion Planning Optimization Informed by Multiple Domain Subsets</span><span class="lang-zh">多集合树（MST*）：利用多个域子集的信息加速渐近最优运动规划</span>**
<br /><u>Liding Zhang</u>, Sicheng Wang, Kuanqi Cai, Zhenshan Bing, Alois Knoll
<br /> **IROS 2025**
[[{% include bilingual.html en="video" zh="视频" %}](https://youtu.be/obftvS0a41M)]
[[doi](https://doi.org/10.1109/IROS60139.2025.11246371)]


4. **<span class="lang-en">Motion Planning for Robotics: A Review for Sampling-based Planners</span><span class="lang-zh">机器人运动规划：基于采样的规划器综述</span> 🏆<a href="/files/BIROB_BestPaper.pdf" style="background:#ffecec; color:#a00000; padding:2px 6px; border-radius:6px; text-decoration:none;">{% include bilingual.html en="Best Paper" zh="最佳论文" %}</a>**
<br /><u>Liding Zhang</u>, Kuanqi Cai, Zewei Sun, Zhenshan Bing, Chaoqun Wang, Luis Figueredo, Sami Haddadin, Alois Knoll
<br /> **BIRoB 2025**
[[arXiv](https://arxiv.org/pdf/2410.19414)] 
[[doi](https://doi.org/10.1016/j.birob.2024.100207)]




## <span class="lang-en">Information-Guided Motion Planning</span><span class="lang-zh">信息引导的运动规划</span>
{: #information-guided-motion-planning}

1. **<span class="lang-en">Just-in-Time Informed Trees: Manipulability-Aware Asymptotically Optimized Motion Planning</span><span class="lang-zh">即时信息引导树：考虑可操作度的渐近优化运动规划</span>**
<br />Kuanqi Cai*, <u>Liding Zhang*</u>, Xinwen Su, Kejia Chen, Chaoqun Wang, Sami Haddadin, Alois Knoll, Arash Ajoudani, Luis Figueredo
<br /> **IEEE/ASME T-Mech 2025**
[[{% include bilingual.html en="video" zh="视频" %}](https://youtu.be/nL1BMHpMR7c)]
[[doi](https://doi.org/10.1109/TMECH.2025.3570573)]

2. **<span class="lang-en">Genetic Informed Trees (GIT*): Path Planning via Reinforced Genetic Programming Heuristics</span><span class="lang-zh">遗传信息引导树（GIT*）：基于强化遗传编程启发式方法的路径规划</span>**
<br /><u>Liding Zhang</u>, Kuanqi Cai, Zhenshan Bing, Chaoqun Wang, Alois Knoll
<br /> **BIRoB 2025**
[[arXiv](https://arxiv.org/pdf/2508.20871)] 
[[{% include bilingual.html en="video" zh="视频" %}](https://youtu.be/URjXbc_BiYg)]
[[doi](https://doi.org/10.1016/j.birob.2025.100237)]

3. **<span class="lang-en">Direction Informed Trees (DIT*): Optimal Path Planning via Direction Filter and Direction Cost Heuristic</span><span class="lang-zh">方向信息引导树（DIT*）：基于方向过滤与方向代价启发式的最优路径规划</span>**
<br /><u>Liding Zhang</u>, Kejia Chen, Kuanqi Cai, Yu Zhang, Yixuan Dang, Yansong Wu, Zhenshan Bing, Fan Wu, Sami Haddadin, Alois Knoll
<br /> **ICRA 2025**
[[arXiv](https://arxiv.org/pdf/2508.19168)] 
[[{% include bilingual.html en="video" zh="视频" %}](https://youtu.be/2SX6QT2NOek)]
[[doi](https://doi.org/10.1109/ICRA55743.2025.11127725)]

4. **<span class="lang-en">Elliptical K-Nearest Neighbors -- Path Optimization via Coulomb's Law and Invalid Vertices in C-space Obstacles</span><span class="lang-zh">椭圆 K 近邻：利用库仑定律和构型空间障碍物内的无效顶点优化路径</span>**
<br /><u>Liding Zhang</u>, Zhenshan Bing, Yu Zhang, Kuanqi Cai, Lingyun Chen, Fan Wu, Sami Haddadin, Alois Knoll
<br /> **IROS 2024**
[[arXiv](https://arxiv.org/pdf/2508.19771)] 
[[{% include bilingual.html en="video" zh="视频" %}](https://youtu.be/s7CHNLbVo6k)]
[[doi](https://doi.org/10.1109/IROS58592.2024.10802280)]



## <span class="lang-en">Adaptive and Batch-based Sampling</span><span class="lang-zh">自适应采样与批量采样</span>
{: #adaptive-and-batch-based-sampling}

1. **<span class="lang-en">APT*: Asymptotically Optimal Motion Planning via Adaptively Prolated Elliptical R-Nearest Neighbors</span><span class="lang-zh">APT*：基于自适应长椭圆 R 近邻的渐近最优运动规划</span>**
<br /><u>Liding Zhang</u>, Sicheng Wang, Kuanqi Cai, Zhenshan Bing, Fan Wu, Chaoqun Wang, Sami Haddadin, Alois Knoll
<br /> **IEEE RA-L 2025**
[[arXiv](https://arxiv.org/pdf/2508.19790)] 
[[{% include bilingual.html en="video" zh="视频" %}](https://youtu.be/gCcUr8LiEw4)]
[[doi](https://doi.org/10.1109/LRA.2025.3598616)]

2. **<span class="lang-en">CIT*: Context-Based Biased Batch-Sampling for Almost-Surely Asymptotically Optimal Motion Planning</span><span class="lang-zh">CIT*：面向几乎必然渐近最优运动规划的上下文偏置批量采样</span>**
<br /><u>Liding Zhang</u>, Yankun Wei, Kuanqi Cai, Zhenshan Bing, Yuan Meng, Fan Wu, Sami Haddadin, Alois Knoll
<br /> **IROS 2025**
[[{% include bilingual.html en="video" zh="视频" %}](https://youtu.be/SG2cy9WmjD0)]
[[doi](https://doi.org/10.1109/IROS60139.2025.11246858)]


3. **<span class="lang-en">Deep Fuzzy Optimization for Batch-Size and Nearest Neighbors in Optimal Robot Motion Planning</span><span class="lang-zh">最优机器人运动规划中批量大小与近邻选择的深度模糊优化</span>**
<br /><u>Liding Zhang</u>, Qiyang Zong, Yu Zhang, Zhenshan Bing, Alois Knoll
<br /> **IEEE CBS 2025**
[[arXiv](https://arxiv.org/pdf/2508.20884)] 
[[{% include bilingual.html en="video" zh="视频" %}](https://youtu.be/NrNs9zebWWk.)]
[[doi](https://doi.org/10.1109/CBS65871.2025.11267553)]

4. **<span class="lang-en">Flexible Informed Trees (FIT*): Adaptive Batch-Size Approach in Informed Sampling-Based Path Planning</span><span class="lang-zh">灵活信息引导树（FIT*）：信息引导采样路径规划中的自适应批量大小方法</span>**
<br /><u>Liding Zhang</u>, Zhenshan Bing, Kejia Chen, Lingyun Chen, Kuanqi Cai, Yu Zhang, Fan Wu, Peter Krumbholz, Zhilin Yuan, Sami Haddadin, Alois Knoll
<br /> **IROS 2024**
[[arXiv](https://arxiv.org/pdf/2310.12828)] 
[[{% include bilingual.html en="video" zh="视频" %}](https://youtu.be/N9HdU56v1nU)]
[[doi](https://doi.org/10.1109/IROS58592.2024.10802466)]
