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
    agent_skills: partial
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
api_count: 8
apis:
- description: Aquila is QuEra's 256-qubit neutral-atom quantum computer, the first publicly accessible neutral-atom QPU. It runs Analog Hamiltonian Simulation (AHS) programs and is accessed programmatically through
  name: QuEra Aquila on AWS Braket
  slug: quera-aquila-aws-braket
- description: Gemini-class is QuEra's gate-model neutral-atom quantum computer with 260 Rubidium-87 physical qubits, all-to-all connectivity across two operational zones (storage and entanglement), and Dynamic Qubi
  name: QuEra Gemini Neutral-Atom Quantum Computer
  slug: quera-gemini-system
- description: Bloqade Analog (pip install bloqade-analog) is QuEra's Python SDK for writing, simulating, and submitting analog Hamiltonian programs to QuEra neutral-atom QPUs. It provides a hardware-first programmi
  name: Bloqade Analog Python SDK
  slug: bloqade-analog-sdk
- description: Bloqade Circuit is the gate-model eDSL component of the Bloqade family, built on the Bloqade Core eDSL infrastructure (Apache-2.0). It targets logical/gate-model programs for neutral-atom hardware suc
  name: Bloqade Circuit Python SDK
  slug: bloqade-circuit-sdk
- description: Bloqade.jl is QuEra's Julia package for quantum computation and quantum simulation based on the neutral-atom architecture. It is emulation-first, supporting large analog Hamiltonian simulations on CPU
  name: Bloqade.jl Julia SDK
  slug: bloqade-jl-sdk
- description: Kirin (Kernel Intermediate Representation Infrastructure) is QuEra's Python compiler framework that underpins the Bloqade Core and Bloqade Circuit eDSLs. It provides a typed IR for quantum kernels wit
  name: Kirin Kernel IR Infrastructure
  slug: kirin-ir
- description: 'tsim is QuEra''s open-source fast universal quantum circuit sampler for QEC based on ZX stabilizer rank decomposition. Released April 2026 alongside the paper "Tsim: Fast Universal Simulator for Quantu'
  name: tsim Universal QEC Simulator
  slug: tsim
- description: Bloqade Shuttle is the SDK for simulating and running neutral-atom programs with explicit atom movement; Bloqade Lanes is the atom-shuttle compiler for fixed-lane architectures; Bloqade Decoders provi
  name: Bloqade Shuttle and Lanes Compilation SDKs
  slug: bloqade-shuttle-lanes
artifact_total: 24
common:
- group: company
  title: ''
  type: Website
  url: https://quera.com
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/QuEraComputing/tsim/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/QuEraComputing/tsim/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/QuEraComputing/tsim/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/QuEraComputing/tsim/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/quera-computing/security/quera-computing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quera-computing-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.quera.com/
- group: docs
  title: Bloqade Documentation
  type: Documentation
  url: https://bloqade.quera.com/
- group: docs
  title: AWS Braket QPU Devices
  type: Documentation
  url: https://docs.aws.amazon.com/braket/latest/developerguide/braket-devices.html
- group: docs
  title: QuEra on AWS Braket
  type: Documentation
  url: https://aws.amazon.com/braket/quantum-computers/quera/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/QuEraComputing
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quera-computing-inc
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/QuEraComputing/QuEra-braket-examples
- group: build
  title: ''
  type: SDKs
  url: https://pypi.org/project/bloqade-analog/
- group: company
  title: bloqade-analog (Python)
  type: Blog
  url: https://www.quera.com/blog
- group: build
  title: Bloqade.jl (Julia)
  type: SDKs
  url: https://github.com/QuEraComputing/Bloqade.jl
- group: build
  title: bloqade-circuit (Python, gate-model)
  type: SDKs
  url: https://github.com/QuEraComputing/bloqade-circuit
- group: build
  title: Kirin Compiler IR
  type: SDKs
  url: https://github.com/QuEraComputing/kirin
- group: build
  title: tsim QEC simulator
  type: SourceCode
  url: https://github.com/QuEraComputing/tsim
- group: commercial
  title: AWS Braket Pricing (includes Aquila)
  type: Pricing
  url: https://aws.amazon.com/braket/pricing/
- group: operate
  title: ''
  type: Contact
  url: https://www.quera.com/contact
- group: company
  title: ''
  type: News
  url: https://www.quera.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://docs.quera.com
- group: commercial
  href: https://artifacts.apis.io/quera-computing/terms/quera-computing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/quera-computing-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/quera-computing/data-license/quera-computing-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/quera-computing-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/queracomputing/Agent-Skills
created: '2026-05-25T00:00:00.000Z'
description: QuEra Computing is a Boston-based neutral-atom quantum computing company (founded 2018) that operates Aquila, a 256-qubit Analog Hamiltonian Simulation QPU available publicly through Amazon Braket, and Gemini-class, a 260-qubit gate-model neutral-atom system used for fault-tolerant logical-qubit research with Harvard and MIT. QuEra has no native public REST API; developers submit programs to Aquila through the AWS Braket task API using QuEra's Bloqade SDKs (bloqade-analog for Python hardware submission, Bloqade.jl for Julia emulation, bloqade-circuit for gate-model programs), built on the Kirin compiler IR. Additional open-source tools include tsim (QEC circuit sampling), bloqade-shuttle, bloqade-lanes, and bloqade-decoders for the Dynamic Qubit Array compilation stack.
features:
- Aquila — 256-qubit neutral-atom Analog Hamiltonian Simulation QPU available on AWS Braket in us-east-1
- AWS Braket device ARN arn:aws:braket:us-east-1::device/qpu/quera/Aquila
- Aquila on-demand pricing $0.30 per task and $0.01 per shot through AWS Braket
- Gemini-class — 260-qubit gate-model neutral-atom system with Dynamic Qubit Array (DQA) shuttling and all-to-all connectivity
- Reported Gemini fidelities 99.9% (global 1-qubit), 99.7% (local 1-qubit), 99.2% (2-qubit), SPAM 99.7%
- Fault-tolerant magic-state distillation demonstrated on Gemini with Harvard and MIT (color codes d=3, d=5)
- Bloqade Analog Python SDK (pip install bloqade-analog) — hardware-first AHS submission to Aquila
- Bloqade.jl Julia SDK — emulation-first analog quantum simulation on CPU/GPU
- Bloqade Circuit + Bloqade Core — gate-model eDSL targeting Gemini-class hardware
- Kirin — Python kernel IR infrastructure powering the Bloqade eDSL family
- tsim — open-source ZX stabilizer-rank QEC circuit sampler (April 2026)
- Bloqade Shuttle, Bloqade Lanes, Bloqade Decoders — atom-shuttling compilation and QEC decoder integrations
- Premium Cloud Access program with priority bookings and direct QuEra scientist support
- On-premise deployment option for enterprise and national HPC sites
- No public QuEra-operated REST API — programmatic access is via AWS Braket task API and Bloqade SDKs
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quera-computing.png
layout: provider
modified: '2026-09-16'
name: QuEra Computing
nav: Providers
network: true
overview: 'QuEra Computing is listed with 8 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Quantum Computing, Neutral Atom, Analog Hamiltonian Simulation, AWS Braket, and Aquila.


  QuEra Computing''s developer surface includes developer portal, documentation, getting-started guide, engineering blog, pricing, product news, and 20 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    - against: base
      contribution: 2.64
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 23.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.48
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.1
    discoverability: 71.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  open_source:
    applies: true
    score: 50.0
  previous_composite: 24.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/quera-computing/quera-computing-2026-09-02T152638.png
security:
- kind: domain-security
  name: QuEra Computing Domain Security
  slug: quera-computing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quera-computing
tags:
- Quantum Computing
- Neutral Atom
- Analog Hamiltonian Simulation
- AWS Braket
- Aquila
- Gemini
- Fault Tolerance
- Quantum Error Correction
- Bloqade
- Hardware
- QPU
- Analog Quantum
- Rydberg
- Quantum SDK
- Scientific Computing
- High Performance Computing
- Research
website: https://quera.com
---
