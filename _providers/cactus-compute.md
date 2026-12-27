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
api_count: 1
apis:
- description: API for Cactus Compute edge AI models
  name: Cactus Compute API
  slug: cactus-compute-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/cactus-compute/llms/cactus-compute-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cactus-compute-llms.txt
- group: other
  href: https://artifacts.apis.io/cactus-compute/hosts/cactus-compute-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cactus-compute-hosts.yml
- group: other
  href: https://artifacts.apis.io/cactus-compute/vendors/cactus-compute-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cactus-compute-vendors.yml
- group: build
  href: https://artifacts.apis.io/cactus-compute/packages/cactus-compute-packages.yml
  title: ''
  type: SDKs
  url: packages/cactus-compute-packages.yml
- group: build
  href: https://artifacts.apis.io/cactus-compute/packages/cactus-compute-packages.yml
  title: ''
  type: Packages
  url: packages/cactus-compute-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.cactuscompute.com/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cactus-compute
- group: auth
  href: https://artifacts.apis.io/cactus-compute/security/cactus-compute-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cactus-compute-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cactuscompute.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cactuscompute.com/docs
- group: company
  title: ''
  type: Blog
  url: https://cactuscompute.com/blog
- group: other
  title: ''
  type: Research
  url: https://cactuscompute.com/research
created: '2026-12-13'
description: Cactus Compute builds sub‑30 MB foundation models that run locally on tiny devices such as smartphones, wearables, AR glasses, smart homes, robots, automotive systems, laptops, game consoles, TVs and microcontrollers. Their on‑device AI inference engine delivers agents, voice and vision capabilities with 2‑bit quantization and up to 4k tokens per second, while providing automatic cloud fallback when needed. Backed by Y‑Combinator, the company focuses on edge AI for low‑power, low‑memory environments.
layout: provider
modified: '2026-12-13'
name: Cactus Compute
nav: Providers
network: true
overview: 'Cactus Compute is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Edge Computing, Foundation Models, and On-Device Inference.


  Cactus Compute''s developer surface includes signup flow, documentation, engineering blog, and 9 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.3
      facet: regulatory
      mean: 17.9
      score: 2.6
      weight: 0.15
    base: 12.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 60.7
    operational_transparency: 4.8
  previous_composite: 10.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 2.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cactus Compute Domain Security
  slug: cactus-compute-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cactus-compute
tags:
- Company
- Artificial Intelligence
- Edge Computing
- Foundation Models
- On-Device Inference
website: https://www.cactuscompute.com/
---
