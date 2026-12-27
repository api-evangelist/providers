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
- description: API reference for NeuReality (now Unconventional AI)
  name: NeuReality API
  slug: neureality-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/neureality/hosts/neureality-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neureality-hosts.yml
- group: other
  href: https://artifacts.apis.io/neureality/vendors/neureality-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neureality-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unconv-ai/
- group: company
  title: ''
  type: Blog
  url: https://unconv.ai/blog/introducing-unconventional-ai
- group: auth
  href: https://artifacts.apis.io/neureality/security/neureality-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neureality-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.neureality.ai
coverage:
  checked: '2026-12-17'
  detail: Documentation site renders via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 0
    url: https://unconv.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: NeuReality, now part of Unconventional AI, focuses on groundbreaking AI inference technology that leverages analog circuits, dynamical systems, and neuroscience-inspired architectures to achieve biology‑scale energy efficiency. The company’s research spans 4‑dimensional computing, sparsity‑driven neural co‑evolution, and novel instruction set architectures for dynamical hardware, aiming to accelerate AI compute efficiency by up to 1,000×. Recent announcements detail acquisitions, grant programs, and open‑source model releases, underscoring NeuReality’s role in advancing physical substrate AI.
image: https://cdn.sanity.io/images/5tws6zxb/production/c43c722ce08974e51a49f47e0add7aabb936370f-1200x630.jpg
layout: provider
modified: '2026-12-16'
name: NeuReality
nav: Providers
network: true
overview: 'NeuReality is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Inference, Analog Computing, Dynamical Systems, and Neuroscience.


  NeuReality''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.88
      facet: regulatory
      mean: 15.1
      score: 2.6
      weight: 0.15
    base: 6.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.92
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: NeuReality Domain Security
  slug: neureality-domain-security
  summary_line: TLSv1.3 · DMARC
slug: neureality
tags:
- Artificial Intelligence
- Inference
- Analog Computing
- Dynamical Systems
- Neuroscience
website: https://www.neureality.ai
---
