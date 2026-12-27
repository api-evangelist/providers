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
- description: Public API for Picnic services (no machine-readable contract found)
  name: Picnic API
  slug: picnic-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/picnic-app/security/picnic-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/picnic-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/picnic-app/well-known/picnic-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/picnic-app-security.txt
- group: agent
  href: https://artifacts.apis.io/picnic-app/well-known/picnic-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/picnic-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/picnic-app/hosts/picnic-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/picnic-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/picnic-app/vendors/picnic-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/picnic-app-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://picnic.app/nl/Privacyverklaring
- group: auth
  href: https://artifacts.apis.io/picnic-app/security/picnic-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/picnic-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/picnic-app/security/picnic-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/picnic-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://picnic.app
created: '2026-12-14'
description: Picnic App is a Dutch online grocery delivery service that operates a mobile‑first supermarket on wheels. Customers order groceries through the Picnic app or website, and the company delivers them for free to a nearby delivery hub, where shoppers pick up their orders. The service emphasizes low prices, sustainable packaging, and a curated selection of fresh produce, pantry staples, and specialty items, catering primarily to households in the Netherlands.
image: https://d2jxuf8ovdiw8x.cloudfront.net/uploads/sites/18/2020/11/Picnic-Social-Share-Image.png
layout: provider
modified: '2026-12-14'
name: Picnic App
nav: Providers
network: true
overview: Picnic App is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Grocery, Delivery, E-Commerce, Mobile App, and Netherlands.
random_paper: 36
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 10.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.99
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 76.8
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Picnic App Domain Security
  slug: picnic-app-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Picnic App Vulnerability Disclosure
  slug: picnic-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: picnic-app
tags:
- Grocery
- Delivery
- E-Commerce
- Mobile App
- Netherlands
website: https://picnic.app
---
