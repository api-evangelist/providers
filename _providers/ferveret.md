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
- group: other
  href: https://artifacts.apis.io/ferveret/hosts/ferveret-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ferveret-hosts.yml
- group: other
  href: https://artifacts.apis.io/ferveret/vendors/ferveret-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ferveret-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.ferveret.com/news/the-digital-age-a-new-industrial-revolution
- group: auth
  href: https://artifacts.apis.io/ferveret/security/ferveret-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ferveret-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ferveret.com
- group: company
  title: ''
  type: AboutUs
  url: https://www.ferveret.com/about-us
- group: operate
  title: ''
  type: Contact
  url: https://www.ferveret.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ferveret.com/privacy-policy
coverage:
  checked: '2026-12-16'
  detail: Ferveret offers hardware cooling solutions and does not expose a public API.
  evidence:
  - status: 0
    url: https://api.ferveret.com/openapi.json
  reason: tenant-only
  state: none
created: '2026-12-16'
description: Ferveret provides adaptive phase cooling solutions for data centers, enabling up to 98% of power to be used for compute rather than cooling. Their liquid cooling technology reduces energy waste and improves sustainability for AI workloads. Founded with Y‑Combinator backing, Ferveret targets high‑performance computing environments, offering modular, efficient cooling systems that integrate with existing infrastructure.
image: https://cdn.prod.website-files.com/68e8bcd9e754b0a3e68caf56/69494b3f5a8552a0b3a80f64_Bubbles.webp
layout: provider
modified: '2026-12-16'
name: Ferveret
nav: Providers
network: true
overview: Ferveret is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Technology, Cooling, Data Center, Artificial Intelligence, and Sustainable.
random_paper: 27
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 15.1
      score: 6.0
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.34
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 5.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ferveret Domain Security
  slug: ferveret-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ferveret
tags:
- Technology
- Cooling
- Data Center
- Artificial Intelligence
- Sustainable
website: https://www.ferveret.com
---
