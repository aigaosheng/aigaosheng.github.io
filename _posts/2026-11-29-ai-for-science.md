---
layout: post
title: "AI for Science Brief — 29 November 2026: AI-Designed Proteins, RNA Engineering and Autonomous Scientific Discovery"
series: "AI for Science"
description: "Daily briefing on AI-driven scientific discovery, covering protein and RNA design, computational biology, scientific agents, autonomous laboratories and AI-enabled drug discovery, with developments across the US, China and global research ecosystems."
date: 2026-11-29 19:43:00 +0800
type: post
published: true
status: publish
categories:

- AI for Science
tags:
- AI for Science
- Scientific Discovery
- Protein Design
- RNA Design
- Drug Discovery
- Computational Biology
- Autonomous Labs
- Generative AI
- US AI
- China AI
keywords:
- AI for scientific discovery
- AI protein design
- RNA engineering AI
- generative biology
- AI drug discovery
- scientific AI agents
- autonomous laboratories
permalink: /ai-for-science-brief-2026-11-29/
---

# **AI for Science Brief — 29 November 2026**

## **AI-Designed Proteins, RNA Engineering and Autonomous Scientific Discovery**

**Today:** AI for Science is moving from predicting biological structures toward designing functional molecules and experimentally testing them. Two developments published on 27 November are particularly notable: MIT and UT Austin's ProDiT model, which jointly generates protein sequences and structures, and Shanghai Jiao Tong University's EVA model, which designs functional RNA molecules. Meanwhile, the Baker laboratory's RFdiffusion3 research demonstrates the growing potential of generative protein design to produce experimentally active enzymes and therapeutic candidates.

The emerging competitive frontier is not simply building better scientific foundation models. It is connecting models, experimental data, laboratory automation and biological validation into increasingly autonomous discovery systems.

## **Top Stories**

### **1. MIT and UT Austin Introduce ProDiT for Joint Protein Sequence and Structure Generation**

**Protein Design · 27 November 2026**

United States · Computational Biology

[Nat. Biotechnol. | David Baker又一力作！ProteinGenerator蛋白序列、结构共设计 - 智源社区](https://images.openai.com/static-rsc-4/lo7RGIl9mJJeVVnzJKkBLo35V_AQ3kMwMAKOuYne_eeMM87PppNmjnkDs5ze2nKFqf1jrbMoqBFLgp-0pahhtKS3DYTeKj84OdNDgVGlb_5Kr2e1CUU98OxSbhJs7CJ5m5nECHa8T8fJzKy3f5LaG6qezUZprzwIQlYOJ9kFsQA?purpose=inline)

[hub.baai.ac.cn](https://hub.baai.ac.cn/view/40535)

**Bottom line:** Researchers from MIT and the University of Texas at Austin published ProDiT, a 321-million-parameter model that generates protein sequences and their corresponding three-dimensional structures together.

Traditional protein-design pipelines often separate sequence generation from structural prediction. ProDiT attempts to unify these processes, allowing the model to jointly reason about what a protein should look like and which amino-acid sequence could produce that structure.

The research reports performance comparable to RFdiffusion on standard in-silico evaluation checks.

**Why it matters:**

- **Unified design:** Joint sequence and structure generation could reduce the complexity of protein-design pipelines.
- **Computational efficiency:** A relatively compact model offers an alternative to increasingly large scientific foundation models.
- **Research accessibility:** Smaller models may be easier to adapt and deploy in academic and specialised research environments.

**What to watch:** Experimental validation, generalisation to unfamiliar protein families and comparisons with established generative protein-design systems.

Source: [AI4S.fyi — November 2026 research timeline](https://ai4s.fyi/timeline/2026)

### **2. Shanghai Jiao Tong University Introduces EVA for Functional RNA Design**

**RNA Engineering · 27 November 2026**

China · Computational Biology

[Checking your browser - reCAPTCHA](https://images.openai.com/static-rsc-4/62Due6rnHZ7JzmuZOX9vITEpi1vRznKGetg2frydL8AovlUW8PtXaErg3T0vEERR9vRcZJrzFYoJ_ZQIKnvIb8GaufFS7ByDAK7kaiLwJSBbQMAwudHc0ZofZryOjXFynviQj3mqdwPIh-8VSi-HuIpdDJnnq9giazQIgUM0yD4?purpose=inline)

[pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC9701086/)

**Bottom line:** Researchers at Shanghai Jiao Tong University introduced EVA, an AI model for RNA design.

One reported result is particularly interesting: the best designed Broccoli aptamer produced approximately twice the fluorescence of the wild-type molecule in laboratory testing.

Broccoli is a fluorescent RNA aptamer that can bind a fluorescent dye, making it useful for biological imaging and molecular research.

The result suggests that AI-designed RNA can move beyond computational predictions toward experimentally measurable functional improvements.

**Why it matters:**

- **Functional RNA:** AI can help optimise biological molecules for specific experimental functions.
- **Experimental validation:** Laboratory measurements provide stronger evidence than computational benchmarks alone.
- **China's research ecosystem:** The work demonstrates continued advances in specialised AI applications within Chinese academic research.

**What to watch:** Independent replication, broader RNA-design benchmarks and applications in RNA therapeutics, diagnostics and biological imaging.

Source: [AI4S.fyi — November 2026 research timeline](https://ai4s.fyi/timeline/2026)

### **3. RFdiffusion3 Demonstrates Experimental Enzyme Design with Atomic-Level Constraints**

**Generative Biology · 26 November 2026**

[RFdiffusion3を用いた全原子生体分子相互作用のde novo設計蛋白質工学 : crisp_bio](https://images.openai.com/static-rsc-4/zs-swjE1-ZfNRdAGJewsx7D0Cr6z0T1dWARUvW7cQjfT8213KMUy_QD1NXkQzA381xeGcNfdxQ0BNKpD514cL9cWuP3XOokyWJI9MPwFiL3btFMEfXrWN8SOeLhS6uEwiP7ABrM0mVLlLQqDvsXj7-qNlyLXfTMrtNJw22T8mJ8?purpose=inline)

[crisp-bio.blog.jp](https://crisp-bio.blog.jp/archives/39785996.html)

United States · University of Washington Institute for Protein Design

**Bottom line:** David Baker's research group published RFdiffusion3 in *Science*, demonstrating an approach to designing proteins around individual atoms rather than relying exclusively on protein-backbone representations.

This enables more precise modelling of complex molecular environments involving metal ions, ligands, nucleic acids and chemically modified residues.

Two experimental demonstrations are particularly significant:

- **Phosphotriesterases:** Designed enzymes incorporating metal-dependent catalytic sites.
- **Zinc proteases:** Designed proteins targeting transthyretin, a protein associated with ATTR amyloidosis.

The researchers report that both design campaigns produced active catalysts from their initial sets of 96 constructs.

**Why it matters:**

- **Beyond protein binding:** Designing functional enzymes is substantially more challenging than simply designing proteins that bind a target.
- **Atomic-level reasoning:** Explicitly modelling non-protein atoms expands the range of molecular environments AI systems can design.
- **Therapeutic applications:** The approach could support future research into targeted protein degradation and disease-associated proteins.

**Important qualification:** The reported activity is experimental, but the available abstract does not provide complete catalytic rates, the number of active constructs or evidence of therapeutic efficacy. Designing an active enzyme is not equivalent to demonstrating a successful drug.

Source: [Science — RFdiffusion3](https://www.science.org/)

### **4. AI for Science Is Moving Toward Closed-Loop Scientific Discovery**

**Scientific AI Infrastructure · November 2026**

[Self-driving lab combines AI and robotics to improve enzyme performance Labmate Online](https://images.openai.com/static-rsc-4/yYupM6AcFQm6_BS3PFIKjjTqOJzMCQdAioO9qYUcZXEvj2_05lU_cmED5bdWYvhrechOvbhg2GyJWKE6RZh7EYp_zXRLhoDou0Eze0M7QA7KxIUUGKQefw4gN7gBjPCah3kUlQS-mGF5GxGFA2Qu_IdkemhfcdvLNiYlB5UXmSI?purpose=inline)

[labmate-online.com](https://www.labmate-online.com/news/laboratory-news/97/breaking-news/AI-enzyme-self-driving-lab/65216)

**Bottom line:** Recent developments from NVIDIA's Nemotron for Science initiative and research institutions demonstrate an emerging architecture for scientific AI: foundation models connected to specialised scientific tools, experimental datasets and automated laboratories.

NVIDIA's November 16 announcement introduced an integrated scientific AI platform combining:

- Nemotron 3.5 Super VL.
- LitmusBench v0.2, a chemistry evaluation and post-training dataset.
- Scientific agent development recipes.
- GPU infrastructure for controlled scientific workflows.

Participating organisations include Argonne National Laboratory, Lila Sciences, Terray Therapeutics and Therna.

The initiative illustrates how general-purpose models can be adapted to scientific workflows rather than requiring every research task to start with an entirely new specialised model.

**Why it matters:**

- **Scientific agents:** Models can interpret research information, generate code and invoke specialised computational tools.
- **Laboratory integration:** Agents can translate scientific objectives into executable experimental protocols.
- **Domain adaptation:** Scientific datasets and post-training can improve performance on specialised tasks.
- **Infrastructure opportunity:** Secure, high-performance computing becomes an important component of scientific discovery.

**What to watch:** Independent reproducibility, real-world experimental success rates and whether autonomous laboratory workflows can outperform conventional research pipelines economically.

Source: [NVIDIA — Nemotron for Science](https://nvidianews.nvidia.com/_gallery/download_pdf/6afb290a3d633274ba9a0860/)

## **MY TAKE: The Next AI Breakthrough May Come from the Laboratory, Not the Chatbot**

The latest developments reveal three important changes in AI-driven scientific discovery.

### **1. From Predicting Biology to Engineering Biology**

Earlier generations of scientific AI achieved major advances in predicting protein structures and molecular interactions.

The new direction is more ambitious:

- Design proteins with specific biological functions.
- Generate RNA molecules with measurable properties.
- Optimise molecular structures for therapeutic applications.
- Design enzymes that perform chemical reactions.
- Validate computational predictions through laboratory experiments.

ProDiT and EVA illustrate two different approaches to this transition.

ProDiT demonstrates more unified protein sequence and structure generation, while EVA demonstrates experimentally measured RNA design improvements.

The distinction is important: scientific AI should ultimately be evaluated by what can be synthesised, measured and reproduced, not just by computational benchmarks.

### **2. China Is Building a Competitive Scientific AI Ecosystem**

Shanghai Jiao Tong University's EVA is particularly interesting because it demonstrates progress in a specialised scientific domain where experimental validation matters.

China's AI-for-science ecosystem also includes major research activity in:

- Protein and RNA engineering.
- Drug discovery and molecular design.
- Materials science.
- Semiconductor materials.
- Virtual-cell modelling.
- Automated laboratories.

The competitive advantage may come from integrating AI models with large experimental datasets, research institutions and manufacturing capabilities.

For the US-China AI competition, scientific discovery is becoming another important strategic dimension.

### **3. The Real Opportunity Is Closing the AI-to-Experiment Loop**

The most interesting architecture for scientific AI is an iterative system:

## **Closed-loop AI scientific discovery**

**1. Scientific hypothesis**

Research questions, literature and experimental observations

**2. AI model and agent**

Reasoning, molecular generation and experiment planning

**3. Simulation and prediction**

Structure prediction, molecular dynamics and computational screening

**4. Automated laboratory**

Synthesis, testing, measurement and data collection

**5. Experimental validation**

Measured results, reproducibility and scientific evidence

Feed experimental results back into the model

This architecture has the potential to transform scientific research from a largely manual, sequential process into a continuously improving discovery system.

However, experimental reproducibility, data quality, biological safety and independent validation remain essential.

## **Key Takeaways**

| Research area             | Strategic development                             |
| ------------------------- | ------------------------------------------------- |
| Protein design            | Joint sequence and structure generation           |
| RNA engineering           | Experimentally validated generative RNA models    |
| Enzyme design             | Atomic-level generative molecular engineering     |
| Drug discovery            | AI-designed biological candidates                 |
| Scientific agents         | Models using specialised research tools           |
| Autonomous laboratories   | Integration of AI with experimental systems       |
| Scientific infrastructure | GPUs, experimental data and laboratory automation |

## **What to Watch**

1. **Protein design:** Independent validation of ProDiT and RFdiffusion3.
2. **RNA therapeutics:** Whether EVA's approach generalises to more complex therapeutic RNA applications.
3. **Virtual cells:** Progress in predicting cellular responses to genetic and drug interventions.
4. **AI drug discovery:** Translation of AI-designed molecules into preclinical and clinical candidates.
5. **Autonomous laboratories:** Whether AI agents can independently plan, execute and optimise experiments.
6. **US-China competition:** Whether China can turn its growing scientific AI research base into commercially successful biotechnology and materials discoveries.
7. **Singapore research ecosystem:** Opportunities for NUS, NTU, A*STAR and local biotechnology companies to integrate AI models with experimental infrastructure.

## **Strategic Conclusion**

AI for Science is evolving from an AI-assisted research tool into a new scientific infrastructure layer.

The most important breakthroughs will increasingly combine four capabilities:

- Scientific foundation models.
- Specialised reasoning agents.
- High-throughput experimental infrastructure.
- Reliable experimental feedback.

The long-term winners may not necessarily be the companies with the largest language models. They may be the organisations that control the best combination of scientific data, experimental capabilities, specialised models and validated discovery workflows.

For Singapore and Asia, this creates an opportunity to build differentiated AI-for-science capabilities in biotechnology, drug discovery, advanced materials and precision engineering.

---