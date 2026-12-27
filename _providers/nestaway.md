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
- description: API reference not publicly documented; attempts to locate OpenAPI spec returned 404 and the website is a JavaScript-rendered application.
  name: Nestaway API
  slug: nestaway-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/nestaway/hosts/nestaway-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nestaway-hosts.yml
- group: other
  href: https://artifacts.apis.io/nestaway/vendors/nestaway-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nestaway-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nestaway/security/nestaway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nestaway-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nestaway.com
coverage:
  checked: '2026-12-16'
  detail: Main website returns a JavaScript-rendered page with no accessible OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.nestaway.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: Nestaway is a rental platform that connects tenants with landlords, offering fully-furnished apartments, shared rooms, and houses across multiple cities. The service provides a seamless online experience for searching, booking, and managing rentals, with features such as flexible lease terms, verified listings, and integrated payment processing. Nestaway aims to simplify the rental market for both renters and property owners, leveraging technology to streamline communication and transactions.
image: https://www.nestaway.com/images/logo400X300.jpg
layout: provider
modified: '2026-12-16'
name: Nestaway
nav: Providers
network: true
overview: Nestaway is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Rentals, Marketplace, and PropTech.
random_paper: 36
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.29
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nestaway Domain Security
  slug: nestaway-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nestaway
tags:
- Company
- Real Estate
- Rentals
- Marketplace
- PropTech
website: https://www.nestaway.com
---
