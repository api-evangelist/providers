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
- description: Tre provides mobile and broadband services; no public developer API is documented.
  name: Tre API
  slug: tre-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/tre-se/hosts/tre-se-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tre-se-hosts.yml
- group: other
  href: https://artifacts.apis.io/tre-se/vendors/tre-se-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tre-se-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://community.tre.se/site/terms
- group: operate
  title: ''
  type: Support
  url: https://www.tre.se/support
- group: company
  title: ''
  type: Newsroom
  url: https://www.tre.se/om-tre/kontakt/press
- group: auth
  href: https://artifacts.apis.io/tre-se/security/tre-se-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tre-se-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tre.se/
- group: commercial
  href: https://artifacts.apis.io/tre-se/terms/tre-se-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tre-se-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tre-se/eligibility/tre-se-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tre-se-eligibility.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://community.tre.se/mcp
  - status: 200
    url: https://tre.se/
  reason: no-developer-program
  state: none
created: '2026-10-15'
description: Tre (Hi3G) is one of Sweden’s largest mobile network operators, offering mobile phone plans, broadband internet, and a range of connected devices. With over 3 million customers, Tre focuses on delivering fast 5G connectivity, flexible contracts, and innovative services for both private and business users. The company emphasizes sustainability, customer support, and digital self‑service through its website and mobile apps, positioning itself as a modern telecom provider in the Nordic market.
image: https://images.ctfassets.net/vsfvlfn4iu1r/6CrBntjqHR0844goIlAgnQ/52a48dffea128125e0395077dc165fe6/tre_hero_desktop_3840x1280_1.jpg
layout: provider
modified: '2026-10-15'
name: Tre (Hi3G)
nav: Providers
network: true
overview: 'Tre (Hi3G) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Tre (Hi3G)''s developer surface includes support and 8 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 8.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.87
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tre-se/tre-se-2026-11-03T145041.png
security:
- kind: domain-security
  name: Tre (Hi3G) Domain Security
  slug: tre-se-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tre-se
tags:
- Company
website: https://tre.se/
---
