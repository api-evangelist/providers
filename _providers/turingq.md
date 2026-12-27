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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: DeepQuantum is TuringQ's open-source programming framework for quantum machine learning and photonic quantum computing, distributed as the `deepquantum` Python package on PyPI and integrated with PyTo
  name: DeepQuantum
  slug: deepquantum
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/turingq/changelog/turingq-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/turingq-changelog.yml
- group: design
  href: https://artifacts.apis.io/turingq/lifecycle/turingq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/turingq-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/turingq/hosts/turingq-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/turingq-hosts.yml
- group: build
  href: https://artifacts.apis.io/turingq/packages/turingq-packages.yml
  title: ''
  type: SDKs
  url: packages/turingq-packages.yml
- group: build
  href: https://artifacts.apis.io/turingq/packages/turingq-packages.yml
  title: ''
  type: Packages
  url: packages/turingq-packages.yml
- group: auth
  href: https://artifacts.apis.io/turingq/security/turingq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turingq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.turingq.com
- group: company
  title: ''
  type: Blog
  url: https://www.turingq.com/newsinformation
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/turingq
coverage:
  checked: '2026-12-25'
  detail: TuringQ ships the DeepQuantum Python SDK (Sphinx docs at dqapi.turingq.com) and a login-gated quantum computing cloud platform at cloud.turingq.com, but publishes no machine-readable REST / event / RPC contract — no OpenAPI, AsyncAPI, GraphQL schema, .proto or WSDL is served on turingq.com, dqapi.turingq.com, cloud.turingq.com, deepquantum.turingq.com, gateway-pro.turingq.com or the TuringQ GitHub organization, and no public developer portal or API reference page exists outside the Python library docs.
  evidence:
  - status: 200
    url: https://dqapi.turingq.com/
  - status: 200
    url: https://deepquantum.turingq.com/
  - status: 200
    url: https://cloud.turingq.com/
  - status: 404
    url: https://api.turingq.com/
  - status: 404
    url: https://developer.turingq.com/
  - status: 404
    url: https://gateway-pro.turingq.com/openapi.json
  - status: 200
    url: https://api.github.com/orgs/TuringQ/repos
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: TuringQ (图灵量子; legal entity Shanghai TuringQ Intelligent Computing Quantum Technology Co., Ltd. / 上海图灵智算量子科技股份有限公司) is a Shanghai-based photonic chip and quantum computing company founded in 2021 by Professor Jin Xianmin, with technology originating from Shanghai Jiao Tong University's Integrated Quantum Information Technology (IQIT) research center. The company designs and manufactures thin-film lithium niobate (LNOI) and femtosecond-laser-direct-write three-dimensional photonic chips, and builds a software-plus-hardware product line that includes the TuringQ Gen1 and Gen2 commercial research-grade optical quantum computers, the Quantuminspire solver, the QuantumOptimus (量擎) quantum computing development platform, the DeepQuantum programming framework for quantum machine learning and photonic quantum computing, and quantum encryption chips. Solutions target quantum intelligent computing centers, quantum education, financial technology, biomedicine, quantum security, and smart
  transportation.
layout: provider
modified: '2026-12-25'
name: TuringQ
nav: Providers
network: true
overview: 'TuringQ is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quantum Computing, Photonic Chips, Photonic Integrated Circuits, and Quantum Hardware.


  TuringQ''s developer surface includes changelog, engineering blog, and 7 more developer resources.'
plans:
- name: TuringQ Plans Pricing
  plan_count: 0
  slug: turingq-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: TuringQ Rate Limits
  slug: turingq-rate-limits
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 9.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.64
  coverage:
    artifact_dirs: 13
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 19.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TuringQ Domain Security
  slug: turingq-domain-security
  summary_line: no transport/DNS hardening detected
slug: turingq
tags:
- Company
- Quantum Computing
- Photonic Chips
- Photonic Integrated Circuits
- Quantum Hardware
- Quantum Software
- Quantum Cryptography
- Semiconductors
- Research
- China
website: https://www.turingq.com
---
