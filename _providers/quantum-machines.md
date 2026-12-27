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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 13
apis:
- description: Official Python SDK for the QUA pulse-level programming language. Provides the QuantumMachinesManager client, qua DSL (program, declare, play, measure, wait, save, stream_processing, math, casting, ra
  name: qm-qua Python SDK
  slug: qm-qua-python-sdk
- description: Cloud-hosted OPX simulator distributed as the qm-saas Python package. Allows developers to author and validate QUA programs without physical OPX hardware; mirrors the qm-qua client surface against a m
  name: qm-saas Cloud Simulator
  slug: qm-saas
- description: High-level libraries and reference experiments built over QUA. Covers superconducting, semiconductor, NV, and other qubit modalities with ready-to-run calibration scripts and example sequences.
  name: QUA Libraries (qua-libs)
  slug: qua-libs
- description: Toolbox of Python utilities for QUA experiments — analog filters, mixer calibration, plotting, calibration helpers, and integrations with common lab instruments. Distributed on PyPI as qualang-tools.
  name: py-qua-tools
  slug: py-qua-tools
- description: 'Framework for abstracting and managing quantum programming environments on top of QUA. Provides an object model for qubits, resonators, pulses, and configuration; serializes to JSON and generates QUA '
  name: Quantum Abstract Machine (QUAM)
  slug: quam
- description: Builder tool for generating QUAM state from hardware wiring and configuration inputs.
  name: QUAM Builder
  slug: quam-builder
- description: User-programmable calibration software for large-scale quantum computers. Orchestrates calibration graphs (calibration nodes and their dependencies) on top of QUA/QUAM.
  name: QUAlibrate
  slug: qualibrate
- description: TypeScript front-end web application for running and visualizing QUAlibrate calibration graphs.
  name: QUAlibrate App
  slug: qualibrate-app
- description: Core Python library that defines the calibration node and graph abstractions used by QUAlibrate.
  name: QUAlibrate Core
  slug: qualibrate-core
- description: Execution service that runs QUAlibrate calibration nodes and graphs.
  name: QUAlibrate Runner
  slug: qualibrate-runner
- description: Configuration management package for QUAlibrate deployments.
  name: QUAlibrate Config
  slug: qualibrate-config
- description: Collection of calibration graph building blocks (qubit spectroscopy, Rabi, T1, T2, readout calibration, etc.) for QUAlibrate.
  name: QUAlibration Libraries
  slug: qualibration-libs
- description: Interactive dashboards (Plotly Dash / Streamlit) for visualizing QUA experiment results and live data streams.
  name: QUA Dashboards
  slug: qua-dashboards
artifact_total: 14
common:
- group: auth
  href: https://artifacts.apis.io/quantum-machines/security/quantum-machines-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quantum-machines-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.quantum-machines.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.quantum-machines.co/latest/
- group: other
  title: ''
  type: QOP
  url: https://www.quantum-machines.co/products/qop/
- group: other
  title: ''
  type: OPX1000
  url: https://www.quantum-machines.co/products/opx1000/
- group: other
  title: ''
  type: OPXPlus
  url: https://www.quantum-machines.co/products/opx/
- group: other
  title: ''
  type: Octave
  url: https://www.quantum-machines.co/products/octave/
- group: other
  title: ''
  type: QUA
  url: https://docs.quantum-machines.co/latest/docs/Introduction/qua_overview/
- group: other
  title: ''
  type: QUAlibrate
  url: https://qua-platform.github.io/qualibrate/
- group: build
  title: ''
  type: PythonSDK
  url: https://pypi.org/project/qm-qua/
- group: other
  title: ''
  type: CloudSimulator
  url: https://pypi.org/project/qm-saas/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/qua-platform
- group: company
  title: ''
  type: Blog
  url: https://www.quantum-machines.co/blog/
- group: company
  title: ''
  type: News
  url: https://www.quantum-machines.co/news/
- group: other
  title: ''
  type: Customers
  url: https://www.quantum-machines.co/customers/
- group: company
  title: ''
  type: Partners
  url: https://www.quantum-machines.co/partners/
- group: other
  title: ''
  type: Company
  url: https://www.quantum-machines.co/about/
- group: company
  title: ''
  type: Careers
  url: https://www.quantum-machines.co/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.quantum-machines.co/contact/
- group: operate
  title: ''
  type: Support
  url: https://www.quantum-machines.co/support/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quantum-machines/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/QM_quantum
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@QuantumMachines
created: '2026-05-24'
description: Quantum Machines is a Tel Aviv, Israel-based quantum control company that builds the Quantum Orchestration Platform (QOP) — a unified hardware and software stack for controlling quantum processors at the pulse level. Its hardware portfolio centers on the OPX+ and OPX1000 controllers, which are built around a custom Pulse Processing Unit (PPU) architecture that executes classical control and real-time feedback alongside arbitrary waveform generation, with sub-microsecond classical-quantum round trips and 160 ns active reset latency. The platform is programmed in QUA, the company's domain-specific pulse-level language, exposed to developers through the qm-qua Python SDK and an extensive open-source ecosystem under the qua-platform GitHub organization (QUAlibrate, QUAM, qua-libs, py-qua-tools, qua-dashboards). Quantum Machines also ships peripheral hardware including the Octave up/down converter (to 18 GHz), QDAC-II ultra-low-noise DACs, QSwitch, QBox, and the QCage/QBoard/QFilter
  cryogenic line. The platform is qubit-modality agnostic, supporting superconducting, semiconductor spin, trapped-ion, neutral-atom, and color-center systems, and is used by university labs (MIT, Caltech, Harvard, Princeton, Weizmann) and quantum startups (Alice & Bob, Diraq, EeroQ). Quantum Machines has partnered with NVIDIA on the DGX Quantum hybrid quantum-classical compute platform and acquired the Delft-based QHarbor Bioscience team as a European R&D hub. Quantum Machines does not currently publish a public REST API, OpenAPI specification, or self-service developer signup; the QOP control surface is reached exclusively via the qm-qua Python SDK against an OPX/OPX1000 controller (hardware or qm-saas cloud simulator).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quantum-machines.png
layout: provider
modified: '2026-05-24'
name: Quantum Machines
nav: Providers
network: true
overview: 'Quantum Machines is listed with 13 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Quantum Computing, Quantum Control, Pulse Level Programming, QUA, and OPX.


  Quantum Machines'' developer surface includes documentation, GitHub presence, engineering blog, product news, support, YouTube channel, and 17 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 14.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.5
  coverage:
    artifact_dirs: 6
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 71.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
    - mena
    - middle-east
  previous_composite: 12.5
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
screenshot: https://apis.io/screenshots/quantum-machines/quantum-machines-2026-06-20T192413.png
security:
- kind: domain-security
  name: Quantum Machines Domain Security
  slug: quantum-machines-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: quantum-machines
tags:
- Quantum Computing
- Quantum Control
- Pulse Level Programming
- QUA
- OPX
- OPX1000
- QOP
- Quantum Orchestration Platform
- Pulse Processing Unit
- Real-time feedback
- Arbitrary Waveform Generation
- Superconducting Qubits
- Trapped Ions
- Neutral Atom
- Color Centers
- Cryogenic Electronics
- Hardware
- Israel
website: https://www.quantum-machines.co
---
