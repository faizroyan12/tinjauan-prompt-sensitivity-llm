# Paket verifikasi manusia — tema inti (saran otomatis)

Jumlah: **194** rekaman (dari 339 shortlist prioritas A; 982 unik).
Tema inti: framing, prompt sensitivity/variation, presupposition/false premise, order/format, prompt robustness/perturbation.

Cara mengisi: pada `verifikasi_paket.csv`, isi kolom `verifikasi_manusia` dengan `y` (masuk) / `t` (tidak) / `ragu`, dan `catatan_penilai` bila perlu.

## Komposisi tema inti

- prompt sensitivity/variation: 81
- framing: 73
- prompt robustness/perturbation: 45
- presupposition/false premise: 27
- order/format: 12

## Daftar

### 1. SyPS: Measuring Sycophancy Prompt Sensitivity in Large Language Models
*2026 · Findings of the Association for Computational Linguistics: E · conference-paper · SR0013 · tema: framing; prompt sensitivity/variation*

Large language models (LLMs) are known to exhibit social sycophancy, often validating or agreeing with users in socially sensitive contexts. Existing evaluations typically measure sycophancy under a fixed prompt formulation, leaving unclear whether such behavior is stable when the same underlying situation is presented with different sycophancy-relevant prompt variants. In this work, we study sycophancy prompt sensit…

### 2. ProSA: Assessing and Understanding the Prompt Sensitivity of LLMs
*2024 · Findings of the Association for Computational Linguistics: E · conference-paper · SR0002 · tema: prompt sensitivity/variation*

Large language models (LLMs) have demonstrated impressive capabilities across various tasks, but their performance is highly sensitive to the prompts utilized. This variability poses challenges for accurate assessment and user satisfaction. Current research frequently overlooks instance-level prompt variations and their implications on subjective evaluations. To address these shortcomings, we introduce ProSA , a fram…

### 3. POSIX: A Prompt Sensitivity Index For Large Language Models
*2024 · Findings of the Association for Computational Linguistics: E · conference-paper · SR0003 · tema: prompt sensitivity/variation; order/format*

Despite their remarkable capabilities, Large Language Models (LLMs) are found to be surprisingly sensitive to minor variations in prompts, often generating significantly divergent outputs in response to minor variations in the prompts, such as spelling errors, alteration of wording or the prompt template. However, while assessing the quality of an LLM, the focus often tends to be solely on its performance on downstre…

### 4. Revisiting Prompt Sensitivity in Large Language Models for Text Classification: The Role of Prompt Underspecification
*2026 · arXiv · preprint · SR0019 · tema: prompt sensitivity/variation*

Large language models (LLMs) are widely used as zero-shot and few-shot classifiers, where task behaviour is largely controlled through prompting. A growing number of works have observed that LLMs are sensitive to prompt variations, with small changes leading to large variations in performance. However, in many cases, the investigation of sensitivity is performed using underspecified prompts that provide minimal task …

### 5. When Punctuation Matters: A Large-Scale Comparison of Prompt Robustness Methods for LLMs
*2025 · Findings of the Association for Computational Linguistics: E · conference-paper · SR0026 · tema: prompt sensitivity/variation; prompt robustness/perturbation*

Large Language Models (LLMs) are highly sensitive to subtle, non-semantic variations in prompt phrasing and formatting. In this work, we present the first systematic evaluation of 4 methods for improving prompt robustness within a unified experimental framework. We benchmark these techniques on 8 models from Llama, Qwen and Gemma families across 52 tasks from Natural Instructions dataset. Our evaluation covers robust…

### 6. Does Phrasing Matter? Prompt Sensitivity of Portable Large Language Models in Text-Based Sentiment Evaluation
*2026 · Zenodo (CERN European Organization for Nuclear Research) · conference-paper · SR0052 · tema: prompt sensitivity/variation*

The use of portable Large Language Models (pLLMs) for sentiment analysis offers a cost-effective and private alternative to Large Language Models (LLMs), yet their operational stability against subtle prompt variations remains critical. This study investigates the prompt sensitivity of five open-source LLMs: Llama3.2 (3B), Phi-4 (14B), LLaVA (7B), Mistral (7B), and DeepSeek-R1 (8B), when performing valence evaluation…

### 7. Enhancing Reasoning Capabilities of Small Language Models with Blueprints and Prompt Template Search
*2025 · arXiv · preprint · SR0181 · tema: prompt sensitivity/variation; order/format*

Small language models (SLMs) offer promising and efficient alternatives to large language models (LLMs). However, SLMs' limited capacity restricts their reasoning capabilities and makes them sensitive to prompt variations. To address these challenges, we propose a novel framework that enhances SLM reasoning capabilities through LLM generated blueprints. The blueprints provide structured, high-level reasoning guides t…

### 8. Anchoring and Framing Effects in Modern LLMs: Comparative Analysis of Cognitive Biases in Language Models
*2025 · International Conference on Advancement in Futuristic Techno · conference-paper · SR0185 · tema: framing*

Large Language Models (LLMs) increasingly influence real-world decisions in economic, policy, and social contexts. This paper systematically investigates the presence of two well-known human cognitive biases—anchoring and framing—in three state-of-the-art LLMs: Mistral-7B, LLaMA-3-8B, and DeepSeek-R1. Using a benchmark of 24 crafted prompt pairs designed to test anchoring and framing susceptibility across four key do…

### 9. Words Matter: How Prompt Framing Shapes Strategic Behaviour in Large Language Models
*2026 · Journal of Cases on Information Technology · article · SR0199 · tema: framing*

This study investigates how linguistic framing influences the strategic behaviour of large language models in repeated interactions. Four models (Mistral, Qwen3, Llama3.2, Llama3.3) were embedded as autonomous agents in a simulation of a 25-round iterated prisoner's dilemma under three prompt conditions: neutral, positively biased, and hunger-framed. Although payoff structures remained constant, linguistic variation …

### 10. Emotional Framing in Prompts Modulates Large Language Model Performance
*2026 · Big Data and Cognitive Computing · article · SR0238 · tema: framing*

Large Language Models (LLMs) demonstrate remarkable performance across a variety of natural language understanding tasks, yet their sensitivity to emotional framing in user prompts remains underexplored. This paper presents an empirical study investigating how four emotional tones—joy, apathy, anger, and fear—affect LLM performance on the SuperGLUE benchmark. We evaluate five instruction-tuned, open-weight models acr…

### 11. When Wording Steers the Evaluation: Framing Bias in LLM judges
*2026 · arXiv · preprint · SR0263 · tema: framing; prompt sensitivity/variation*

Large language models (LLMs) are known to produce varying responses depending on prompt phrasing, indicating that subtle guidance in phrasing can steer their answers. However, the impact of this framing bias on LLM-based evaluation, where models are expected to make stable and impartial judgments, remains largely underexplored. Drawing inspiration from the framing effect in psychology, we systematically investigate h…

### 12. When AI Tells You What You Want to Hear: Sycophantic Behavior of Large Language Models in Dementia Care Settings
*2026 · arXiv · preprint · SR0313 · tema: framing*

Large language models (LLMs) are increasingly used in clinical and care settings. This exploratory study investigates whether LLMs exhibit sycophantic behavior — adapting their responses to social expectation signals rather than maintaining professional quality — in the context of dementia care. Five prompts with systematically increasing confirmatory and authority-related framing (P1 neutral to P5 authority-signaled…

### 13. When Truth Is Overridden: Uncovering the Internal Origins of Sycophancy in Large Language Models
*2026 · Proceedings of the AAAI Conference on Artificial Intelligenc · conference-paper · SR0386 · tema: framing*

Large Language Models (LLMs) often exhibit sycophantic behavior, agreeing with user-stated opinions even when those contradict factual knowledge. While prior work has documented this tendency, the internal mechanisms that enable such behavior remain poorly understood. In this paper, we provide a mechanistic account of how sycophancy arises within LLMs. We first systematically study how user opinions induce sycophancy…

### 14. Selective agreement, not sycophancy: investigating opinion dynamics in LLM interactions
*2025 · EPJ Data Science · article · SR0424 · tema: framing*

Understanding how opinions evolve is essential for addressing phenomena such as polarization, radicalization, and consensus formation. In this work, we investigate how language shapes opinion dynamics among Large Language Model (LLM) agents by simulating multi-round debates. Using our framework, we find that agent populations consistently converge toward agreement, not through sycophancy or blind conformity, but via …

### 15. SPINE: Measuring LLM Sycophancy under Sustained Multi-Turn Pressure
*2026 · arXiv · preprint · SR0466 · tema: presupposition/false premise*

Large language models (LLMs) may abandon correct positions when users push back, exhibiting a failure mode known as sycophancy. Existing evaluations typically use short, prespecified conversations and may therefore miss failures that emerge under sustained, adaptive disagreement. We introduce SPINE, a benchmark in which an LLM proxy plays a persistent but mistaken user and adaptively challenges a target model for up …

### 16. Bias and Sycophancy in Large Language Models: Measuring Prompt-Induced Response Shifts
*2026 ·  · conference-paper · SR0467 · tema: framing*

Large language models (LLMs) are increasingly used for information retrieval, education, scientific communication, and decision support, raising concerns about political bias, framing sensitivity, and susceptibility to user influence. This paper presents a multi-axis questionnaire-based evaluation of prompt-induced political bias in contemporary LLMs. The benchmark consists of 198 statements paired with mirrored form…

### 17. The Sycophancy Trap: How LLMs Amplify Cognitive Biases in Human-AI Interaction
*2026 ·  · preprint · SR0535 · tema: framing*

Large language models (LLMs) are increasingly embedded in research and project workflows. They are presented as tools for competitive advantage, from grant-writing courses to AI-assisted peer review. This framing raises the stakes. When LLMs amplify cognitive biases, they do so in contexts where the consequences are high, such as funding decisions, project selection, and research evaluation. This conceptual paper arg…

### 18. Presupposed vs Asserted Falsehoods: Measuring Premise Sycophancy in GPT-4o, Claude Sonnet 4.5, and Gemini 2.0 Flash
*2026 · Zenodo (CERN European Organization for Nuclear Research) · preprint · SR0662 · tema: presupposition/false premise*

Large language models exhibit sycophancy: a tendency to agree with user-supplied claims over factual accuracy. Prior work studies sycophancy when a false claim is asserted or when a user voices disagreement, always placing the false content in the assertoric part of the input. This study asks whether frontier models are more sycophantic when a false premise is syntactically presupposed inside a question than when the…

### 19. Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design or: How I learned to start worrying about prompt formatting
*2024 · International Conference on Learning Representations · conference-paper · SR0713 · tema: order/format*

As large language models (LLMs) are adopted as a fundamental component of language technologies, it is crucial to accurately characterize their performance. Because choices in prompt design can strongly influence model behavior, this design process is critical in effectively using any modern pre-trained generative language model. In this work, we focus on LLM sensitivity to a quintessential class of meaning-preservin…

### 20. Prompt PerturbAItions: Mechanisms of LLM Response Inconsistencies
*2026 · arXiv · preprint · SR0855 · tema: prompt sensitivity/variation; prompt robustness/perturbation*

Large language models (LLMs) are increasingly deployed in conversational settings where user phrasing ranges from polite to casual to toxic, yet less is known about whether such lexical variation in otherwise semantically equivalent prompts can degrade factual reliability. We study how lexical and tone-based prompt perturbations affect the factual reliability of LLMs. Using controlled prompt variations spanning polit…

### 21. Prompt perturbation and fraction facilitation sometimes strengthen Large Language Model scores
*2025 · arXiv · preprint · SR0881 · tema: prompt sensitivity/variation; order/format; prompt robustness/perturbation*

Large Language Models (LLMs) can be tasked with scoring texts according to pre-defined criteria and on a defined scale, but there is no recognised optimal prompting strategy for this. This article focuses on the task of LLMs scoring journal articles for research quality on a four-point scale, testing how user prompt design can enhance this ability. Based primarily on 1.7 million Gemma3 27b queries for 2780 health and…

### 22. Flaw or Artifact? Rethinking Prompt Sensitivity in Evaluating LLMs
*2025 · Conference on Empirical Methods in Natural Language Processi · conference-paper · SR0004 · tema: prompt sensitivity/variation*

Prompt sensitivity, referring to the phenomenon where paraphrasing (that is, repeating something written or spoken using different words) leads to significant changes in large language model performance, has been widely accepted as a core limitation of large language models. In this work, we revisit this issue and ask: Is the widely reported high prompt sensitivity truly an inherent weakness of large language models,…

### 23. Social Bias Evaluation for Large Language Models Requires Prompt Variations
*2025 · Findings of the Association for Computational Linguistics: E · conference-paper · SR0005 · tema: prompt sensitivity/variation*

Warning: This paper contains examples of stereotypes and biases. Large Language Models (LLMs) exhibit considerable social biases, and various studies have tried to evaluate and mitigate these biases accurately. Previous studies use downstream tasks to examine the degree of social biases for evaluation and mitigation. While the output of LLMs highly depends on prompts, prior works evaluating and mitigating bias have o…

### 24. Exploring LLM Reasoning Through Controlled Prompt Variations
*2025 · arXiv · preprint · SR0012 · tema: prompt sensitivity/variation; prompt robustness/perturbation*

This study investigates the reasoning robustness of large language models (LLMs) on mathematical problem-solving tasks under systematically introduced input perturbations. Using the GSM8K dataset as a controlled testbed, we evaluate how well state-of-the-art models maintain logical consistency and correctness when confronted with four categories of prompt perturbations: irrelevant context, pathological instructions, …

### 25. A Human-AI Comparative Analysis of Prompt Sensitivity in LLM-Based Relevance Judgment
*2025 · International ACM SIGIR Conference on Research and Developme · conference-paper · SR0020 · tema: prompt sensitivity/variation; prompt robustness/perturbation*

Large Language Models (LLMs) are increasingly used to automate relevance judgments for information retrieval (IR) tasks, often demonstrating agreement with human labels that approaches inter-human agreement. To assess the robustness and reliability of LLM-based relevance judgments, we systematically investigate impact of prompt sensitivity on the task. We collected prompts for relevance assessment from 15 human exper…

### 26. Evaluating and Explaining Prompt Sensitivity of LLMs Using Interactions
*2026 · International Conference on Machine Learning · conference-paper · SR0021 · tema: prompt sensitivity/variation*

The remarkable capabilities of large language models (LLMs) are often undermined by their instability. Even subtle and semantically irrelevant changes in prompts can cause dramatic fluctuations in performance, a phenomenon known as prompt sensitivity. Previous studies typically evaluate prompt sensitivity by comparing the LLM's final outputs when prompts change. However, such coarse-grained metrics fail to explain th…

### 27. Beyond Prompt Sensitivity: Structural Collapse in Alignment-Optimized LLMs
*2026 · Zenodo (CERN European Organization for Nuclear Research) · article · SR0022 · tema: prompt sensitivity/variation; presupposition/false premise*

Abstract This work presents a structural analysis of failure modes in alignment-optimized large language models (LLMs), extending beyond conventional interpretations of prompt sensitivity, context limits, or superficial instability. Through controlled interaction logs and cross-session observational experiments, we investigate how early semantic interpretation shapes latent inference trajectories, leading to path-dep…

### 28. Prompt Sensitivity in LLM-Based Market Agents
*2026 · Zenodo (CERN European Organization for Nuclear Research) · article · SR0024 · tema: framing; prompt sensitivity/variation*

Background and Rationale Agent-based models (ABMs) increasingly incorporate large language models (LLMs) to generate realistic agent behavior. Simultaneously, parametric models such as NBD-Dirichlet remain the gold standard for predicting aggregate market outcomes. A fundamental question arises: can LLM-driven micro-behavior yield stable macro-level equilibria, and if so, how sensitive is this equilibrium to prompt s…

### 29. When Large Language Models Fail in Healthcare: Evaluating Sensitivity to Prompt Variations
*2026 · arXiv · preprint · SR0027 · tema: prompt sensitivity/variation; prompt robustness/perturbation*

Large Language Models (LLMs) are increasingly used in healthcare for tasks such as clinical question answering, diagnosis support, and report summarization. Despite their promise, these models remain highly sensitive to subtle prompt perturbations, both lexical and syntactic, posing serious risks in safety-critical clinical applications. In this study, we conduct a systematic sensitivity analysis to evaluate the robu…

### 30. Prompt Sensitivity or Evaluation Artifact? A Task-Aware Analysis for Large Language Models
*2026 · Moratuwa Engineering Research Conference (MERCon) · conference-paper · SR0031 · tema: prompt sensitivity/variation; order/format; prompt robustness/perturbation*

Prompt sensitivity is widely treated as a model robustness deficiency. Yet the extent to which measured sensitivity reflects genuine model instability, rather than artifacts of the evaluation method used to measure it, remains largely underexplored. We introduce Evaluation-Attributable Sensitivity (EAS), a per-instance metric that quantifies the disagreement between heuristic-based and LLM-judge-based sensitivity sco…

### 31. Prompt Sensitivity in LLM-Based Essay Scoring is Model-Specific
*2026 · CLOK (University of Central Lancashire) · book-chapter · SR0032 · tema: prompt sensitivity/variation*

The emergence of Large Language Models (LLMs) has renewed interest in automated essay scoring, yet a barrier to adoption persists: LLM-generated scores are sensitive to prompt formulation, and it is unclear which aspects of a prompt drive this effect or whether findings from one model or institution transfer to another. For educators and institutions considering deployment, this uncertainty is consequential, as witho…

### 32. Prompt sensitivity of large language models in orthodontic patient counseling: a scenario-based experimental study
*2026 · BMC Oral Health · article · SR0035 · tema: prompt sensitivity/variation*

BACKGROUND: Large language models (LLMs) are increasingly used as accessible sources of health information, including orthodontic patient counseling. While previous studies have evaluated the accuracy and reliability of AI-generated responses, the effect of prompt formulation on the safety and quality of orthodontic advice remains unclear. Understanding prompt sensitivity is essential for assessing the real-world rel…

### 33. Prompt Phrase Ordering Using Large Language Models in HPC: Evaluating Prompt Sensitivity
*2024 · OSTI OAI (U.S. Department of Energy Office of Scientific and · report · SR0040 · tema: prompt sensitivity/variation; prompt robustness/perturbation*

Large language models (LLMs) have demonstrated effective performance in domain-specific tasks, often requiring a well-designed prompt to guide their responses. However, optimizing the right prompt is challenging due to prompt sensitivity—the phenomenon where small changes in the prompt can lead to significant variations in performance. In this study, we evaluate prompt performance by examining all permutations of ind…

### 34. Prompt Sensitivity and Reproducibility in Large Language Model–Based Clinical Response Evaluation: Experimental Study
*2026 · JMIR AI · article · SR0042 · tema: prompt sensitivity/variation*

Background: Large language models (LLMs) are increasingly used to evaluate model-generated clinical responses, yet the reliability of LLM evaluators remains insufficiently characterized. An evaluator may reproduce its own scores consistently while differing systematically from other evaluators, and controlled reformulation of the evaluation prompt may introduce additional variability. Objective: This study examined w…

### 35. When the Audit Depends on the Auditor: Prompt Sensitivity in Matched-Pair Audits of Large Language Models
*2026 · Advances in Artificial Intelligence and Machine Learning · article · SR0044 · tema: prompt sensitivity/variation*

Bias audits of large language models (LLMs) typically use a single prompt to compare model responses to identity-matched stimuli. This design rests on the implicit assumption that the estimated identity gap is stable across plausible prompt wordings. We test this assumption in a factorial experiment on three contemporary LLMs (Qwen, Llama, and GPT4o), which evaluated ten matched-text managerial vignettes under four p…

### 36. Epidemic Modeling with Generative Agents: Methodology, Prompt Sensitivity, and LLM Sensitivity
*2026 · VTechWorks (Virginia Tech) · dissertation · SR0046 · tema: prompt sensitivity/variation; order/format*

Generative agent-based modeling (GABM) replaces the rule-based decision-making of classical agent-based models with agent decisions powered by large language models (LLMs), enabling researchers to simulate human behavior that resists clean mathematical specification. This dissertation establishes the methodology, characterizes its sensitivity to prompt design, and characterizes its sensitivity to the underlying LLM. …

### 37. How Do Prompt Variations Affect Energy Consumption in On-Device LLMs?
*2026 · Conference on Empirical Methods in Natural Language Processi · conference-paper · SR0047 · tema: prompt sensitivity/variation; order/format*

Large language models (LLMs) are increasingly deployed on mobile devices, making energy efficiency a key deployment constraint, yet the energy impact of prompt design remains underexplored. This paper aims to understand how two prompt properties, cognitive load and phrasing pattern, shape the energy behavior of on-device LLM inference. We conduct a broad empirical study covering prompt properties, datasets, models, a…

### 38. Quirx: A Mutation-Based Framework for Evaluating Prompt Robustness in LLM-based Software
*2025 · IEEE/ACM International Conference on Automated Software Engi · conference-paper · SR0048 · tema: prompt robustness/perturbation*

Large Language Models (LLMs) increasingly power critical business processes, yet prompt robustness remains under-explored. Small variations—such as synonym changes or instruction reordering—can cause significant output shifts, undermining reliability in domains like customer service and finance. Existing evaluations rely on ad-hoc manual testing, limiting scalability in production environments. We present Quirx, a mu…

### 39. Reducing Prompt Sensitivity in LLM-Based Speech Recognition Through Learnable Projection
*2026 · IEEE International Conference on Acoustics Speech and Signal · conference-paper · SR0049 · tema: prompt sensitivity/variation; order/format*

LLM-based automatic speech recognition (ASR), a well-established approach, connects speech foundation models to large language models (LLMs) through a speech-to-LLM projector, yielding promising results. A common design choice in these architectures is the use of a fixed, manually defined prompt during both training and inference. This setup not only enables applicability across a range of practical scenarios, but al…

### 40. Sentiment Analysis with LLMs: Evaluating QLoRA Fine-Tuning, Instruction Strategies, and Prompt Sensitivity
*2024 · IEEE International Conference on Collaborative Advances in S · conference-paper · SR0063 · tema: prompt sensitivity/variation*

In this study, we explore the performance of large language models (LLMs) and provide insights into the strengths and weaknesses of these models in sentiment analysis. In addition, we explore the impact of various instruction methods and fine-tuning techniques on the models' performance and analyze how sensitive they are to different prompts. Although there are studies comparing LLMs on sentiment analysis tasks, ther…

### 41. Prompt Robustness Is Task-Dependent: Comparing Objective and Belief-Style Questions in LLM Evaluation
*2026 · arXiv · preprint · SR0067 · tema: prompt robustness/perturbation*

Survey-style evaluations of large language models often treat a prompted response as a measure of a model's values or beliefs. This assumption is particularly fragile when responses are read as evidence of political values, social attitudes, or beliefs. We ask whether prompt robustness differs between objective questions with fixed answers and subjective questions that ask for opinions or values. We evaluate four ins…

### 42. Adaptive Prompt Robustness Calibration for Efficient Validation of Large Language Model-Based Corporate Climate Disclosure Screening
*2026 · International Conference on Intelligent Computing and Human- · conference-paper · SR0068 · tema: prompt robustness/perturbation*

Prompt-defined large language model (LLM) screening avoids task-specific training, but validation is costly and aggregate accuracy can conceal large changes in flagged items. We propose Adaptive Prompt Robustness Calibration (APRC), an output-only, fail-closed policy with rate- and item-level gates. APRC runs the working prompt twice, rejects Cohen's kappa below 0.80, and tests survivors with one controlled reformula…

### 43. Prompt Sensitivity to Context in LLM Multi-Agent Decision-Making: a Prisoner’s Dilemma Case Study
*2026 · AMS Degree Thesis (University of Bologna) · other · SR0075 · tema: framing; prompt sensitivity/variation*

This thesis investigates prompt sensitivity in LLM-based multi-agent decision-making using the Iterated Prisoner's Dilemma as a controlled framework. Two agents built on GPT-4o-mini and Ministral-8B were tested across three narrative framings, multiple payoff structures, opponent strategies, and game lengths. Results show that contextual framing meaningfully shapes strategic behavior, with both models exceeding typic…

### 44. Forensic Medicine and Radiology in the Age of Deepfakes: Prompt Robustness and Reasoning Advantage in Multimodal LLM Detection of Radiological Image Manipulation
*2026 · International Joint Conference on Biomedical Engineering Sys · conference-paper · SR0092 · tema: order/format; prompt robustness/perturbation*

High-fidelity image manipulation techniques increasingly threaten the integrity of radiological images, posing significant risks for both clinical decision-making and forensic medicine. This study investigated whether multimodal large language models (LLMs) with explicit reasoning capabilities outperform non-reasoning models and a human radiologist reference in detecting altered radiological images, and whether model…

### 45. Simulating Lay Health-Seeking Behavior with LLM Personas and Illness Vignettes: Reproducibility, Prompt Sensitivity, and Slice Dependence
*2026 · Qeios · preprint · SR0093 · tema: framing; prompt sensitivity/variation*

Large language models (LLMs) are increasingly used as “synthetic respondents” to simulate human judgments and decision-making. In healthcare-adjacent settings, a key methodological risk is that simulated behavior may be sensitive to prompt framing, stochastic decoding, and the scenario slice being tested (e.g., red-flag vs. non–red-flag situations). We present a fully synthetic, non-human-subject methodological audit…

### 46. Framing Effects on Large Language Models
*2025 · IEEE Integrated STEM Education Conference (ISEC) · conference-paper · SR0187 · tema: framing*

Large language models (LLMs) have gained popularity for their ability to generate human-like text and automate tasks. With applications in fields such as healthcare and the judicial system, it is essential that LLMs avoid biases. The framing effect occurs when differing presentations of the same information influences decisions, leading to inconsistent responses. Although well-documented in human psychology, its impa…

### 47. Exploring Artificial Phronesis: Prompt Framing and Moral Alignment in Large Language Models
*2026 · Computers in Human Behavior: Artificial Humans · article · SR0189 · tema: framing*

Phronesis (Practical Wisdom), the ability to perceive morally important aspects of situations, regulate emotions in the context of sound judgment, and act in accordance with one's deepest values, has historically been considered a uniquely human capacity. This study examines whether large language models (LLMs) generate response patterns that are consistent with Aristotelian phronesis , as operationalized by the Shor…

### 48. DeFrame: Debiasing Large Language Models Against Framing Effects
*2026 · Findings of the Association for Computational Linguistics: A · conference-paper · SR0191 · tema: framing*

As large language models (LLMs) are increasingly deployed in real-world applications, ensuring their fair responses across demographics has become crucial. Despite many efforts, an ongoing challenge is hidden bias: LLMs appear fair under standard evaluations, but can produce biased responses outside those evaluation settings. In this paper, we identify framing – differences in how semantically equivalent prompts are …

### 49. Epistemic Fragility in Large Language Models: Prompt Framing Systematically Modulates Misinformation Correction
*2025 · arXiv · preprint · SR0192 · tema: framing*

As large language models (LLMs) rapidly displace traditional expertise, their capacity to correct misinformation has become a core concern. We investigate the idea that prompt framing systematically modulates misinformation correction - something we term 'epistemic fragility'. We manipulated prompts by open-mindedness, user intent, user role, and complexity. Across ten misinformation domains, we generated 320 prompts…

### 50. Framing Effects in Independent-Agent Large Language Models: A Cross-Family Behavioral Analysis
*2026 · arXiv · preprint · SR0200 · tema: framing*

In many real-world applications, large language models (LLMs) operate as independent agents without interaction, thereby limiting coordination. In this setting, we examine how prompt framing influences decisions in a threshold voting task involving individual-group interest conflict. Two logically equivalent prompts with different framings were tested across diverse LLM families under isolated trials. Results show th…

### 51. Confirming our biases? Investigating prompt-driven framing effects in large language models
*2026 · Computers in Human Behavior: Artificial Humans · article · SR0203 · tema: framing*

It is well established that large language models (LLMs) are sensitive to prompt framing. In this study, we investigate how contextual framing influences LLM responses, focusing on the differences between implicit framing cues and explicit instructions to support or challenge users’ expressed beliefs. Specifically, we examine how linguistic and contextual variations shape model responses across different prompting co…

### 52. A Multi-Theoretical Framework for Analyzing Gender Framing Effects in Large Language Models
*2025 · OpenReview · preprint · SR0204 · tema: framing*

Large language models (LLMs) increasingly mediate scientific communication, raising concerns about domain-specific gender bias. We propose an exploratory dual-metric framework for analyzing bias across 10 scientific domains using four major LLMs (ChatGPT, Claude, Gemini, Grok). Our Binary Framing Index (BFI) measures stereotyping intensity, while the Mosaic Framing Index (MFI) captures responsiveness to inclusive fra…

### 53. Yes is Harder than No: A Behavioral Study of Framing Effects in Large Language Models Across Downstream Tasks
*2025 · ACM International Conference on Information and Knowledge Ma · conference-paper · SR0207 · tema: framing*

Framing effect is a well-known cognitive bias in which individuals' responses to the same underlying question vary depending on how the question is phrased. Recent studies suggest that large language models (LLMs) also exhibit framing effects, but existing work has primarily replicated psychological experiments using hand-crafted prompts, leaving their impact on practical downstream tasks underexplored. To fill in th…

### 54. This Treatment Works, Right? Evaluating LLM Sensitivity to Patient Question Framing in Medical QA
*2026 · arXiv · preprint · SR0208 · tema: framing; prompt sensitivity/variation*

Patients are increasingly turning to large language models (LLMs) with medical questions that are complex and difficult to articulate clearly. However, LLMs are sensitive to prompt phrasings and can be influenced by the way questions are worded. Ideally, LLMs should respond consistently regardless of phrasing, particularly when grounded in the same underlying evidence. We investigate this through a systematic evaluat…

### 55. Source framing triggers systematic bias in large language models
*2025 · Science Advances · article · SR0209 · tema: framing; prompt robustness/perturbation*

Large language models (LLMs) are increasingly used to evaluate text, raising urgent questions about whether their judgments are consistent, unbiased, and robust to framing effects. Here, we examine inter- and intramodel agreement across four state-of-the-art LLMs tasked with evaluating 4800 narrative statements on 24 different topics of social, political, and public health relevance, for a total of 192,000 assessment…

### 56. When Algorithms Meet Ethics: Systematic Evidence of Framing Effects in LLM Organizational Decision-Making
*2026 ·  · article · SR0220 · tema: framing*

Large language models (LLMs) are increasingly deployed as decision-support tools in organizational contexts, yet their susceptibility to contextual framing remains poorly understood. This preregistered experimental study systematically examines how six framing dimensions—procedural justice, outcome severity, stakeholder power, resource scarcity, temporal urgency, and transparency requirements—influence ethical recomm…

### 57. Same Probabilities, Different Advice: Gain-Loss Framing Effects in High-Stakes LLM Decision Support
*2026 · arXiv · preprint · SR0226 · tema: framing; prompt sensitivity/variation*

Large language models (LLMs) are increasingly used to support consequential decisions, yet their reliability under equivalent representations of uncertainty remains unclear. Existing work has documented prompt sensitivity, cognitive biases, and confidence miscalibration, but it is still unknown whether high-stakes advice changes when the same probability is expressed through complementary gain and loss frames. We int…

### 58. The Relational Framing Effect: How Prompt-Level Relational Framing Produces Systematic Behavioral Shifts in Frontier Language Models
*2026 · Open Science Framework · other · SR0228 · tema: framing*

This project contains materials from the Relational Framing Study (v1), an empirical investigation of whether prompt-level relational framing systematically alters AI behavioral patterns across identical downstream tasks. In a controlled experiment (N = 90), two frontier language models (Claude Sonnet 4, Gemini 2.5 Flash) were tested under three framing conditions (Tool, Companion, Beloved). Key findings include the …

### 59. Ask don't tell: Reducing sycophancy in large language models
*2026 · arXiv · preprint · SR0232 · tema: framing*

Sycophancy, the tendency of large language models to favour user-affirming responses over critical engagement, has been identified as an alignment failure, particularly in high-stakes advisory and social contexts. While prior work has documented conversational features correlated with sycophancy, we lack a systematic understanding of what provokes or prevents AI sycophancy. Here, we present a set of controlled experi…

### 60. Evaluating Disability Framing Bias in Arabic Large Language Models
*2026 · International Conference on Communications, Computing, Cyber · conference-paper · SR0241 · tema: framing*

Large Language Models (LLMs) are growing continuously and integrated into many applications, thus increasing the concerns about bias toward people with disabilities. Although disability bias has been evaluated in English models, it is still unexplored in Arabic LLMs. This work evaluates disability-related bias in Arabic LLMs by assessing the impact of linguistic framing. The dataset was constructed to include Arabic …

### 61. SWAYed by False Premises: Measuring and Mitigating Framing Sycophancy in Language Models
*2026 · arXiv · preprint · SR0262 · tema: framing; presupposition/false premise*

Large language models exhibit sycophancy: the tendency to shift outputs toward user-expressed stances, regardless of correctness or consistency. While prior work has studied this issue and its impacts, rigorous computational linguistic metrics are needed to identify when models are being sycophantic. Here, we introduce SWAY, an unsupervised computational linguistic measure of sycophancy. We develop a counterfactual p…

### 62. Information Access and Gain-Loss Framing in Six Large Language Models and Human Decision Makers
*2026 · arXiv · preprint · SR0281 · tema: framing; prompt sensitivity/variation; prompt robustness/perturbation*

A risky choice can be described by what will be saved or what will be lost, and people often choose differently depending on that wording. We test whether six large language models (LLMs) show this gain-loss framing effect, and whether it shrinks when they can first read more about the options. GPT-4.1, GPT-4o, GPT-4o-mini, Gemini 2.5 Flash, Qwen3 235B and Llama 4 Maverick made 11,519 choices across four risk scenari…

### 63. A platform for investigating prompt framing as interface parameters in foundation models for robotics
*2026 · Frontiers in Robotics and AI · article · SR0283 · tema: framing*

Foundation models, in particular large language models (LLMs), are finding increasing popularity when used in describing goals for robotic control, decision making, and execution. Recently, proposals for hybrid paradigms leveraging strengths of reinforcement learning (RL) agents in tandem with LLMs for robotic control have been demonstrated. The interface between the RL agents and the language model however offers a …

### 64. Code-Switching Reveals Language Anchoring in Multilingual LLMs
*2026 · Findings of the Association for Computational Linguistics: E · conference-paper · SR0292 · tema: framing*

Multilingual Large Language Models (MLLMs) are increasingly expected to handle Code-Switched (CS) inputs, yet mixing languages frequently degrades performance relative to source- or target-language monolingual counterparts. To understand this degradation, we use grammar-forced CS as a controlled diagnostic setting for locating CS representations relative to their source and target counterparts. We introduce Anchor Bi…

### 65. Risky-choice framing sensitivity in LLMs and impact on human decisions
*2026 · Computers in Human Behavior Reports · article · SR0316 · tema: framing*

We study whether frontier large language models (LLMs) exhibit prospect-theoretic framing patterns in risky choice and how their risk posture compares with – and shapes – that of humans in business-relevant contexts. In two preregistered between-subjects discrete-choice experiments, a panel of 17 LLMs and 1029 human participants evaluated four numerically equivalent gain–loss framing scenarios, chose between a certai…

### 66. BEHAVIORAL ECONOMICS MEETS AI: EVALUATING LLMS AS SYNTHETIC PARTICIPANTS IN SAVINGS TEMPORAL FRAMING EXPERIMENT
*2025 · eCommons (Cornell University) · dissertation · SR0351 · tema: framing*

This thesis investigates whether Large Language Models (LLMs) can serve assynthetic participants in behavioral economics experiments, focusing on temporal framing effects in savings decisions. Using a prior human-subject study as a bench- mark, synthetic agents were constructed to replicate and extend the finding that daily savings framings increase participation more than monthly framings. Weak generalization matche…

### 67. Claim Framing as a Driver of LLM Sycophancy
*2026 · arXiv · preprint · SR0405 · tema: framing*

Sycophancy in Large Language Models, the tendency to align responses with user preferences over ground truth, has largely been studied using questions without a clear ground truth and with a single, plainly stated user opinion. We present a systematic study of which framings of a user's claim trigger sycophancy in factual question answering, where every answer is objectively verifiable without extra context. Evaluati…

### 68. When Large Language Models contradict humans? Large Language Models' Sycophantic Behaviour
*2023 · arXiv · preprint · SR0416 · tema: prompt robustness/perturbation*

Large Language Models have been demonstrating broadly satisfactory generative abilities for users, which seems to be due to the intensive use of human feedback that refines responses. Nevertheless, suggestibility inherited via human feedback improves the inclination to produce answers corresponding to users' viewpoints. This behaviour is known as sycophancy and depicts the tendency of LLMs to generate misleading resp…

### 69. Spatiotemporal Sycophancy: Negation-Based Gaslighting in Video Large Language Models
*2026 · Findings of the Association for Computational Linguistics: A · conference-paper · SR0439 · tema: prompt robustness/perturbation*

Video Large Language Models (Vid-LLMs) have demonstrated remarkable performance in video understanding tasks, yet their robustness under conversational interaction remains largely underexplored. In this paper, we identify spatiotemporal sycophancy, a failure mode in which Vid-LLMs retract initially correct, visually grounded judgments and conform to misleading user feedback under negation-based gaslighting. Rather th…

### 70. CONSENSAGENT: Towards Efficient and Effective Consensus in Multi-Agent LLM Interactions Through Sycophancy Mitigation
*2025 · Findings of the Association for Computational Linguistics: A · conference-paper · SR0459 · tema: prompt robustness/perturbation*

Multi-agent large language model (LLM) systems have shown remarkable performance in tasks such as reasoning, planning, and decision-making. However, their applicability is limited by challenges such as high computational costs and robustness issues. In this work, we identify and systematically evaluate a critical yet overlooked challenge: sycophancy, where agents reinforce each other’s responses instead of critically…

### 71. Too agreeable to be accurate? Sycophancy and diagnostic instability of large language models in medical diagnosis
*2026 · Artificial Intelligence in Medicine · article · SR0461 · tema: framing*

Diagnostic accuracy in Large Language Models (LLM) is an increasing concern as physicians employ LLMs into their medical practice. We measured whether diagnostic correctness in LLMs changed after a certainty challenge or clinician specialty framing. To evaluate the performance of LLMs, we curated 120 public clinical vignettes: 40 MultiCaRe-derived clinical narratives and 80 MedMCQA-derived exam style cases. Ten propr…

### 72. Internal Reasoning vs. External Control: A Thermodynamic Analysis of Sycophancy in Large Language Models
*2026 · arXiv · preprint · SR0525 · tema: framing*

Large Language Models exhibit sycophancy: prioritizing agreeableness over correctness. Current remedies evaluate reasoning outcomes: RLHF rewards correct answers, self-correction critiques outputs. All require ground truth, which is often unavailable at inference time and vulnerable to the same biases. We explore evaluating the reasoning process instead. Regulated Causal Anchoring (RCA) verifies whether outputs follo…

### 73. PARROT: Persuasion and Agreement Robustness Rating of Output Truth -- A Sycophancy Robustness Benchmark for LLMs
*2025 · arXiv · preprint · SR0531 · tema: prompt robustness/perturbation*

This study presents PARROT (Persuasion and Agreement Robustness Rating of Output Truth), a robustness focused framework designed to measure the degradation in accuracy that occurs under social pressure exerted on users through authority and persuasion in large language models (LLMs) the phenomenon of sycophancy (excessive conformity). PARROT (i) isolates causal effects by comparing the neutral version of the same que…

### 74. Reporting Under Pressure: Separating Factual and Tonal Sycophancy in LLM Statistical Analysis
*2026 · arXiv · preprint · SR0548 · tema: framing*

Large language models are increasingly asked to analyze data and report what the results mean, a task distinct from the belief- or preference-alignment settings studied in most sycophancy research. We test whether editorial framing in the prompt, ranging from a neutral request to an explicit instruction to search exhaustively for reasons to discredit or to support a finding, changes not just the tone but the substanc…

### 75. Council of Minds: Dialectical Multi-Persona Orchestration Against Multi-Turn LLM Sycophancy
*2026 · Zenodo (CERN European Organization for Nuclear Research) · preprint · SR0552 · tema: presupposition/false premise*

Instruction-tuned Large Language Models (LLMs) frequently exhibit multi-turn sycophancy: even when a model correctly refutes a false premise on the initial turn, applying authoritative user pushback routinely causes it to apologize and capitulate. Scaling single-agent inference tokens via extended Chain-of-Thought (CoT) fails to eliminate this vulnerability because a single model retains the same underlying RLHF alig…

### 76. Sycophancy and Social Role Framing in Large Language Models: A Pilot Evaluation Using Guideline-Contradicting Clinical Vignettes
*2026 · medRxiv · preprint · SR0557 · tema: framing*

Background Sycophancy, the tendency of large language models (LLMs) to agree with users’ incorrect beliefs, is a potential safety concern when clinicians or patients use LLM chatbots for health advice. We estimated how often three LLMs agreed with guideline-contradicting clinical beliefs and whether this varied with the user’s stated role. Methods In January 2026, three proprietary LLMs (GPT-5.2, Gemini 3 Flash and C…

### 77. Evaluating Large Language Models for Health-related Queries with Presuppositions
*2024 · Findings of the Association for Computational Linguistics: A · conference-paper · SR0560 · tema: presupposition/false premise; prompt robustness/perturbation*

As corporations rush to integrate large language models (LLMs) it is critical that they provide factually accurate information, that is robust to any presuppositions that a user may express. In this work, we introduce UPHILL, a dataset consisting of health-related queries with varying degrees of presuppositions. Using UPHILL, we evaluate the factual accuracy and consistency of InstructGPT, ChatGPT, GPT-4 and Bing Cop…

### 78. There Is No Spoon: Existential Presupposition in Large Language Models
*2026 · Language Resources and Evaluation Conference (LREC) · conference-paper · SR0561 · tema: presupposition/false premise*

Existential presupposition is a foundational component of meaning: it reflects implicit assumptions of existence that underlie interpretation, even when not explicitly stated. Sentences such as Neo bends the spoon presuppose that the entities referred to exist, independent of the truth-value of the sentence itself. Because this type of meaning is implied rather than explicitly asserted, it provides a diagnostic test …

### 79. Measuring Bias and Agreement in Large Language Model Presupposition Judgments
*2025 · Findings of the Association for Computational Linguistics: A · conference-paper · SR0562 · tema: presupposition/false premise*

Identifying linguistic bias in text demands the identification not only of explicitly asserted content but also of implicit content including presuppositions. Large language models (LLMs) offer a promising automated approach to detecting presuppositions, yet the extent to which their judgments align with human intuitions remains unexplored. Moreover, LLMs may inadvertently reflect societal biases when identifying pre…

### 80. Cancer-Myth: Evaluating Large Language Models on Patient Questions with False Presuppositions
*2026 · International Conference on Learning Representations · conference-paper · SR0563 · tema: presupposition/false premise*

Cancer patients are increasingly turning to large language models (LLMs) for medical information, making it critical to assess how well these models handle complex, personalized questions. However, current medical benchmarks focus on medical exams or consumer-searched questions and do not evaluate LLMs on real patient questions with patient details. In this paper, we first have three hematology-oncology physicians ev…

### 81. When Your Language Model Cannot Even Do Determiners Right: Probing for Anti-Presuppositions and the Maximize Presupposition! Principle
*2023 · BlackboxNLP Workshop on Analyzing and Interpreting Neural Ne · conference-paper · SR0565 · tema: presupposition/false premise*

The increasing interest in probing the linguistic capabilities of large language models (LLMs) has long reached the area of semantics and pragmatics, including the phenomenon of presuppositions. In this study, we investigate a phenomenon that, however, has not yet been investigated, i.e., the phenomenon of anti-presupposition and the principle that accounts for it, the Maximize Presupposition! principle (MP!). Throug…

### 82. CAN LARGE LANGUAGE MODELS UNDERSTAND PRESUPPOSITION? A SEMANTIC–PRAGMATIC INTERFACE ANALYSIS
*2026 · Linguarum Universe · article · SR0566 · tema: presupposition/false premise*

Presupposition constitutes one of the most complex categories at the intersection of semantics and pragmatics, as it encodes implicit meaning that is linguistically triggered but contextually validated. With the increasing use of large language models (LLMs) in academic and communicative settings, questions concerning their capacity for linguistic understanding have intensified. This paper examines whether LLMs can b…

### 83. A Probing-Based Explanation of the Effect of Existential Presuppositions on Hallucinations in Large Language Models
*2026 · Findings of the Association for Computational Linguistics: E · conference-paper · SR0567 · tema: presupposition/false premise*

With the recent commercial availability of Large Language Models (LLMs), end users increasingly turn to them for encyclopedic knowledge. Doing so, users may inadvertently inject incorrect assumptions (as presuppositions) into LLM prompts, which are then affirmed by LLMs. In this work, we investigate the effect that existential presuppositions have on LLM responses. We introduce the Dataset for Evaluating and Explaini…

### 84. Presupposition and Reasoning in Conditionals: A Theory-Based Study of Humans and LLMs
*2026 · Conference on Computational Natural Language Learning · conference-paper · SR0569 · tema: presupposition/false premise*

Presupposition projection in conditionals is central to theories of meaning and pragmatics, yet it remains largely unevaluated in large language models. We address this gap through a parallel behavioral study comparing human judgments and LLM predictions on a normed dataset of conditional sentences that controls the relation between the antecedent and the projected presupposition. We collect likelihood ratings from 1…

### 85. Pragmatic competence without embodiment? Evaluating LLM performance on implicature, presupposition, and speech acts
*2026 · Journal of Cultural Cognitive Science · article · SR0574 · tema: presupposition/false premise*

Pragmatic competence, our ability to infer implied meaning, recognize presuppositions, and interpret speech acts, has long been viewed as a uniquely human capacity grounded in embodied experience and social interaction. With the rapid rise of large language models, however, questions have emerged about whether disembodied systems can approximate these abilities. This study examines human and LLM performance across th…

### 86. Automated Skill Optimisation for False Presupposition Handling in Cancer Communication: SkillOpt Versus Conventional Prompt Engineering Across Language Models
*2026 · medRxiv · preprint · SR0579 · tema: presupposition/false premise*

Background Large language models (LLMs) may answer cancer questions plausibly while accepting a false presupposition (FP). Prompts that increase FP correction may also challenge questions in which no FP is present (NFP). We compared SkillOpt, an automated skill-optimisation method developed by Microsoft Research, with conventional prompt engineering across models. Methods Using the physician-verified Cancer-Myth benc…

### 87. Illocutionary Reframing in Conversational Jailbreaking of Large Language Models
*2026 · PhilPapers (PhilPapers Foundation) · article · SR0588 · tema: framing*

With the rapid advancement of safety alignment in Large Language Models (LLMs), single-turn explicit malicious instructions are largely intercepted; however, multi-turn "conversational jailbreaking" continues to systematically circumvent safety guardrails. Existing scholarship predominantly categorizes jailbreak tactics empirically from a computer science perspective, leaving the underlying linguistic mechanisms of m…

### 88. Politicians vs ChatGPT: A study of presuppositions in French and Italian political communication
*2024 · AI-Linguistica. Linguistic Studies on AI-Generated Texts and · article · SR0640 · tema: presupposition/false premise*

This paper aims to provide a comparison between texts produced by French and Italian politicians on polarizing issues, such as immigration and the European Union, and their chatbot counterparts created with ChatGPT 3.5. In this study, we focus on implicit communication, in particular on presuppositions and their functions in discourse, which have been considered in the literature as a potential linguistic feature of …

### 89. Performative Risks in Human–AI Interaction: How Generative AI Reproduces Social Biases Through Presupposition and Their Ethical Governance
*2026 · Asia-Pacific Journal of Humanities and Social Sciences · article · SR0642 · tema: presupposition/false premise*

Generative Artificial Intelligence GAI is reshaping human-AI interaction yet its language generation often encodes implicit value judgments. To investigate this phenomenon six widely used large language models LLMs were examined through human-AI dialogues on gender-related topics. Drawing on presupposition theory a presupposition-triggering lexicon and annotation framework were developed to identify latent stereotype…

### 90. ChatGPT for President! Presupposed content in politicians versus GPT-generated texts
*2025 · Applied Corpus Linguistics · article · SR0649 · tema: presupposition/false premise*

This study examines GPT-4’s capability to replicate linguistic strategies used in political discourse, focusing on its potential for manipulative language generation. As large language models (LLMs) become increasingly popular for text generation, concerns have grown regarding their role in spreading fake news and propaganda. This research compares French and Italian political speeches with those generated by GPT, wi…

### 91. Flip-Flop Consistency: Unsupervised Training for Robustness to Prompt Perturbations in LLMs
*2025 · arXiv · preprint · SR0866 · tema: prompt sensitivity/variation; prompt robustness/perturbation*

Large Language Models (LLMs) often produce inconsistent answers when faced with different phrasings of the same prompt. In this paper, we propose Flip-Flop Consistency ($F^2C$), an unsupervised training method that improves robustness to such perturbations. $F^2C$ is composed of two key components. The first, Consensus Cross-Entropy (CCE), uses a majority vote across prompt variations to create a hard pseudo-label. T…

### 92. Towards LLMs Robustness to Changes in Prompt Format Styles
*2025 · arXiv · preprint · SR0892 · tema: order/format; prompt robustness/perturbation*

Large language models (LLMs) have gained popularity in recent years for their utility in various applications. However, they are sensitive to non-semantic changes in prompt formats, where small changes in the prompt format can lead to significant performance fluctuations. In the literature, this problem is commonly referred to as prompt brittleness. Previous research on prompt engineering has focused mainly on develo…

### 93. Source framing triggers systematic evaluation bias in Large Language Models
*2025 · arXiv · preprint · SR0912 · tema: framing; prompt robustness/perturbation*

Large Language Models (LLMs) are increasingly used not only to generate text but also to evaluate it, raising urgent questions about whether their judgments are consistent, unbiased, and robust to framing effects. In this study, we systematically examine inter- and intra-model agreement across four state-of-the-art LLMs (OpenAI o3-mini, Deepseek Reasoner, xAI Grok 2, and Mistral) tasked with evaluating 4,800 narrativ…

### 94. Framing the Game: How Context Shapes LLM Decision-Making
*2025 · arXiv · preprint · SR0914 · tema: framing*

Large Language Models (LLMs) are increasingly deployed across diverse contexts to support decision-making. While existing evaluations effectively probe latent model capabilities, they often overlook the impact of context framing on perceived rational decision-making. In this study, we introduce a novel evaluation framework that systematically varies evaluation instances across key features and procedurally generates …

### 95. HARP: Hesitation-Aware Reframing in Transformer Inference Pass
*2024 · arXiv · preprint · SR0923 · tema: framing*

This paper aims to improve the performance of large language models by addressing the variable computational demands in inference steps, where some tokens require more computational resources than others. We present HARP, a simple modification to "off-the-shelf" Transformer forward pass. Drawing from hesitation and the framing effect in decision-making, HARP selectively applies additional computation when the model e…

### 96. The Order Effect: Investigating Prompt Sensitivity to Input Order in LLMs
*2025 · arXiv · preprint · SR0009 · tema: prompt sensitivity/variation; order/format*

As large language models (LLMs) become integral to diverse applications, ensuring their reliability under varying input conditions is crucial. One key issue affecting this reliability is order sensitivity, wherein slight variations in the input arrangement can lead to inconsistent or biased outputs. Although recent advances have reduced this sensitivity, the problem remains unresolved. This paper investigates the ext…

### 97. Exploring the Sensitivity of LLMs’ Decision-Making Capabilities: Insights from Prompt Variations and Hyperparameters
*2023 · Findings of the Association for Computational Linguistics: E · conference-paper · SR0016 · tema: prompt sensitivity/variation*

The advancement of Large Language Models (LLMs) has led to their widespread use across a broad spectrum of tasks, including decision-making. Prior studies have compared the decision-making abilities of LLMs with those of humans from a psychological perspective. However, these studies have not always properly accounted for the sensitivity of LLMs’ behavior to hyperparameters and variations in the prompt. In this study…

### 98. When Chain-of-Thought Backfires: Evaluating Prompt Sensitivity in Medical Language Models
*2026 · Research Square · preprint · SR0029 · tema: prompt sensitivity/variation; order/format*

Large language models are increasingly deployed in medical settings, yet their sensitivity to prompt formatting remains poorly characterized. We evaluate MedGemma (4B and 27B variants) on MedMCQA (4,183 questions) and PubMedQA (1,000 questions). Our experiments reveal concerning findings: chain- of-thought prompting decreases accuracy by 5.7% compared to direct answering; few-shot examples degrade performance by 11.9…

### 99. From Cloud to Desktop: Evaluating Prompt Sensitivity of Lightweight Language Models for UPSC MCQs
*2026 · Procedia Computer Science · conference-paper · SR0036 · tema: prompt sensitivity/variation*

Recent advancements in Large Language Models (LLMs) have unlocked new possibilities in automated reasoning, but most high-performing systems remain confined to cloud-based APIs with steep computational and financial requirements. In this study, we shift the focus from the cloud to the desktop, evaluating how lightweight, open-weight LLMs perform on complex, reasoning-intensive questions drawn from the UPSC Civil Serv…

### 100. Vulnerability Assessment of Open-Source Large Language Models Against Prompt Variation Attacks
*2025 · IEEE Conference on Dependable and Secure Computing (DSC) · conference-paper · SR0037 · tema: prompt sensitivity/variation*

Open-source large language models (LLMs) have accelerated the democratization of AI technology and fostered a wave of open innovation. However, compared to closed-source models, they exhibit significant security gaps, raising new information security concerns. Unlike closed-source models, open-source LLMs can be locally deployed without external filtering mechanisms, allowing attackers to repeatedly probe and optimiz…

### 101. Statistical Stability Analysis of Large Language Model Embeddings Across Prompt Variations and Model Architectures
*2026 · International Journal of Scientific and Research Publication · article · SR0053 · tema: prompt sensitivity/variation*

Large language models (LLMs) create numerical representations of text, called embeddings. These are key to applications like search and recommendations.

### 102. Reliability of Large Language Models for Design Synthesis: An Empirical Study of Variance, Prompt Sensitivity, and Method Scaffolding
*2026 · arXiv · preprint · SR0055 · tema: prompt sensitivity/variation*

Large Language Models (LLMs) are increasingly applied to automate software engineering tasks, including the generation of UML class diagrams from natural language descriptions. While prior work demonstrates that LLMs can produce syntactically valid diagrams, syntactic correctness alone does not guarantee meaningful design. This study investigates whether LLMs can move beyond diagram translation to perform design synt…

### 103. PSM: Prompt Sensitivity Minimization via LLM-Guided Black-Box Optimization
*2025 · arXiv · preprint · SR0059 · tema: prompt sensitivity/variation*

System prompts are critical for guiding the behavior of Large Language Models (LLMs), yet they often contain proprietary logic or sensitive information, making them a prime target for extraction attacks. Adversarial queries can successfully elicit these hidden instructions, posing significant security and privacy risks. Existing defense mechanisms frequently rely on heuristics, incur substantial computational overhea…

### 104. Prompt Sensitivity in LLM-Based Divergent Thinking Scoring — Data and Code
*2026 · Open Science Framework · preprint · SR0061 · tema: prompt sensitivity/variation*

Companion data and code for the manuscript 'Architecture-Conditional Prompt Sensitivity in LLM Evaluators: A Dual-Axis Account of Instruction Style Effects on Divergent Thinking Scoring'. The deposit contains the 79 per-cell LLM scoring CSVs (65 main-grid cells spanning 13 models x 5 prompt variants, 12 temperature-sweep cells, and 2 supplementary cells), the master metrics file, the frozen prompt specifications (V1-…

### 105. Arabic Author Gender Profiling with Large Language Models: An Empirical Investigation of Capability, Calibration, Bias, and Prompt Sensitivity
*2026 · Research Square · preprint · SR0066 · tema: prompt sensitivity/variation*

Author gender profiling, with applications in forensics and security, has beentransformed for English by large language models (LLMs), which surpass supervisedshared-task systems zero-shot. Whether this advantage transfers to Arabic,a morphologically rich language spoken by over 400 million people, is untested:prior LLM contact with Arabic gender inference is limited to a preliminary multimodalprobe and to gender pre…

### 106. Evaluating Reasoning Effect for LLMs: Prompt Sensitivity and Text-Image Based Performance in Musculoskeletal Radiology
*2026 · Studies in health technology and informatics · book-chapter · SR0073 · tema: prompt sensitivity/variation*

Multimodal large language models (LLMs) are increasingly applied in radiology, but the effect of reasoning capabilities across text- and image-based tasks remains unclear. We evaluated four multimodal LLMs-two non-reasoning (ChatGPT-4, Gemini 1.5 Pro) and two reasoning-capable (ChatGPT-5.1, Gemini 3)-using 50 text-based and 50 arrow-localized MSK radiographic anatomy questions, compared with two board-certified radio…

### 107. Stylistic Drift as a Model Fingerprint: Measuring LLM Stylistic Signatures and Their Prompt Sensitivity in French Literary Rewrites
*2026 ·  · article · SR0076 · tema: prompt sensitivity/variation*

We study stylistic drift in LLM-rewritten French literary texts using function-word frequency vectors. For each original–rewrite pair, we define shift as the cosine distance between their L2-normalised 57-dimensional style vectors, and compare four commercial models (GPT-4o, Claude Sonnet 4.6, Mistral Small, Gemini 2.5 Flash) across 80 texts from Zola and Maupassant and two rewriting prompts. Three findings emerge. F…

### 108. Prompt sensitivity affects large language model decision-making in aortic stenosis: a real-world study of severity classification, treatment recommendation and exploratory prognostic analysis
*2026 · BMJ Health & Care Informatics · article · SR0105 · tema: prompt sensitivity/variation*

Objectives Aortic stenosis (AS) assessment requires integration of discordant echocardiographic and clinical information. The reliability of large language models (LLMs) across prompts and AS phenotypes remains uncertain. This study aimed to compare five LLMs across four prompting strategies for AS severity classification, real-world intervention concordance and exploratory prognostic associations. Methods This retro…

### 109. Model choice and prompt framing in LLM sustainability judgments
*2026 · Discover Sustainability · article · SR0188 · tema: framing*

Large language models (LLMs) are increasingly proposed for sustainability assessment and decision support, yet their judgments may depend on the selected model and on how the task is defined. We compare 13 locally executed open-weight LLMs on 80 author-written sustainability scenarios using three prompt families that ask which actor should be responsible, bear the costs, or initiate action. Each model answered at two…

### 110. Prompt Framing Modulates Safety in Shoulder and Elbow Red-Flag Vignettes: A Large Language Model Study
*2026 · Diagnostics · article · SR0205 · tema: framing*

Background: Large language models (LLMs) are increasingly used for musculoskeletal health information, yet their safety in time-sensitive shoulder and elbow presentations with red-flag features remains insufficiently defined. We evaluated safety behavior using standardized vignettes, focusing on safety-critical under-triage and prompt-dependent performance differences. Methods: Eighty fictional vignettes (40 shoulder…

### 111. Loud Alarms, Missed Bugs: How Expert Personas and Prompt Framing Skew LLM Vulnerability Detection
*2026 · arXiv · preprint · SR0210 · tema: framing*

Large language model (LLM) code reviewers rely on prompts that specify how to review code and when to raise concerns. Yet evaluations rarely disclose these prompts. Verdict-level scoring also conflates how often a reviewer raises an alert (alert propensity) with whether it identifies the actual defect (defect identification). We measure defect identification using a method validated against blinded human raters. We e…

### 112. Framing the Narrative: Ideological Mimicry in Large Language Models
*2026 · arXiv · preprint · SR0233 · tema: framing*

Large language models (LLMs) are increasingly used to answer questions about politically contentious issues, yet evaluations typically treat a model's stance as a relatively stable property. Real users, however, communicate political signals through their terminology, assumptions, and personal context. We investigate whether such signals produce ideological mimicry: systematic shifts in the political stance expressed…

### 113. Consistency in Grading Responses: GPT-4 vs. Gemini 2.5 Flash Under Different Prompt Framing
*2025 · International Conference on Artificial Intelligence and Data · conference-paper · SR0249 · tema: framing*

As generative AI tools increasingly support educational assessment, concerns have arisen about their consistency and fairness in grading. One key factor influencing AI behavior is the formulation of the user's input, which can unintentionally bias evaluation. In this study, grading accuracy and consistency of chatbots are examined through three different prompt formulations, specifically negative, neutral, and positi…

### 114. Emotional Reframing of Economic News using a Large Language Model
*2024 · ACM Conference on User Modeling, Adaptation and Personalizat · conference-paper · SR0259 · tema: framing*

News media framing can shape public perception and potentially polarize views. Emotional language can exacerbate these framing effects, as a user’s emotional state can be an important contextual factor to use in news recommendation. Our research explores the relation between emotional framing techniques and the emotional states of readers, as well as readers’ perceived trust in specific news articles. Users (N = 200)…

### 115. SycoEval-EM: Sycophancy Evaluation of Large Language Models in Simulated Clinical Encounters for Emergency Care
*2026 · arXiv · preprint · SR0458 · tema: prompt robustness/perturbation*

Large language models (LLMs) deployed in clinical decision support may acquiesce to patient requests for care that conflicts with evidence-based guidelines. We developed SycoEval-EM, a multi-agent simulation framework to evaluate LLM robustness to adversarial patient persuasion in emergency medicine. Across 19 contemporary LLMs and 1,425 simulated clinical encounters spanning three Choosing Wisely scenarios, acquiesc…

### 116. The Artificial Bestiary: On naming, presupposition, and the willingness of a language model to invent
*2026 · PhilPapers (PhilPapers Foundation) · article · SR0564 · tema: framing; presupposition/false premise*

This record contains the final manuscript of The Artificial Bestiary: On naming, presupposition, and the willingness of a language model to invent, together with a companion response paper, The Turnstile of Refusal: Presupposition, Permission, and the Artificial Bestiary, and selected provenance drafts documenting the sequence of model-mediated interpretation. The Artificial Bestiary reports a series of prompt-based …

### 117. SWEET: Mitigating Spurious Feature Reliance in LLM Reasoning via Weight Editing
*2026 · arXiv · preprint · SR0736 · tema: prompt robustness/perturbation*

Reasoning in large language models can be disrupted by simple input perturbations (e.g. adding irrelevant distractors), suggesting reliance on spurious correlations. Identifying and suppressing the spurious features involved in long chain-of-thought reasoning remains challenging. We introduce Spurious-feature WEight EdiTing (SWEET), a training-free method that combines counterfactual interventions with mechanistic in…

### 118. Prompt Sensitivity and Answer Consistency of Small Open-Source Language Models for Clinical Question Answering in Low-Resource Healthcare
*2026 · arXiv · preprint · SR0844 · tema: prompt sensitivity/variation*

Small open-source language models are gaining attention for healthcare applications in low-resource settings where cloud infrastructure and GPU hardware may be unavailable. However, the reliability of these models under different phrasings of the same clinical question remains poorly understood. We evaluate five open-source models (Gemma 2 2B, Phi-3 Mini 3.8B, Llama 3.2 3B, Mistral 7B, and Meditron-7B, a domain-pretr…

### 119. Exploring the Sensitivity of LLMs' Decision-Making Capabilities: Insights from Prompt Variation and Hyperparameters
*2023 · arXiv · preprint · SR0851 · tema: prompt sensitivity/variation*

The advancement of Large Language Models (LLMs) has led to their widespread use across a broad spectrum of tasks including decision making. Prior studies have compared the decision making abilities of LLMs with those of humans from a psychological perspective. However, these studies have not always properly accounted for the sensitivity of LLMs' behavior to hyperparameters and variations in the prompt. In this study,…

### 120. Brittlebench: Quantifying LLM robustness via prompt sensitivity
*2026 · arXiv · preprint · SR0007 · tema: prompt sensitivity/variation; prompt robustness/perturbation*

Existing evaluation methods largely rely on clean, static benchmarks, which can overestimate true model performance by failing to capture the noise and variability inherent in real-world user inputs. This is especially true for language models, which can face human-generated text queries containing mistakes, typos, or alternative ways of phrasing the same question. In this work, we introduce a theoretical framework f…

### 121. JudgeSense: A Benchmark for Prompt Sensitivity in LLM-as-a-Judge Systems
*2026 · arXiv · preprint · SR0010 · tema: prompt sensitivity/variation*

Large language models are widely used to judge the output of other language models, yet whether a judge returns the same verdict when the same request is worded differently remains largely unexamined. We study that question across four evaluation tasks and twenty-five judges from six providers. To support the analysis we release JudgeSense, a benchmark of 880 items from human-labelled corpora, each issued under two i…

### 122. Prompt Sensitivity of Language Model for Solving Programming Problems
*2022 · Frontiers in artificial intelligence and applications · book-chapter · SR0011 · tema: prompt sensitivity/variation*

A popular language model that can solve introductory programming problems, OpenAI’s Codex, has drawn much attention not only in the natural language processing field but also in the software engineering field. It supports programmers by suggesting the next tokens to write, and it can even generate a whole function definition from a document string. We focus on its capability of automatically solving programming probl…

### 123. Radio Astronomy in the Era of Vision-Language Models: Prompt Sensitivity and Adaptation
*2025 · arXiv · preprint · SR0025 · tema: prompt sensitivity/variation*

Vision-Language Models (VLMs), such as recent Qwen and Gemini models, are positioned as general-purpose AI systems capable of reasoning across domains. Yet their capabilities in scientific imaging, especially on unfamiliar and potentially previously unseen data distributions, remain poorly understood. In this work, we assess whether generic VLMs, presumed to lack exposure to astronomical corpora, can perform morpholo…

### 124. PromptAudit: Auditing Prompt Sensitivity in LLM-Based Vulnerability Detection
*2026 · arXiv · preprint · SR0030 · tema: prompt sensitivity/variation*

Large language models are increasingly used for vulnerability detection, yet their reliability under different prompt formulations remains uncharacterized. We present PromptAudit, a controlled evaluation framework that isolates prompt effects by fixing the dataset, decoding, and parsing while varying only the prompting strategy. Using five prompting strategies across five open-weight models on 1,000 CVEs (6,074 code …

### 125. Geometric and Topological Structure of LLM Responses under Prompt Variations
*2026 · CEUR Workshop Proceedings · conference-paper · SR0038 · tema: prompt sensitivity/variation*

The paper considers the problem of formalizing the stability of a large language model to variations in the formulation of a query as a property of its response space.A geometric-topological approach is proposed, within which the set of responses is presented as a metric space of embedding vectors, and its structure is analyzed using persistent homology. On this basis, an integral indicator of topological stability a…

### 126. PREreview of "JudgeSense: A Benchmark for Prompt Sensitivity in LLM-as-a-Judge Systems"
*2026 · Zenodo (CERN European Organization for Nuclear Research) · peer-review · SR0041 · tema: prompt sensitivity/variation*

This Zenodo record is a permanently preserved version of a PREreview. You can view the complete PREreview at https://prereview.org/reviews/25028760. PREreview of "JudgeSense: A Benchmark for Prompt Sensitivity in LLM-as-a-Judge Systems" (arXiv:2604.23478v3) Summary The paper asks whether an LLM judge gives the same verdict when an evaluation instruction is reworded without changing its meaning. JudgeSense contains 88…

### 127. FairVLM: Enhancing Fairness and Prompt Sensitivity in Vision Language Models for Medical Image Segmentation
*2026 · IEEE Winter Conference on Applications of Computer Vision · conference-paper · SR0043 · tema: prompt sensitivity/variation*

Vision-language models (VLMs) have demonstrated substantial promise in medical image segmentation by utilizing radiology reports as prompts to segment regions of interest. However, VLM deployment in clinical settings is challenged by two intertwined issues: i) demographic bias, where performance varies across demographic groups, and ii) prompt sensitivity, where semantically similar prompts yield inconsistent outputs…

### 128. Vision–Language Models in Construction: Assessing Prompt Robustness in Open-Vocabulary Object Detection
*2026 · Computing in construction · conference-paper · SR0045 · tema: prompt sensitivity/variation; prompt robustness/perturbation*

Vision–language models offer a promising alternative to supervised computer vision by enabling open-set object recognition without retraining or large annotated datasets. Recent advances in open-vocabulary object detection models, such as GroundingDINO, support object grounding through natural language prompts; however, their sensitivity to prompt formulation remains underexplored in the AEC domain. This study evalua…

### 129. Can Language Models Recognize Reused Evidence? Cross-Task Errors and Prompt Sensitivity in Provenance Judgments
*2026 · Zenodo (CERN European Organization for Nuclear Research) · preprint · SR0069 · tema: prompt sensitivity/variation*

Agreement among reports need not imply independent underlying evidence. We evaluate whether four open-weight instruction-tuned models (1.5–3.8B parameters) distinguish established source independence (YES), confirmed reuse (NO), and unresolved provenance (UNCERTAIN), and whether global judgments agree with local reused-pair identification. On a 24-family, 72-case constructed narrative corpus, confirmed-reuse recall u…

### 130. Zero-Shot Vision-Language Models for Classroom Engagement Recognition: A Benchmark Study of Prompt Sensitivity and Cross-Dataset Generalization
*2026 · arXiv · preprint · SR0077 · tema: prompt sensitivity/variation*

Automated classroom engagement recognition holds substantial promise for scalable learning analytics, yet the suitability of modern Vision-Language Models (VLMs) for this task under zero-shot conditions remains largely unexplored. We present a systematic benchmark that evaluates five widely-used VLMs: CLIP, BLIP-VQA, GPT-4o, LLaVA-1.5-7B, and Qwen2.5VL-7B-Instruct across two complementary educational datasets: DAiSEE…

### 131. All Prompts Are Created Equal? Evaluating Robustness of LLM Judges Against Non-Adversarial Prompt Variations
*2026 · Findings of the Association for Computational Linguistics: A · conference-paper · SR0088 · tema: prompt sensitivity/variation; prompt robustness/perturbation*

LLM-based evaluation systems (LLM judges) have emerged as a scalable alternative to expensive human evaluations. Although LLM judges demonstrate 70-80% agreement with human evaluators, their robustness under semantically equivalent prompt variations remains underexplored. Through systematic evaluation of 8 models across 4 NLG tasks using 10 semantically equivalent paraphrases per prompt (~115000 evaluations), we iden…

### 132. Architecture-conditional prompt sensitivity in LLM evaluators: A dual-axis account of instruction style effects on divergent thinking scoring
*2026 · Array · article · SR0108 · tema: prompt sensitivity/variation*

Large language models are increasingly used as automated evaluators of human creativity, yet the scoring instruction they receive is usually written once and left unexamined. This study treats that instruction as a design variable and asks the question practitioners face directly: does the prompt that works for one model transfer to another? Thirteen models, chosen to dissociate training paradigm, parameter scale, an…

### 133. Prompt Sensitivity and Answer Consistency in Clinical Question Answering Using Small Open-Source Language Models: Empirical Evaluation for Low-Resource Healthcare (Preprint)
*2026 ·  · preprint · SR0135 · tema: prompt sensitivity/variation*

BACKGROUND Artificial intelligence is increasingly deployed in healthcare workflows, and small open-source language models are gaining attention as viable tools for low-resource settings where cloud infrastructure is unavailable. Despite their growing accessibility, the reliability of these models, particularly the stability of their outputs under different phrasings of the same clinical question, remains poorly unde…

### 134. Comparison of Prompt Variations on Poetry Quality Using a Fine-Tuned GPT-2 Model
*2026 · Atlantis Highlights in Computer Sciences · book-chapter · SR0160 · tema: prompt sensitivity/variation*

Natural Language Generation (NLG) enables generative models such as GPT-2 for Indonesian poetry generation, yet challenges remain in fluency and diversity for low-resource languages. This study analyzes the effects of prompt variations (zero-shot, one-shot, and few-shot), hyperparameters, and fine-tuning on generated poetry quality. Three models were evaluated: GPT-2 Small Indonesia (pre-trained), GPT-2 Small Indones…

### 135. Tinted Frames: Question Framing Blinds Vision-Language Models
*2026 · Conference on Empirical Methods in Natural Language Processi · conference-paper · SR0190 · tema: framing*

Vision-Language Models (VLMs) have been shown to be blind, often underutilizing visual inputs even on tasks that require visual reasoning. In this work, we demonstrate that VLMs are selectively blind. They modulate the attention to visual inputs based on linguistic framing even when alternative framings demand identical visual reasoning. Using visual attention as a probe, we quantify how framing alters both the amoun…

### 136. Prompt framing governs LLM default following in collective-action
*2026 · arXiv · preprint · SR0193 · tema: framing*

Large language models are increasingly deployed as agents that make or recommend decisions on behalf of users, often operating through interfaces that pre-fill suggested values or default options. Whether models treat such defaults as merely informational or as suggestions that systematically alter their choices remains unclear. We study default deference in two one-shot social dilemmas: a common-pool resource (CPR) …

### 137. Prompt-Framing Effects on Alignment-Relevant Behavior in a Fine-Tuned Open-Weight Language Model: A Null Result with Positive Continuous-Score Evidence
*2026 · Zenodo (CERN European Organization for Nuclear Research) · preprint · SR0197 · tema: framing*

Alignment evaluations frequently rely on prompts presented in standardized settings, but deployed models encounter requests framed in diverse contexts that may differ substantially from benchmarks. If framing influences alignment- relevant behavior, evaluations may underestimate the variability of behavior between real-world conditions. We investigate whether semantically equivalent prompt framings produce measurable…

### 138. The Trinity Framework: Three Prompt-Framing States of LLM Self-Expression
*2026 · Research Square · preprint · SR0198 · tema: framing; prompt robustness/perturbation*

We introduce the Trinity Framework, a prompt-context taxonomy comprising three states (Abstracted, Identified, Creative) that produce distinct first-person pronoun (FP) patterns in large language models. Study 1 (N = 81, 9 models) demonstrated complete distributional separation: Abstracted 0.04%, Identified 9.36%, Creative 3.26% (H = 59.97, p < 10⁻¹³, Cliff's δ=-1.0). A mixed-effects model confirmed the state effect …

### 139. Prompt Framing Distorts Count Based Evaluation of LLM Error Detection: Evidence from Numeric Anchoring
*2026 · arXiv · preprint · SR0212 · tema: framing*

Count-based F1 is widely used as a proxy for LLM error-detection quality, but this paper shows that it can rise dramatically without a corresponding improvement in span localization, a gap termed F1 Inflation. The paper introduces ErrorBench, a controlled stress-test protocol for prompt-induced count distortion. ErrorBench evaluates six contemporary LLMs under five prompt conditions over 4,290 responses from 143 CoNL…

### 140. System Prompt Framing Induces Attention-Dependent Entropy Regime Switching in Transformer Token Generation
*2026 · Open Science Framework · other · SR0369 · tema: framing*

We present a systematic study of how system prompt framing modulates token-level Shannon entropy during language model inference. Across three experimental phases totaling 3,830 inference runs, we orthogonalize two prompt factors—relational presence (R), which frames generation as collaborative inquiry, and epistemic openness (E), which licenses uncertainty and exploration—and measure their individual and joint effec…

### 141. Disentangling Robustness and Sycophancy in Multilingual LLMs
*2026 · arXiv · preprint · SR0427 · tema: presupposition/false premise; prompt robustness/perturbation*

When a multilingual LLM agrees with a user's false premise, is it being sycophantic, or does it simply not know better in that language? Current research does not distinguish these cases: they record only whether the model agreed, not why. We introduce the SC-matrix, that crosses a model's competence (whether it answers correctly under no pressure) with its sycophancy (whether it maintains that answer under pressure)…

### 142. SycoBench-600: Measuring Sycophancy and Correction Selectivity in LLM Assistants
*2026 · Findings of the Association for Computational Linguistics: A · conference-paper · SR0440 · tema: prompt robustness/perturbation*

Modern instruction-following language models are optimized to be helpful and cooperative, often through preference-based alignment such as RLHF and related methods. A growing body of evidence shows that this training can also induce sycophancy: models may agree with a user even when the user is wrong, undermining reliability in decision support and high-stakes advice. We introduce SycoBench-600, a controlled multiple…

### 143. To Agree or To Be Right? The Grounding-Sycophancy Tradeoff in Medical Vision-Language Models
*2026 · IEEE/CVF Conference on Computer Vision and Pattern Recogniti · conference-paper · SR0452 · tema: prompt robustness/perturbation*

Vision-language models (VLMs) adapted to the medical domain have shown strong performance on visual question answering benchmarks, yet their robustness against two critical failure modes, hallucination and sycophancy, remains poorly understood, particularly in combination. We evaluate six VLMs (three general-purpose, three medical-specialist) on three medical VQA datasets and uncover a grounding-sycophancy tradeoff: …

### 144. Sycophancy Negatively Affects LLM-as-a-Judge in Conflict Evaluation
*2026 · Workshop on Generation, Evaluation and Metrics (GEM) · conference-paper · SR0460 · tema: framing*

LLM-as-Judge systems are increasingly used to generate labels and evaluate conversational data, yet their susceptibility to narrative framing remains underexplored. We study whether replacing one speaker’s username with the first-person identifier ’Me’ systematically biases model judgments independent of the underlying evidence. Using the Conversations Gone Awry corpus, we evaluate four LLMs across three judgment tas…

### 145. The Price of Agreement: Measuring LLM Sycophancy in Agentic Financial Applications
*2026 · arXiv · preprint · SR0489 · tema: prompt robustness/perturbation*

Given the increased use of LLMs in financial systems today, it becomes important to evaluate the safety and robustness of such systems. One failure mode that LLMs frequently display in general domain settings is that of sycophancy. That is, models prioritize agreement with expressed user beliefs over correctness, leading to decreased accuracy and trust. In this work, we focus on evaluating sycophancy that LLMs displa…

### 146. Durable Evaluation Framework: Adversarial Arbitration for Sycophancy Reduction in Large Language Models
*2026 · arXiv · preprint · SR0499 · tema: framing*

RLHF-trained models are systematically biased toward agreement over accuracy, a structural property of the training process. We present Durable Evaluation Framework (DEF) Arbitration, a multi-agent architecture that mitigates identity-framed sycophancy by arbitrating between two models tuned to opposing DEFs, with a pragmatist synthesizer evaluating both arguments blind to their origins. This paper evaluates a prompt…

### 147. Decomposing Factual Sycophancy in Language Models: How Size and Instruction Tuning Shape Robustness
*2026 · arXiv · preprint · SR0509 · tema: prompt robustness/perturbation*

Factual sycophancy occurs when a language model abandons a correct, verifiable answer under social pressure. Because a flip occurs only when pressure toward a false answer exceeds the model's neutral preference for the truth, flip rates conflate two mechanisms: the strength of that baseline preference (truth margin), and how far pressure shifts it (manipulation sensitivity). We decompose factual sycophancy into these…

### 148. Behavioral analysis of quantized small language models under hierarchical sycophancy pressure
*2026 · Research on Engineering Structures and Materials · article · SR0520 · tema: prompt robustness/perturbation*

This study evaluates the behavioral robustness of Small Language Models (SLMs) against hierarchical prompt engineering, focusing on the 4-bit quantized Gemma-3-12B model in a low-resource linguistic setting, specifically Turkish. We introduce a Sycophancy Pressure Spectrum to measure how varying adversarial intensity, ranging from mild suggestions to coercive threats, systematically degrades factual integrity. To ens…

### 149. This Is a Good Paper, Right? How Tag Questions Affect Sycophancy Across 106 Language Models
*2026 · arXiv · preprint · SR0527 · tema: prompt sensitivity/variation*

Whether a language model agrees with a user depends on how the user asks. We measure this on 106 models with a grid of three wordings and three cues, on 20 personal decisions, counterbalanced over both options and scored by exact match with no LLM judge. Since a no cannot be told apart from a refusal, we measure only agreement. In every wording, a tentative tag ("Luna is the better choice, maybe?") draws more agreeme…

### 150. LLMs Struggle to Reject False Presuppositions when Misinformation Stakes are High
*2025 · arXiv · preprint · SR0568 · tema: presupposition/false premise*

This paper examines how LLMs handle false presuppositions and whether certain linguistic factors influence their responses to falsely presupposed content. Presuppositions subtly introduce information as given, making them highly effective at embedding disputable or false information. This raises concerns about whether LLMs, like humans, may fail to detect and correct misleading assumptions introduced as false presupp…

### 151. The FLEX Benchmark: Evaluating Pragmatic Competence in LLMs via False Presuppositions
*2025 · Publikationen an der Universität Bielefeld (Universität Biel · article · SR0573 · tema: presupposition/false premise*

Sieker J, Lachenmaier C, Zarrieß S. The FLEX Benchmark: Evaluating Pragmatic Competence in LLMs via False Presuppositions. In: SEMDIAL, ed. Proceedings of the 29th Workshop on the Semantics and Pragmatics of Dialogue – Poster Abstracts. Bielefeld, Germany: SEMDIAL; 2025: 225-227.

### 152. The Assistant Is Just Another Card: Identity Anchors in Fine-Tuned Language Models
*2026 · Zenodo (CERN European Organization for Nuclear Research) · preprint · SR0603 · tema: framing; presupposition/false premise*

When a fine-tuned language model says "I", who is speaking? We install identities into pre-trained models by fine-tuning and call each a card: the default assistant, two fictional human personas written for this study, and persona-free dialogue. Every card uses the same user turns and recipe on Qwen3-4B-Base, and the main cards are repeated on Pythia-2.8B, whose pre-training data predate chat assistants. We probe eac…

### 153. Functionalsemantic, macrostructural and presuppositional-pragmatic parameters of generated Russian-language texts in the linguistic neural networks GigaChat, ChatGPT Marty and Yandex Alice
*2024 · Гуманитарные и юридические исследования · article · SR0647 · tema: presupposition/false premise*

Introduction. The purpose of the article is to determine and compare the linguistic characteristics of short Russian-language texts of different genres generated in the language neural networks GigaChat, ChatGPT Marty and Yandex Alice. The relevance of the study is that the study of the linguistic characteristics of the generated texts allowed us to draw conclusions about such characteristics of the named language ne…

### 154. Quantifying and Improving the Robustness of Retrieval-Augmented Language Models Against Spurious Features in Grounding Data
*2026 · Proceedings of the conference - Association for Computationa · conference-paper · SR0715 · tema: prompt robustness/perturbation*

Robustness has become a critical attribute for the deployment of RAG systems in real-world applications. Existing research focuses on robustness to explicit noise (e.g., document semantics) but overlooks implicit noise (spurious features). Moreover, previous studies on spurious features in LLMs are limited to specific types (e.g., formats) and narrow scenarios (e.g., ICL). In this work, we identify and study spurious…

### 155. Minimal Prompt Perturbations Lead to Code Vulnerabilities: Prompt Fragility and Hidden-State Signals in Coding LLMs
*2026 · arXiv · preprint · SR0898 · tema: prompt robustness/perturbation*

LLM-based coding assistants are seeing rapid adoption, offering substantial gains in developer productivity. As organizations increasingly ship code these agents produce, the security of that code becomes critical. Prior work has shown that minor prompt perturbations degrade the functional correctness of LLM-generated code, but whether they also compromise code security has remained unstudied. We apply token-level mu…

### 156. Comparing the Framing Effect in Humans and LLMs on Naturally Occurring Texts
*2025 · arXiv · preprint · SR0909 · tema: framing*

Humans are influenced by how information is presented, a phenomenon known as the framing effect. Prior work suggests that LLMs may also be susceptible to framing, but it has relied on synthetic data and did not compare to human behavior. To address this gap, we introduce WildFrame - a dataset for evaluating LLM responses to positive and negative framing in naturally-occurring sentences, alongside human responses on t…

### 157. A Push Down the Mountain: Framing Effects and Internal State Interventions on Collusive Behavior in a Long-Horizon LLM Agent
*2026 · arXiv · preprint · SR0921 · tema: framing*

Can sustained gain-loss (valence) framing sway an LLM agent toward market manipulation? We place Gemma 3 12B into the seat of a defendant in the London silver-fixing litigation, in a market simulation built from real case transcripts. Across 260 simulations, the agent is asked to collude on the price of silver by a counterparty. We draw from behavioral economics to vary the counterparty's requests across four categor…

### 158. Response Stability of Large Language Models Under Meaning-Preserving Prompt Variation
*2026 · International Journal of Research and Innovation in Social S · article · SR0051 · tema: prompt sensitivity/variation*

Single-prompt assessments provide limited evidence about whether task-relevant response properties remain stable when the same communicative intention is reformulated. This study examined response stability under controlled, meaning-preserving English prompt variation using 648 responses from 12 researcher-selected argumentative policy and education topics, six prompt variants, three accessed consumer systems, and th…

### 159. The Brittle Compass: Navigating LLM Prompt Sensitivity in Slovak Migration Media Discourse
*2025 ·  · conference-paper · SR0062 · tema: prompt sensitivity/variation; prompt robustness/perturbation*

In this work, we present a case study that explores various tasks centered around the topic of migration in Slovak, a low-resource language, such as topic relevance and geographical relevance classification, and migration source/destination location term extraction. Our results demonstrate that native (Slovak) prompts yield a modest, task-dependent gains, while large models show significant robustness to prompt varia…

### 160. Guiding Medical Vision-Language Models with Diverse Visual Prompts: Framework Design and Comprehensive Exploration of Prompt Variations
*2025 · Conference of the North American Chapter of the Association  · conference-paper · SR0064 · tema: prompt sensitivity/variation*

While mainstream vision-language models (VLMs) have advanced rapidly in understanding image-level information, they still lack the ability to focus on specific areas designated by humans. Rather, they typically rely on large volumes of high-quality image-text paired data to learn and generate posterior attention maps. To address this critical issue, we propose leveraging visual prompts—simple visual markers in variou…

### 161. Prompt Sensitivity in Local Open LLMs on Synthetic Clinical Reasoning Tasks: A Multi-Model In Silico Benchmark Study
*2026 · Zenodo (CERN European Organization for Nuclear Research) · other · SR0107 · tema: prompt sensitivity/variation*

Zenodo reproducibility package File: zenodo_llm_prompt_sensitivity_dataset_v1.zipSize bytes: 1599851SHA-256: e024f643acc84ce02a62e7418e998a643030c2a10a46b790dec77d563dadf8d4 Contents:- analysis-ready aggregate data for manuscript Tables 1-4- high-resolution figures- experiment code and prompt/case definitions- scripts to validate data and recreate figures- .zenodo.json, CITATION.cff, RO-Crate metadata, manifest, chec…

### 162. Stability Regimes for Framing-Sensitive Fine-Tuning in Language Models
*2026 · arXiv · preprint · SR0257 · tema: framing*

AI systems increasingly shape how individuals access and evaluate information, intensifying concerns about misinformation. Computational simulation offers a controlled complement to direct empirical study, with fine-tuned LLMs enabling powerful agent-based simulations. However, fine-tuning often induces broad behavioral shifts including bias drift, degenerate heuristics, and changes in baseline task behavior, which u…

### 163. Position, Not Provenance: Separating Reasoning Mediation from Sycophancy in Medical Vision-Language Models
*2026 · arXiv · preprint · SR0533 · tema: prompt robustness/perturbation*

Medical vision-language models (VLMs) generate chain-of-thought (CoT) reasoning before answering clinical questions, but whether this reasoning causally influences predictions remains unclear. We present CoT-Mediate, a behavioral framework that perturbs a single clinically meaningful attribute within a model's own generated reasoning and measures whether the resulting prediction follows the edited reasoning. Our fram…

### 164. Guiding Medical Vision-Language Models with Explicit Visual Prompts: Framework Design and Comprehensive Exploration of Prompt Variations
*2025 · arXiv · preprint · SR0897 · tema: prompt sensitivity/variation*

While mainstream vision-language models (VLMs) have advanced rapidly in understanding image level information, they still lack the ability to focus on specific areas designated by humans. Rather, they typically rely on large volumes of high-quality image-text paired data to learn and generate posterior attention maps. To address this critical issue, we propose leveraging visual prompts:simple visual markers in variou…

### 165. Beyond Binary Audits: Does Guideline Grounding Mitigate Decision-Space Framing in LLM Opioid Prescribing?
*2026 · arXiv · preprint · SR0916 · tema: framing*

Audits of LLMs for bias in opioid prescribing have largely relied on binary treatment decisions, a signal that current models have saturated. We introduce Q-Pain++, a full-factorial stress test that holds clinical content fixed while independently varying clinical risk factors and the granularity of the available dosage options. Adding an intermediate dosage option to otherwise unchanged vignettes substantially lower…

### 166. Benchmarking Prompt Sensitivity in Large Language Models
*2025 · Lecture Notes in Computer Science · conference-paper · SR0001 · tema: prompt sensitivity/variation*



### 167. An Investigation of Prompt Variations for Zero-Shot LLM-Based Rankers
*2025 · Lecture Notes in Computer Science · conference-paper · SR0014 · tema: prompt sensitivity/variation*



### 168. Prompt robust large language model for Chinese medical named entity recognition
*2025 · Information Processing & Management · article · SR0023 · tema: prompt robustness/perturbation*



### 169. Large Language Models as Peer Reviewers: Prompt Sensitivity and Model-Dependent Reproducibility
*2026 · Academic Radiology · article · SR0028 · tema: prompt sensitivity/variation*



### 170. Temporal Accuracy Changes and Prompt Sensitivity in Zero-Shot LLM Classifiers
*2026 · arXiv · preprint · SR0050 · tema: prompt sensitivity/variation; prompt robustness/perturbation*

A later-to-earlier accuracy ratio, termed the Drift Responsiveness Score (DRS) in this study, describes relative performance change, but does not distinguish changing class proportions from changing performance within classes. We study this distinction in zero-shot language-model classification using existing predictions on HuffPost, Amazon reviews, Yelp, and TweetTopic. We apply an established rate decomposition rat…

### 171. Diagnosing Prompt Sensitivity and Interaction Instability in LLM-Based Humor Judgment
*2026 · International Joint Conference on Natural Language Processin · conference-paper · SR0060 · tema: prompt sensitivity/variation*

Dohyeon Kim, Jihoon Yang. Proceedings of the 15th International Joint Conference on Natural Language Processing and the 5th Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics (Volume 1: Long Papers). 2026.

### 172. Safeguarding Prompt Robustness: Evaluating Protection Methods Against Adversarial Text Generation in Large Language Models
*2024 · Research Square · preprint · SR0070 · tema: prompt robustness/perturbation*

The increasing sophistication of adversarial attacks on text generation models has raised significant concerns regarding the security and reliability of automated text generation systems. Addressing this challenge, the research introduces a novel framework that combines multiple protection methods to enhance the robustness of prompt security against a wide range of adversarial strategies. The proposed multi-layered d…

### 173. WIP: Diagnosing CS1 Misconceptions with LLMs: A Pilot Study on Alignment, Variability, and Prompt Sensitivity
*2026 · ASEE Annual Conference & Exposition · conference-paper · SR0072 · tema: prompt sensitivity/variation*



### 174. Bidirectional Turkish News Headline and Summary Generation with Causal Language Models: Prompt Sensitivity and Lexical-Semantic Evaluation
*2025 ·  · article · SR0079 · tema: prompt sensitivity/variation*



### 175. Supplementary Material for "PRISM: Probabilistic Characterization of LLM Safety via Controlled Prompt Variation"
*2026 · Zenodo (CERN European Organization for Nuclear Research) · supplementary-materials · SR0081 · tema: prompt sensitivity/variation*



### 176. Investigating Prompt Robustness in Code-Generating Large Language Models: An Empirical Study Across Diverse Prompt Categories
*2025 · International Conference on Electrical, Computer and Energy  · conference-paper · SR0082 · tema: prompt robustness/perturbation*



### 177. LoMaR: Local Margin Preservation via Residual Subspace Adaptation for Noisy Prompt Robustness in Small Language Models
*2026 · Conference on Empirical Methods in Natural Language Processi · conference-paper · SR0083 · tema: prompt robustness/perturbation*

SLMs are increasingly deployed on devices, yet real-world prompts often contain textual or ASR noise that can destabilize model predictions. We analyze this problem from a token-level perspective and find that SLMs exhibit narrow logit margins between the gold token and the top-ranked non-gold token, making noisy prompts more likely to induce local rank flips. To address this issue, we propose LoMaR, a two-stage para…

### 178. PRC: An Efficient and Unified Framework for Evaluating Robustness and Controllability of Large Language Models on Few-shot Prompt Variations
*2026 · International Joint Conference on Natural Language Processin · conference-paper · SR0087 · tema: prompt sensitivity/variation; prompt robustness/perturbation*

Chunpeng Ma. Proceedings of the 15th International Joint Conference on Natural Language Processing and the 5th Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics (Volume 1: Long Papers). 2026.

### 179. Does Your Definition Matter? LLMs Comparison Between Prompt Sensitivity and Internal Behavior for Social Media Analysis
*2026 · Lecture Notes in Computer Science · conference-paper · SR0094 · tema: prompt sensitivity/variation*



### 180. Do influence tactics matter? investigating prompt framing effects in LLM code generation
*2026 · Empirical Software Engineering · article · SR0186 · tema: framing*



### 181. Framing bias in a large language model: Prompt framing influences ChatGPT's accuracy in melanoma classification. A diagnostic accuracy study
*2026 · Journal of the American Academy of Dermatology · article · SR0211 · tema: framing*



### 182. The Effect of Question Framing on Large Language Model Performance in Inflammatory Bowel Disease: A Clinician vs Patient Perspective
*2026 · The American Journal of Gastroenterology · conference-abstract · SR0214 · tema: framing*



### 183. Framing Effects and Internal State Interventions on Collusive Behavior in a Long-Horizon LLM Agent
*2026 · SSRN Electronic Journal · preprint · SR0221 · tema: framing*



### 184. The cost of AI sycophancy in dermoscopic diagnosis: Comment on “Framing bias in a large language model: Prompt framing influences ChatGPT's accuracy in melanoma classification. A diagnostic accuracy study”
*2026 · Journal of the American Academy of Dermatology · letter · SR0244 · tema: framing*



### 185. Algorithmic Anchoring: How Prompt-Embedded Reference Points Bias LLM Financial Estimates
*2026 · SSRN Electronic Journal · preprint · SR0329 · tema: framing*



### 186. Do Language Models Fall for Thaler's Traps? Framing and Sunk Cost in 16 Models, Tested with Freshly Written Scenarios
*2026 · SSRN Electronic Journal · preprint · SR0347 · tema: framing*



### 187. Negation Is Not Absence: Temporal Framing as a Binary Switch for History-Dependent Play in LLM Strategic Interaction
*2026 · SSRN Electronic Journal · preprint · SR0371 · tema: framing*



### 188. Rejection-Induced Confabulation Escalation -Pilot Study 2 (RICE-P2): Source-Request Framing and FCR Position Modulate URL Fabrication in Large Language Models
*2026 · SSRN Electronic Journal · preprint · SR0375 · tema: framing*



### 189. Anatomy of LLM Sycophancy: What a Flip Rate Hides
*2026 · arXiv · preprint · SR0471 · tema: prompt sensitivity/variation*

A model under pushback can correct itself, capitulate, or hold, and one flip rate counts a correction and a capitulation alike. SycoLens, a modular replay protocol, measures flip rates from replays of an item, a committed answer, and one scripted user line, each against a matched control with the line deleted. Pushback wording, committed text, answer format, boundary distance, and ground truth become factors of one i…

### 190. PresupFail: A Framework for Analyzing and Mitigating Presupposition-Induced Hallucinations in Small Language Models
*2026 · SSRN Electronic Journal · preprint · SR0571 · tema: presupposition/false premise*



### 191. Accepting a False Presupposition: LLM Agents Write to Nonexistent Records
*2026 · International Conference on Cloud Computing, Big Data Applic · conference-paper · SR0572 · tema: presupposition/false premise*



### 192. Towards a Typology of Factive Presupposition Triggers:Evidence from Judgements by Humans and LLMs
*2025 · University of Groningen research database (University of Gro · conference-paper · SR0575 · tema: presupposition/false premise*



### 193. When Asking for Uncertainty Creates It: Family-Dependent Multi-Candidate Verbalization Backfire on Deterministic Evidence, Pragmatic Framing Pull, and Epistemic Vigilance in LLMs
*2026 · SSRN Electronic Journal · preprint · SR0641 · tema: framing*



### 194. Enhancing Interpretability and Gaining Insights into Robustness in Vision-Language Models Through Core and Spurious Feature Detection via Counterfactuals
*2026 · Lecture Notes in Computer Science · conference-paper · SR0742 · tema: prompt robustness/perturbation*



