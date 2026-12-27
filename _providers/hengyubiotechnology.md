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
  href: https://artifacts.apis.io/hengyubiotechnology/hosts/hengyubiotechnology-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hengyubiotechnology-hosts.yml
- group: other
  href: https://artifacts.apis.io/hengyubiotechnology/vendors/hengyubiotechnology-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hengyubiotechnology-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hengyubiotechnology/security/hengyubiotechnology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hengyubiotechnology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/hengyubiotechnology
coverage:
  checked: '2026-12-03'
  detail: No company website or developer portal was found; only a trading venue listing exists.
  evidence:
  - status: 403
    url: https://equityzen.com/company/hengyubiotechnology
  reason: no-developer-program
  state: none
created: '2026-12-03'
description: Hengyubiotechnology is a biotechnology company focused on developing advanced genetic engineering solutions for agricultural and environmental applications. The firm aims to innovate in plant genome editing, microbial bio‑factories, and sustainable bioprocesses, partnering with research institutions and industry stakeholders to bring cutting‑edge biotech products to market. While currently in early stages, Hengyubiotechnology is building a platform for scalable, precise DNA modifications to improve crop yields, resilience, and reduce reliance on chemical inputs.
layout: provider
modified: '2026-12-03'
name: Hengyubiotechnology
nav: Providers
network: true
overview: Hengyubiotechnology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 14
score:
  band: minimal
  composite: 1.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.64
  coverage:
    artifact_dirs: 5
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 1.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hengyubiotechnology/hengyubiotechnology-2026-12-08T214409.png
security:
- kind: domain-security
  name: Hengyubiotechnology Domain Security
  slug: hengyubiotechnology-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hengyubiotechnology
tags:
- Company
website: https://equityzen.com/company/hengyubiotechnology
---
