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
- description: API information referenced from Komatsu developer portal. No machine-readable contract discovered.
  name: Komatsu API
  slug: api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/komatsu/hosts/komatsu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/komatsu-hosts.yml
- group: other
  href: https://artifacts.apis.io/komatsu/vendors/komatsu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/komatsu-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.komatsu.com/en-us/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.komatsu.com/en-us/privacy-statement
- group: company
  title: ''
  type: Newsroom
  url: https://www.komatsu.com/en-us/newsroom
- group: auth
  href: https://artifacts.apis.io/komatsu/security/komatsu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/komatsu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.komatsu.com/
- group: company
  title: ''
  type: Blog
  url: https://www.komatsu.com/en-us/blog/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 200
    url: https://www.komatsu.com/api/graphql
  - status: 200
    url: https://www.komatsu.com/
  reason: partner-login
  state: gated
created: '2026-11-13'
description: Through manufacturing, technology and service innovation with a reputation for unmatched quality, reliability, insights and support, Komatsu works as a partner to create lasting value for your business. As a global leader in construction, mining and industrial equipment, Komatsu delivers a broad portfolio of machines, components and services to meet the needs of customers worldwide.
image: https://www.komatsu.com/content/dam/komatsu/photos-images/miscellaneous/Open-Graph-Default.png
layout: provider
modified: '2026-11-13'
name: Komatsu
nav: Providers
network: true
overview: 'Komatsu is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Mining, Industrial Equipment, and Heavy Machinery.


  Komatsu''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.09
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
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
screenshot: https://apis.io/screenshots/komatsu/komatsu-2026-12-08T223253.png
security:
- kind: domain-security
  name: Komatsu Domain Security
  slug: komatsu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: komatsu
tags:
- Company
- Construction
- Mining
- Industrial Equipment
- Heavy Machinery
website: https://www.komatsu.com/
---
