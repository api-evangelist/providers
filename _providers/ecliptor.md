---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/ecliptor/authentication/ecliptor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ecliptor-authentication.yml
- group: other
  href: https://artifacts.apis.io/ecliptor/hosts/ecliptor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ecliptor-hosts.yml
- group: other
  href: https://artifacts.apis.io/ecliptor/vendors/ecliptor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ecliptor-vendors.yml
- group: build
  href: https://artifacts.apis.io/ecliptor/packages/ecliptor-packages.yml
  title: ''
  type: SDKs
  url: packages/ecliptor-packages.yml
- group: build
  href: https://artifacts.apis.io/ecliptor/packages/ecliptor-packages.yml
  title: ''
  type: Packages
  url: packages/ecliptor-packages.yml
- group: auth
  href: https://artifacts.apis.io/ecliptor/security/ecliptor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecliptor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ecliptor.ai
- group: start
  title: ''
  type: Login
  url: https://app.ecliptor.ai/
created: '2026-12-15'
description: Ecliptor is a San Francisco startup founded in 2023 by Andre Fu (CEO) and Nanki Grewal (CTO) and backed by Y Combinator (Winter 2024 batch). Its Y Combinator listing describes it in one line, "AI and Embeddings", and third-party profiles describe an AI-powered go-to-market and customer-engagement product for developer tools. As of 2026-12-15 the public site at ecliptor.ai shows only a coming-soon page, and the product application at app.ecliptor.ai is behind a PropelAuth login. No public API, developer docs or reference has been published.
layout: provider
modified: '2026-12-15'
name: Ecliptor
nav: Providers
network: true
overview: 'Ecliptor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Embeddings, Developer Tools, and Go-To-Market.


  Ecliptor''s developer surface includes authentication and 7 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 10.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.4
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ecliptor Authentication
  slug: ecliptor-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ecliptor Domain Security
  slug: ecliptor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ecliptor
tags:
- Company
- Artificial Intelligence
- Embeddings
- Developer Tools
- Go-To-Market
- Y Combinator
website: https://ecliptor.ai
---
