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
  href: https://artifacts.apis.io/atom-computing/security/atom-computing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atom-computing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atom-computing.com
- group: other
  title: ''
  type: Product
  url: https://atom-computing.com/ac1000/
- group: other
  title: ''
  type: Technology
  url: https://atom-computing.com/quantum-computing-technology/
- group: company
  title: ''
  type: About
  url: https://atom-computing.com/about/
- group: company
  title: ''
  type: News
  url: https://atom-computing.com/news-resources/
- group: other
  title: ''
  type: TechPerspectives
  url: https://atom-computing.com/tech-perspectives/
- group: company
  title: ''
  type: Careers
  url: https://atom-computing.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://atom-computing.com/contact/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/atom-computing
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/atom-computing
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/atom_computing
created: '2026-05-24'
description: Atom Computing is a Berkeley, California neutral-atom quantum computing company building large-scale, gate-based quantum computers using optically-trapped Ytterbium-171 nuclear-spin qubits. Founded in 2018 by Ben Bloom, the company became the first in the industry to exceed 1,000 qubits in a gate-based quantum computer with its second-generation platform in October 2023 (1,180 qubits across 1,225 sites). Its current commercial product, AC1000, is a universal gate-based, on-premises quantum computing system with 1,200+ physical qubits, all-to-all connectivity, mid-circuit measurement with qubit reuse and reset, real-time conditional branching, and better-than-threshold fidelities (>99.9% single-qubit, >99.6% two-qubit, >99.8% SPAM). The platform is programmable via OpenQASM and QIR (Quantum Intermediate Representation) and ships with a 20-qubit classical emulator. In January 2025 Atom Computing and Microsoft announced an on-premises 50-logical-qubit system (Magne), with additional
  strategic collaborations across Cisco (networked/distributed quantum, March 2026), NVIDIA NVQLink integration (March 2026), and a Letter of Intent for $100M from the U.S. Department of Commerce (May 2026). The commercial model centers on enterprise and national-lab on-premises system sales and partnerships; there is no public cloud API or self-serve developer portal — programmatic access is via the standard OpenQASM/QIR toolchains targeting customer-deployed AC1000 hardware.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/atom-computing.png
layout: provider
modified: '2026-05-24'
name: Atom Computing
nav: Providers
network: true
overview: 'Atom Computing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Quantum Computing, Neutral Atom, Gate-Based Quantum, Logical Qubits, and Error Correction.


  Atom Computing''s developer surface includes product news, GitHub presence, and 10 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.52
  coverage:
    artifact_dirs: 6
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
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atom-computing/atom-computing-2026-06-20T172530.png
security:
- kind: domain-security
  name: Atom Computing Domain Security
  slug: atom-computing-domain-security
  summary_line: TLSv1.3 · DMARC
slug: atom-computing
tags:
- Quantum Computing
- Neutral Atom
- Gate-Based Quantum
- Logical Qubits
- Error Correction
- Fault Tolerance
- OpenQASM
- QIR
- On-Premises
- Hardware
- Research
website: https://atom-computing.com
---
