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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/psiquantum/security/psiquantum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/psiquantum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.psiquantum.com
- group: company
  title: ''
  type: About
  url: https://www.psiquantum.com/about
- group: other
  title: ''
  type: Technology
  url: https://www.psiquantum.com/technology
- group: other
  title: ''
  type: Research
  url: https://www.psiquantum.com/research
- group: other
  title: ''
  type: Applications
  url: https://www.psiquantum.com/applications
- group: other
  title: ''
  type: Software
  url: https://www.psiquantum.com/psiquantum-software
- group: other
  title: ''
  type: CircuitDesigner
  url: https://circuits.psiquantum.com
- group: other
  title: ''
  type: Bartiq
  url: https://github.com/PsiQ/bartiq
- group: docs
  title: ''
  type: BartiqDocs
  url: https://psiq.github.io/bartiq/
- group: other
  title: ''
  type: QREF
  url: https://github.com/PsiQ/qref
- group: docs
  title: ''
  type: QREFDocs
  url: https://psiq.github.io/qref/
- group: other
  title: ''
  type: CircuitHub
  url: https://github.com/PsiQ/circuit-hub
- group: build
  title: ''
  type: GitHub
  url: https://github.com/PsiQ
- group: company
  title: ''
  type: News
  url: https://www.psiquantum.com/news
- group: company
  title: ''
  type: PressMaterials
  url: https://www.psiquantum.com/press-materials
- group: company
  title: ''
  type: Careers
  url: https://www.psiquantum.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.psiquantum.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/psiquantum
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/PsiQuantum
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@psiquantum
created: '2026-05-24'
description: 'PsiQuantum is a Palo Alto, California photonic quantum computing company founded in 2016 by Jeremy O''Brien, Terry Rudolph, Pete Shadbolt, and Mark Thompson, building utility-scale, fault-tolerant quantum computers based on single-photon qubits at telecom wavelength. Its Omega chipset — a silicon photonic system integrating on-chip single-photon sources, superconducting nanowire single-photon detectors, barium-titanate optical switches, and low-loss fiber couplers — is manufactured on 300mm wafers at GlobalFoundries'' flagship fab in Malta, NY, leveraging mature semiconductor processes rather than exotic cryogenic fabrication. The company is constructing two utility- scale, million-qubit, fault-tolerant quantum computing sites: one at Moreton Bay, Queensland, Australia (in partnership with the Australian and Queensland governments) and one at the Illinois Quantum and Microelectronics Park in Chicago, Illinois (with additional R&D at PsiLabs in Daresbury, UK and assembly at
  PsiFactory in Milpitas, CA). PsiQuantum exposes a developer surface aimed at fault-tolerant quantum algorithm researchers: Construct, an enterprise platform for FTQC algorithm development, resource analysis, and training; Circuit Designer, a free web tool for prototyping and visualizing fault-tolerant quantum circuits; Circuit Hub, a shared library of `.circuit` files; and two open-source Python projects on GitHub — Bartiq, a symbolic quantum resource estimator that compiles subroutine-level costs to global T-gate, Toffoli, qubit, and circuit-volume estimates, and QREF, an open JSON-Schema-based format for representing quantum algorithms as hierarchical DAGs with a Pydantic validation library and a `qref-render` visualization tool. NVIDIA''s CUDA-Q is integrated into Construct for accelerated simulation. PsiQuantum does not currently publish a commercial cloud-access REST API, OpenAPI specification, or a general-purpose quantum-execution SDK comparable to those of gate-model quantum cloud
  providers — its public developer artifacts are confined to FTQC resource-estimation tooling and algorithm-design surfaces — and there is no public pricing or self-serve tier for the underlying quantum hardware.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/psiquantum.png
layout: provider
modified: '2026-05-24'
name: PsiQuantum
nav: Providers
network: true
overview: 'PsiQuantum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Quantum Computing, Photonic Quantum Computing, Fault-Tolerant Quantum Computing, FTQC, and Single Photon Qubits.


  PsiQuantum''s developer surface includes GitHub presence, product news, YouTube channel, and 18 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.85
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 3.9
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
screenshot: https://apis.io/screenshots/psiquantum/psiquantum-2026-06-20T192235.png
security:
- kind: domain-security
  name: PsiQuantum Domain Security
  slug: psiquantum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: psiquantum
tags:
- Quantum Computing
- Photonic Quantum Computing
- Fault-Tolerant Quantum Computing
- FTQC
- Single Photon Qubits
- Silicon Photonics
- Quantum Resource Estimation
- Quantum Algorithms
- Quantum Software
- Omega Chipset
- Construct
- Circuit Designer
- Bartiq
- QREF
- Semiconductors
- Hardware
website: https://www.psiquantum.com
---
