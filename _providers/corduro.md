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
  url: https://www.corduro.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.corduro.com/products-services/developer-tools.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.corduro.com/resources/plans-pricing.html
- group: operate
  title: ''
  type: Support
  url: https://www.corduro.com/resources/contact-us.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/corduro
- group: auth
  title: ''
  type: Compliance
  url: https://www.corduro.com/resources/about-us.html
- group: design
  href: https://artifacts.apis.io/corduro/conformance/corduro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corduro-conformance.yml
- group: auth
  href: https://artifacts.apis.io/corduro/security/corduro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corduro-domain-security.yml
created: '2026-07-17'
description: Corduro is a payments-as-a-service company founded in 2008 and headquartered in Southlake, Texas, offering a mobile, online, and point-of-sale payment platform for small businesses, enterprises, and organizations. Its platform enables merchants to accept credit-card and electronic-check payments, bill pay, recurring billing, text giving, and event and donation payments through a single intelligent payment gateway that is advertised to reduce processing fees by 20% or more. Corduro bundles eCommerce, Engage, Events, Text Giving, and Developer Tools products, provides embeddable iFrame and API-based payment integrations, and markets PCI compliance as a managed capability. This API Evangelist profile was surfaced as a portfolio company of GV and enriched from the company's public web presence; Corduro publishes no public OpenAPI, developer portal, or API reference, gating developer/API access behind sales contact.
image: https://www.corduro.com/images/Corduro-Logo-Blue-256.png
layout: provider
modified: '2026-07-18'
name: Corduro
nav: Providers
network: true
overview: 'Corduro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Payments, Fintech, and Payment Gateway.


  Corduro''s developer surface includes documentation, pricing, support, and 5 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 19.5
      score: 17.3
      weight: 0.15
    base: 12.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.45
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/corduro/corduro-2026-07-25T210420.png
security:
- kind: domain-security
  name: Corduro Domain Security
  slug: corduro-domain-security
  summary_line: DMARC
slug: corduro
tags:
- Company
- Enterprise
- Payments
- Fintech
- Payment Gateway
- Payment Processing
- Mobile Payments
- E-Commerce
- PCI Compliance
website: https://www.corduro.com
---
