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
  href: https://artifacts.apis.io/cayena/hosts/cayena-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cayena-hosts.yml
- group: other
  href: https://artifacts.apis.io/cayena/vendors/cayena-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cayena-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cayena/security/cayena-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cayena-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cayena.com/
- group: company
  title: ''
  type: Blog
  url: https://cayena.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cayena.com/politica-de-privacidade
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cayena.com/termos-de-uso
coverage:
  checked: '2026-12-19'
  detail: The main site renders only a JavaScript shell and no machine‑readable API documentation is available.
  evidence:
  - status: 200
    url: https://cayena.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Cayena is a Brazilian B2B technology company operating an e-procurement marketplace and embedded-fintech platform for the food-service industry. It connects restaurants, bars, hotels, and other food-service buyers with food, beverage, and supply distributors, streamlining ordering, catalog discovery, and fulfillment while layering in payments and short-term credit (buy-now-pay-later) so operators can purchase supplies and defer payment. Headquartered in Sao Paulo, Cayena is backed by venture investors including Canaan Partners. This API Evangelist profile was surfaced as a portfolio company lead; no public developer API, OpenAPI, or developer portal has been confirmed for Cayena at the time of enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cayena.png
layout: provider
modified: '2026-07-18'
name: Cayena
nav: Providers
network: true
overview: 'Cayena is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, B2B, Food and Beverage, and E-Commerce.


  Cayena''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.08
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.9
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 2.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cayena/cayena-2026-10-11T102756.png
security:
- kind: domain-security
  name: Cayena Domain Security
  slug: cayena-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cayena
tags:
- Company
- Marketplace
- B2B
- Food and Beverage
- E-Commerce
- Fintech
- Payments
- Supply Chain
- Procurement
- Restaurant
- Brazil
website: https://cayena.com/
---
