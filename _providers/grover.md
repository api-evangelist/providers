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
- group: company
  title: ''
  type: Website
  url: https://www.grover.com/
- group: company
  title: ''
  type: Blog
  url: https://www.grover.com/us-en/blog
- group: operate
  title: ''
  type: Support
  url: https://service.grover.com/hc/en
- group: start
  title: ''
  type: GettingStarted
  url: https://www.grover.com/us-en/how-it-works
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.grover.com/us-en/g-about/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.grover.com/us-en/g-about/terms-and-conditions
- group: auth
  href: https://artifacts.apis.io/grover/security/grover-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grover-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/grover/terms/grover-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/grover-terms-of-service.yml
created: '2026-07-17'
description: Grover is a Berlin-based consumer technology rental and subscription company that lets people rent smartphones, laptops, gaming consoles, cameras, smart home devices, and audio gear on flexible monthly plans ranging from one to twenty-four-plus months. With more than 500,000 active renters across the United States, Germany, Austria, Spain, and the Netherlands, Grover positions flexible tech access as a circular, subscription-based alternative to ownership, refurbishing and recirculating returned devices for resale. Grover is a consumer-facing service and does not currently publish a public developer portal or API; this profile captures its public identity and web properties for the API Evangelist network.
image: https://www.grover.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: Grover
nav: Providers
network: true
overview: 'Grover is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Electronics, Rentals, Subscription, and Circular Economy.


  Grover''s developer surface includes engineering blog, support, getting-started guide, and 5 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.14
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 12.1
  provenance: null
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
screenshot: https://apis.io/screenshots/grover/grover-2026-07-25T220357.png
security:
- kind: domain-security
  name: Grover Domain Security
  slug: grover-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: grover
tags:
- Company
- Consumer Electronics
- Rentals
- Subscription
- Circular Economy
- Technology
- E-Commerce
website: https://www.grover.com/
---
