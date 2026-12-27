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
- description: Populous does not expose a public API; the company provides architectural design services.
  name: Populous API
  slug: populous-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/populous/hosts/populous-hosts.yml
  title: ''
  type: Hosts
  url: hosts/populous-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://populous.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://populous.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://populous.com/news
- group: other
  title: ''
  type: Leadership
  url: https://populous.com/leadership
- group: auth
  href: https://artifacts.apis.io/populous/security/populous-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/populous-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://populous.com
created: '2026-12-17'
description: Populous is a global architectural design firm that creates stadiums, arenas, and event spaces worldwide. With a presence across four continents, they focus on delivering experiences that bring people together, emphasizing sustainability, digital innovation, and community impact. Their portfolio includes sports venues, cultural centers, and large‑scale public projects, and they provide consulting services across architecture, audiovisual, branding, and interior design.
image: https://populous.com/uploads/2024/05/MetaOG.jpg
layout: provider
modified: '2026-12-17'
name: Populous
nav: Providers
network: true
overview: Populous is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Architecture, Design, Sports, Sustainability, and Digital.
random_paper: 23
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.81
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: derived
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
security:
- kind: domain-security
  name: Populous Domain Security
  slug: populous-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: populous
tags:
- Architecture
- Design
- Sports
- Sustainability
- Digital
website: https://populous.com
---
