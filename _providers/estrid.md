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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/estrid/llms/estrid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/estrid-llms.txt
- group: agent
  href: https://artifacts.apis.io/estrid/well-known/estrid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/estrid-well-known.yml
- group: other
  href: https://artifacts.apis.io/estrid/hosts/estrid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/estrid-hosts.yml
- group: other
  href: https://artifacts.apis.io/estrid/vendors/estrid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/estrid-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://estrid.com/pages/press
- group: auth
  href: https://artifacts.apis.io/estrid/security/estrid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/estrid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://estrid.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://estrid.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://estrid.com/policies/terms-of-service
- group: company
  title: ''
  type: AboutUs
  url: https://estrid.com/pages/about-us
- group: operate
  title: ''
  type: ContactUs
  url: https://estrid.com/pages/contact-us
- group: company
  title: ''
  type: Careers
  url: https://estrid.com/pages/careers
- group: company
  title: ''
  type: Blog
  url: https://estrid.com/blogs/shaving-tricks
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://estrid.com/api/graphql
  - status: null
    url: https://estrid.com/api/mcp
  - status: 401
    url: https://data.estrid.com/mcp
  - status: 200
    url: https://estrid.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: partner-login
  state: gated
created: '2026-12-01'
description: Estrid is a subscription-based personal care brand offering razor and deodorant products for women, men, and anyone. The company provides a flexible subscription model that allows customers to customize product sets, pause or cancel at any time, and receive free shipping. Estrid emphasizes sustainability with recyclable packaging and a 100% money‑back guarantee, aiming to simplify grooming routines through an online storefront and a mobile app.
image: http://estrid.com/cdn/shop/files/thumnail_bedroomfloor.jpg?v=1769505025
layout: provider
modified: '2026-12-01'
name: Estrid
nav: Providers
network: true
overview: 'Estrid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Personal Care, Subscription, Grooming, and E-Commerce.


  Estrid''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.75
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/estrid/estrid-2026-12-08T204255.png
security:
- kind: domain-security
  name: Estrid Domain Security
  slug: estrid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: estrid
tags:
- Company
- Personal Care
- Subscription
- Grooming
- E-Commerce
website: https://estrid.com/
---
