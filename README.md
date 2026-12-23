<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <img src="./assets/hero-light.svg" alt="Strathmore — PhD Researcher at ShanghaiTech University" width="100%" />
</picture>

<br />

[![ShanghaiTech University](https://img.shields.io/badge/Affiliation-ShanghaiTech_University-334155?style=flat-square&labelColor=1e293b)](https://www.shanghaitech.edu.cn/en/)
[![JACS 2025](https://img.shields.io/badge/JACS_2025-10.1021%2Fjacs.5c16276-4338ca?style=flat-square&labelColor=1e293b)](https://doi.org/10.1021/jacs.5c16276)
[![Email](https://img.shields.io/badge/Email-yumy2022%40shanghaitech.edu.cn-0369a1?style=flat-square&labelColor=1e293b)](mailto:yumy2022@shanghaitech.edu.cn)

</div>

<br />

### About

I build **closed-loop autonomous experimental systems** combining custom wet-lab hardware — a **6-DoF robotic arm**, an **Opentrons OT-2 liquid handler**, and a **real-time optical microscope** for in-situ reaction monitoring — with **machine learning and quantum-chemistry models**. Models propose what to make, robots run the chemistry, the microscope observes the outcome, and structured measurements loop straight back into the model.

<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/closed-loop-dark.svg" />
  <img src="./assets/closed-loop-light.svg" alt="Closed-loop autonomous experimentation workflow: ML/QC Models propose experiments → 6-DoF Robot Arm handles plates → OT-2 Liquid Handler runs synthesis → Optical Microscope monitors reactions in real time → Experiment Data feeds back to models" width="100%" />
</picture>

<br />

### Research Focus

| | Direction | Focus |
| :-: | :--- | :--- |
| **`01`** | **ML-Driven Materials Discovery** | Cocrystal prediction, SHAP interpretability, and chemical-space exploration |
| **`02`** | **Causal Inference × Quantum Chemistry** | QC calculations as interventional data (`do`-operators) to adjudicate competing mechanisms |
| **`03`** | **Laboratory Automation** | OT-2 protocol engineering, autonomous experiment loops, and vision-based reaction monitoring |
| **`04`** | **Bayesian Optimization** | Multi-fidelity BO connecting predictive models directly with physical wet-lab experiments |

<br />

### Featured Projects

<table>
  <tr>
    <td colspan="2" valign="top">
      <h4><a href="https://github.com/Strathm0re/Cocrystal">Cocrystal</a> &nbsp;<img src="https://img.shields.io/badge/JACS_'25-Published-4338ca?style=flat-square" alt="Published in JACS 2025" align="absmiddle" /></h4>
      <p><b>Data-driven discovery of polar organic cocrystals</b> — integrating XGBoost + SHAP force-plot analysis, fine-tuned MolCLR embeddings + t-SNE chemical-space mapping, automated synthesis screening, and computer-vision classification.</p>
      <p align="center">
        <a href="https://doi.org/10.1021/jacs.5c16276">
          <img src="./assets/cocrystal-fig1.png" alt="Overview figure from JACS 2025 cocrystal paper: Knowledge discovery, Molecule design, Automated synthesis, HT characterization, and 46% polar cocrystal discovery rate" width="100%" />
        </a>
      </p>
      <p align="center">
        <sub><a href="https://doi.org/10.1021/jacs.5c16276"><i>J. Am. Chem. Soc.</i> <b>2025</b>, <i>147</i> (49), 45523–45535 ↗</a> &nbsp;·&nbsp; <a href="https://github.com/Strathm0re/Cocrystal">Code &amp; Data ↗</a> &nbsp;·&nbsp; <code>Python</code> <code>RDKit</code> <code>scikit-learn</code> <code>XGBoost</code> <code>OpenCV</code></sub>
      </p>
      <details>
        <summary><sub>More figures from the paper (SHAP · t-SNE · Screening)</sub></summary>
        <br />
        <p align="center">
          <img src="https://raw.githubusercontent.com/Strathm0re/Cocrystal/main/figure/figure2.png" alt="Feature contributions, SHAP analysis, and t-SNE cocrystal chemical space" width="100%" />
          <br />
          <sub><b>Figure 2.</b> SHAP feature contributions and t-SNE visualization of cocrystal chemical space.</sub>
        </p>
        <p align="center">
          <img src="https://raw.githubusercontent.com/Strathm0re/Cocrystal/main/figure/figure3.png" alt="Virtual screening funnel, AutoGluon classification, and targeted candidates" width="100%" />
          <br />
          <sub><b>Figure 3.</b> Virtual screening pipeline, AutoGluon SHAP classification, and targeted candidates.</sub>
        </p>
      </details>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4><a href="https://github.com/Strathm0re/causal-agent">CausalQC-Agent</a> &nbsp;<img src="https://img.shields.io/badge/Status-Active_Dev-059669?style=flat-square" alt="Active Development" align="absmiddle" /></h4>
      <p>LLM agent that adjudicates competing mechanism hypotheses in molecular materials — translating structure–property debates into causal graphs and selecting highest-information quantum-chemistry interventions.</p>
      <p><code>PySCF</code> <code>LLM Agents</code> <code>Causal Inference</code> <code>BOED</code></p>
      <p><sub><a href="https://github.com/Strathm0re/causal-agent">Explore repository ↗</a></sub></p>
    </td>
    <td width="50%" valign="top">
      <h4>Lab Automation Toolkit &nbsp;<img src="https://img.shields.io/badge/Access-In_Prep-64748b?style=flat-square" alt="Private while in preparation" align="absmiddle" /></h4>
      <p>Opentrons OT-2 protocol generation, dual-camera computer-vision station for reaction trays, and image-host pipelines for structured experiment records. <i>(Private while in preparation.)</i></p>
      <p><code>Opentrons OT-2</code> <code>OpenCV</code> <code>Robotics</code></p>
    </td>
  </tr>
</table>

<br />

### Tech Stack

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/tech-stack-dark.svg" />
  <img src="./assets/tech-stack-light.svg" alt="Technical stack: ML and computational chemistry, automation and computer vision, reasoning and optimization" width="100%" />
</picture>

<br />

### GitHub Overview

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api?username=Strathm0re&show_icons=true&include_all_commits=true&bg_color=161b22&title_color=f0f6fc&text_color=9eaab8&icon_color=38bdf8&border_color=30363d&border_radius=12" />
  <img height="172" src="https://github-readme-stats.vercel.app/api?username=Strathm0re&show_icons=true&include_all_commits=true&bg_color=f8fafc&title_color=0f172a&text_color=475569&icon_color=0284c7&border_color=e2e8f0&border_radius=12" alt="GitHub stats for Strathm0re" />
</picture>
&nbsp;
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=Strathm0re&layout=compact&bg_color=161b22&title_color=f0f6fc&text_color=9eaab8&border_color=30363d&border_radius=12" />
  <img height="172" src="https://github-readme-stats.vercel.app/api/top-langs/?username=Strathm0re&layout=compact&bg_color=f8fafc&title_color=0f172a&text_color=475569&border_color=e2e8f0&border_radius=12" alt="Top languages for Strathm0re" />
</picture>

</div>

<br />

---

<div align="center">
  <sub>
    <b>Strathmore</b> · PhD Researcher, <a href="https://www.shanghaitech.edu.cn/en/">ShanghaiTech University</a> · <a href="mailto:yumy2022@shanghaitech.edu.cn">yumy2022@shanghaitech.edu.cn</a>
  </sub>
</div>
