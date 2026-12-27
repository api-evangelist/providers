---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.9
  scored_at: '2026-12-26'
api_count: 14
apis:
- description: 'PennyLane is the flagship open-source Python framework for quantum differentiable programming — train and optimize variational quantum circuits with the same automatic differentiation engines used in '
  name: PennyLane
  slug: pennylane
- description: Catalyst is a JIT compiler for hybrid quantum programs written in PennyLane. The `@qjit` decorator compiles entire quantum-classical workflows — including conditionals, loops, and gradients — to a cus
  name: PennyLane Catalyst
  slug: pennylane-catalyst
- description: The Lightning plugin family — `lightning.qubit` (C++ CPU), `lightning.gpu` (cuQuantum), and `lightning.kokkos` (multi-architecture HPC) — provides Xanadu's fast state-vector and tensor-network simulat
  name: PennyLane Lightning
  slug: pennylane-lightning
- description: The PennyLane plugin layer exposes a uniform `qml.device` interface across third-party quantum SDKs and QPU clouds — IBM Qiskit / IBM Quantum, AWS Braket, Google Cirq, Rigetti Forest, IonQ, AQT, Quant
  name: PennyLane Plugins
  slug: pennylane-plugins
- description: '`qml.qchem` is PennyLane''s quantum chemistry submodule for constructing molecular Hamiltonians, differentiable Hartree-Fock, VQE workflows, and resource estimation against fault-tolerant algorithms, i'
  name: PennyLane Quantum Chemistry (qchem)
  slug: pennylane-qchem
- description: A curated catalogue of pre-computed quantum datasets — molecular Hamiltonians, spin systems, QML benchmarks — accessible via `qml.data.load(...)` for reproducible experiments and education.
  name: PennyLane Datasets
  slug: pennylane-datasets
- description: Strawberry Fields is Xanadu's full-stack Python library for designing, simulating, and optimizing continuous-variable (CV) photonic quantum circuits. Historically the bridge from Python to Xanadu's X8
  name: Strawberry Fields
  slug: strawberry-fields
- description: MrMustard is a differentiable simulator that acts as a bridge between phase-space and Fock-space representations of bosonic / CV quantum systems. Built for design and optimization of photonic circuits
  name: MrMustard
  slug: mrmustard
- description: The Walrus is a high-performance C++/Python library for computing hafnians, loop hafnians, Hermite polynomials, and Gaussian boson sampling probabilities — the numerical backbone underpinning Xanadu's
  name: The Walrus
  slug: thewalrus
- description: Jet is a cross-platform C++ library for simulating quantum circuits via tensor-network contractions, with task-based parallelism for HPC-scale workloads.
  name: Jet
  slug: jet
- description: FlamingPy is a Python library with multiple backends for efficient simulation of error correction in fault-tolerant photonic quantum architectures, including GKP-encoded qubit cluster states. Archived
  name: FlamingPy
  slug: flamingpy
- description: Blackbird is Xanadu's quantum assembly language for continuous-variable photonic quantum computation. Programs target Strawberry Fields simulators and were historically deployed against the X8 / Borea
  name: Blackbird Language
  slug: blackbird
- description: XIR is an intermediate representation language for quantum circuits, designed to ferry circuits between front-end frameworks (Strawberry Fields, PennyLane) and backend hardware/simulators.
  name: XIR
  slug: xir
- description: 'An interactive, free, browser-based quantum computing course built on PennyLane. Covers introductory quantum computing, single- and multi-qubit systems, quantum algorithms, and quantum chemistry with '
  name: Xanadu Quantum Codebook
  slug: xanadu-quantum-codebook
artifact_total: 44
common:
- group: company
  title: ''
  type: Website
  url: https://www.pennylane.ai/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/PennyLaneAI/pennylane/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/PennyLaneAI/pennylane/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/PennyLaneAI/pennylane/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/PennyLaneAI/pennylane/blob/main/.github/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/PennyLaneAI/pennylane/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/xanadu-ai/security/xanadu-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xanadu-ai-domain-security.yml
- group: start
  title: Xanadu Homepage
  type: Portal
  url: https://www.xanadu.ai
- group: start
  title: PennyLane Portal
  type: Portal
  url: https://pennylane.ai
- group: docs
  title: PennyLane Docs
  type: Documentation
  url: https://docs.pennylane.ai/en/stable/
- group: start
  title: Getting Started with PennyLane
  type: GettingStarted
  url: https://docs.pennylane.ai/en/stable/introduction/pennylane.html
- group: build
  title: Xanadu GitHub Organization
  type: GitHubOrganization
  url: https://github.com/XanaduAI
- group: build
  title: PennyLane GitHub Organization
  type: GitHubOrganization
  url: https://github.com/PennyLaneAI
- group: build
  title: PennyLane on PyPI
  type: SDKs
  url: https://pypi.org/project/PennyLane/
- group: learn
  title: PennyLane Demonstrations
  type: Tutorials
  url: https://pennylane.ai/qml/demonstrations
- group: learn
  title: Xanadu Quantum Codebook
  type: Courses
  url: https://pennylane.ai/codebook
- group: other
  title: PennyLane Datasets
  type: Resources
  url: https://pennylane.ai/datasets
- group: build
  title: PennyLane Plugins Directory
  type: Integrations
  url: https://pennylane.ai/plugins
- group: build
  title: PennyLane Devices
  type: Integrations
  url: https://pennylane.ai/devices
- group: operate
  title: PennyLane Discussion Forum
  type: Support
  url: https://discuss.pennylane.ai
- group: company
  title: Xanadu Blog
  type: Blog
  url: https://www.xanadu.ai/blog
- group: company
  title: PennyLane Blog
  type: Blog
  url: https://pennylane.ai/blog
- group: learn
  title: Xanadu YouTube
  type: YouTube
  url: https://www.youtube.com/c/XanaduAI
- group: company
  title: Xanadu on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/xanaduai
- group: other
  title: Xanadu on X
  type: X
  url: https://twitter.com/XanaduAI
- group: other
  title: Xanadu Careers
  type: Resources
  url: https://www.xanadu.ai/careers
- group: other
  title: QHack — Quantum Machine Learning Hackathon
  type: Events
  url: https://www.xanadu.ai/qhack
- group: operate
  title: PennyLane Release Notes
  type: ReleaseNotes
  url: https://docs.pennylane.ai/en/stable/development/release_notes.html
- group: operate
  title: PennyLane Changelog
  type: ChangeLog
  url: https://docs.pennylane.ai/en/stable/development/release_notes.html
- group: commercial
  title: Apache License 2.0 (PennyLane)
  type: Legal
  url: https://github.com/PennyLaneAI/pennylane/blob/master/LICENSE
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.xanadu.ai/privacy
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.xanadu.ai/terms
- group: commercial
  href: https://artifacts.apis.io/xanadu-ai/terms/xanadu-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xanadu-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xanadu-ai/privacy/xanadu-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xanadu-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/xanadu-ai/eligibility/xanadu-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xanadu-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/xanadu-ai/ai-preferences/xanadu-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/xanadu-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/xanadu-ai/data-license/xanadu-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/xanadu-ai-data-license.yml
created: '2026-05-25'
description: Xanadu is a Canadian photonic quantum computing company building room-temperature, fault-tolerant, scalable quantum computers based on photonic continuous-variable (CV) and Gaussian boson sampling architectures. Xanadu maintains a large open-source software stack — most notably PennyLane (the cross-platform framework for quantum differentiable programming, quantum chemistry, and quantum machine learning), Catalyst (a JIT/MLIR compiler for hybrid quantum-classical programs), the PennyLane Lightning family of high-performance state-vector and tensor-network simulators, the PennyLane Plugin ecosystem (Qiskit/IBM, AWS Braket, Cirq, Rigetti, IonQ, AQT, Quantinuum, Qulacs, ProjectQ, and Xanadu's own Strawberry Fields), MrMustard, Jet, FlamingPy, The Walrus, Blackbird (the CV quantum assembly language), XIR, and the Xanadu Quantum Codebook. Xanadu hardware milestones include the X8 photonic chip, Borealis (quantum advantage demonstration on a 216-mode programmable Gaussian boson sampler),
  and Aurora (the first modular, networked photonic quantum computer combining server racks and kilometres of optical fibre). The Xanadu Cloud — the original photonic-hardware-as-a-service offering with REST/Python/CLI access to Borealis and X8 — has been retired (the `xanadu-cloud-client` and Strawberry Fields repos are archived), and Xanadu's developer-facing surface today centres on the PennyLane Python ecosystem and hardware execution via PennyLane plugins against partner cloud platforms.
features:
- description: Train variational quantum circuits with PyTorch / JAX / TensorFlow / NumPy autodiff through PennyLane.
  name: Open-source quantum differentiable programming
- description: Swap between 40+ simulators and QPU backends behind a single `qml.device(...)` interface.
  name: Hardware-agnostic device API
- description: Catalyst compiles quantum + classical control flow to MLIR / LLVM / QIR for fast, gradient-aware execution.
  name: JIT compilation of hybrid programs
- description: Lightning (CPU/C++), Lightning-GPU (cuQuantum), Lightning-Kokkos (HPC), and Jet (tensor-network) scale to research-grade workloads.
  name: High-performance simulators
- description: '`qml.qchem` provides differentiable Hartree-Fock, VQE, and Hamiltonian construction.'
  name: Quantum chemistry built in
- description: PennyLane Datasets and the Xanadu Quantum Codebook deliver standardized benchmarks and an interactive learning curriculum.
  name: Curated datasets and codebook
- description: Strawberry Fields, MrMustard, The Walrus, Blackbird, and FlamingPy form a complete CV photonic stack — simulation, optimization, fault-tolerant codes.
  name: Photonic continuous-variable tooling
- description: X8 (8-mode squeezed-light chip), Borealis (216-mode programmable Gaussian boson sampler; Nature 2022 quantum advantage), Aurora (modular networked photonic computer, 2025).
  name: Hardware milestones
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/xanadu-ai.png
integrations:
- description: '`pennylane-qiskit` plugin — run circuits on IBM Quantum hardware and Qiskit simulators.'
  name: IBM Quantum / Qiskit
- description: Amazon Braket plugin — execute on Rigetti, IonQ, OQC, Quera, and the SV1/DM1/TN1 managed simulators.
  name: AWS Braket
- description: '`pennylane-cirq` plugin for Cirq simulators and Google Quantum AI workflows.'
  name: Google Cirq
- description: '`pennylane-rigetti` plugin for Rigetti QPUs, QVM, and wavefunction simulator.'
  name: Rigetti Forest
- description: '`PennyLane-IonQ` plugin for IonQ simulators and trapped-ion hardware.'
  name: IonQ
- description: '`pennylane-aqt` plugin for AQT ion-trap hardware.'
  name: AQT (Alpine Quantum Technologies)
- description: '`pennylane-honeywell` plugin for Quantinuum / Honeywell ion-trap hardware.'
  name: Quantinuum (Honeywell)
- description: '`PennyLane-qsharp` plugin for the Microsoft Quantum Development Kit full state simulator.'
  name: Microsoft Q# / QDK
- description: '`pennylane-qulacs` plugin — high-performance C++ simulator.'
  name: Qulacs
- description: '`pennylane-pq` plugin — IBM, simulator, and classical-simulator devices via ProjectQ.'
  name: ProjectQ
- description: '`pennylane-sf` plugin — drive Xanadu''s continuous-variable photonic simulators.'
  name: Strawberry Fields
- description: PennyLane's `torch` interface for gradient-based optimization with PyTorch tensors.
  name: PyTorch
- description: PennyLane's `jax` interface and Catalyst JAX support.
  name: JAX
- description: PennyLane's `tf` interface for seamless integration with TensorFlow models.
  name: TensorFlow / Keras
- description: Default PennyLane interface for classical autodiff with NumPy.
  name: NumPy / Autograd
layout: provider
modified: '2026-05-25'
name: Xanadu
nav: Providers
network: true
overview: 'Xanadu is listed with 14 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Quantum Computing, Photonic Quantum, Quantum Machine Learning, Quantum Chemistry, and Differentiable Programming.


  Xanadu''s developer surface includes developer portal, documentation, getting-started guide, support, engineering blog, YouTube channel, release notes, and 30 more developer resources.'
random_paper: 8
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    - against: base
      contribution: 3.58
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 29.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 60.5
    discoverability: 62.5
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  open_source:
    applies: true
    score: 65.0
  previous_composite: 32.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/xanadu-ai/xanadu-ai-2026-09-02T171101.png
security:
- kind: domain-security
  name: Xanadu Domain Security
  slug: xanadu-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xanadu-ai
tags:
- Quantum Computing
- Photonic Quantum
- Quantum Machine Learning
- Quantum Chemistry
- Differentiable Programming
- PennyLane
- Open Source
- Compilers
- Simulator
- Continuous Variable
- Gaussian Boson Sampling
- Fault Tolerance
use_cases:
- description: Variational classifiers, quantum kernels, generative quantum models, hybrid quantum-classical neural networks.
  name: Quantum Machine Learning
- description: Molecular ground-state energies via VQE, differentiable Hartree-Fock, resource estimation for fault-tolerant electronic-structure algorithms.
  name: Quantum Chemistry
- description: Rapid prototyping of QAOA, amplitude estimation, quantum signal processing, and error-correction protocols.
  name: Quantum Algorithm Research
- description: Catalyst + Lightning-GPU / Lightning-Kokkos for scaling hybrid quantum-classical workloads on HPC clusters.
  name: Hybrid HPC Workloads
- description: PennyLane Codebook, demos, and datasets for university courses and self-directed learners.
  name: Quantum Education
- description: Cross-vendor execution and benchmarking via the plugin ecosystem (IBM, IonQ, Rigetti, AWS Braket, AQT, Quantinuum).
  name: Hardware Benchmarking
website: https://www.pennylane.ai/
---
