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
  href: https://artifacts.apis.io/locationmind/hosts/locationmind-hosts.yml
  title: ''
  type: Hosts
  url: hosts/locationmind-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://locationmind.com/technology/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://locationmind.com/privacypolicy/
- group: company
  title: ''
  type: Newsroom
  url: https://locationmind.com/news/
- group: auth
  href: https://artifacts.apis.io/locationmind/security/locationmind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/locationmind-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://locationmind.com
coverage:
  checked: '2026-12-06'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the provider's API host.
  evidence:
  - status: 0
    url: https://api.locationmind.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: LocationMind株式会社 is a Tokyo‑University‑spun‑out venture specializing in spatial data analytics and location‑based AI. The company provides big‑data processing, predictive modeling, and secure positioning services for transportation, urban planning, and enterprise logistics. Their platform ingests massive human‑mobility datasets to deliver insights, visualizations, and forecasting tools for public and private sector clients.
image: https://locationmind.com/wp-content/themes/lm202006/assets/img/common/ogp.jpg
layout: provider
modified: '2026-12-06'
name: LocationMind株式会社
nav: Providers
network: true
overview: LocationMind株式会社 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Location Data, Artificial Intelligence, Analytics, and Mobility.
random_paper: 1
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 7.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.28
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
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.3
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/locationmind/locationmind-2026-12-08T225136.png
security:
- kind: domain-security
  name: LocationMind株式会社 Domain Security
  slug: locationmind-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: locationmind
tags:
- Company
- Location Data
- Artificial Intelligence
- Analytics
- Mobility
website: https://locationmind.com
---
