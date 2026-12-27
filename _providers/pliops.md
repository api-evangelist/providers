---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/pliops/security/pliops-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pliops-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pliops.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pliops
- group: build
  href: https://artifacts.apis.io/pliops/packages/pliops-packages.yml
  title: ''
  type: Packages
  url: packages/pliops-packages.yml
- group: agent
  href: https://artifacts.apis.io/pliops/llms/pliops-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pliops-llms.txt
- group: commercial
  href: https://artifacts.apis.io/pliops/plans/pliops-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pliops-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pliops/rate-limits/pliops-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pliops-rate-limits.yml
coverage:
  checked: '2026-08-26'
  detail: Pliops sells a PCIe accelerator card whose only programmable surface is a host-side C/C++ library shipped under a sales/evaluation agreement (demo@pliops.com) — api., docs. and developer.pliops.com all fail to resolve, the github.com/pliops org holds only forks of vllm and fio, no "pliops" package exists in npm/PyPI/RubyGems/crates.io, and the company was absorbed by Astera Labs in February 2026.
  evidence:
  - status: 0
    url: https://developer.pliops.com/
  - status: 0
    url: https://api.pliops.com/
  - status: 200
    url: https://github.com/pliops
  - status: 202
    url: https://pliops.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'Pliops is an Israeli data-acceleration semiconductor company, founded in 2017 and headquartered in Ramat Gan, that builds the Extreme Data Processor (XDP) — a low-profile PCIe accelerator card that offloads storage and key-value data-path work from server CPUs. Its software surface is delivered as host libraries rather than as a web API: XDP-AccelKV and XDP-Rocks expose a RocksDB-API-compatible key-value engine (the "storelib" shared library) used as a drop-in under MySQL/MyRocks, Redis, KVRocks, TiDB, Kafka and Spark, and XDP LightningAI extends the same acceleration to GenAI KV-cache offload for vLLM-based inference. Pliops raised roughly $205M from investors including Intel Capital, NVIDIA, AMD, SoftBank Ventures Asia and Western Digital, and was acquired by Astera Labs in February 2026, which took certain assets, IP and about half the staff into a new Israeli R&D center. Pliops has never operated a public developer program: there is no developer portal, no public API reference,
  no published OpenAPI or other machine-readable contract, and no published SDK in any package registry — product and library access runs through a sales/evaluation conversation.'
image: https://avatars.githubusercontent.com/u/74628350?v=4
layout: provider
modified: '2026-08-26'
name: Pliops
nav: Providers
network: true
overview: Pliops is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Hardware, Data Infrastructure, and Storage.
plans:
- name: Pliops Plans Pricing
  plan_count: 0
  slug: pliops-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Pliops Rate Limits
  slug: pliops-rate-limits
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.05
  coverage:
    artifact_dirs: 8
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
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pliops/pliops-2026-10-11T191416.png
security:
- kind: domain-security
  name: Pliops Domain Security
  slug: pliops-domain-security
  summary_line: TLSv1.3
slug: pliops
tags:
- Company
- Semiconductors
- Hardware
- Data Infrastructure
- Storage
- Key-Value Store
- Data Acceleration
- Artificial Intelligence
- Israel
website: https://pliops.com/
---
