---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/agraga/security/agraga-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agraga-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/agraga/llms/agraga-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agraga-llms.txt
- group: commercial
  href: https://artifacts.apis.io/agraga/plans/agraga-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agraga-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/agraga/rate-limits/agraga-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agraga-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.agraga.com/
- group: company
  title: ''
  type: About
  url: https://www.agraga.com/about
- group: other
  title: ''
  type: Services
  url: https://www.agraga.com/products
- group: operate
  title: ''
  type: Support
  url: https://www.agraga.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://booking.agraga.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agraga.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agraga.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/agraga
- group: commercial
  href: https://artifacts.apis.io/agraga/terms/agraga-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agraga-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agraga/privacy/agraga-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agraga-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agraga/eligibility/agraga-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agraga-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/agraga/data-license/agraga-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agraga-data-license.yml
coverage:
  checked: '2026-09-12'
  detail: 'Agraga sells freight, not software: its marketing site is a seven-route React SPA whose bundle never once contains the string "API", there is no GitHub organization (api.github.com/orgs/agraga returns 404) and no package in any registry, and the only API hosts that exist - api.agraga.com and pricing.agraga.com, both found in Agraga''s own booking-app bundle - are private backends that answer every anonymous path, well-known namespace included, with 401 {"error":"Invalid Token"}.'
  evidence:
  - status: 401
    url: https://api.agraga.com/openapi.json
  - status: 401
    url: https://api.agraga.com/.well-known/agent-card.json
  - status: 401
    url: https://pricing.agraga.com/
  - status: 404
    url: https://api.github.com/orgs/agraga
  - status: 404
    url: https://notify.agraga.com/.well-known/api-catalog
  - status: 401
    url: https://api.agraga.com/api-docs
  - status: 404
    url: https://files.agraga.com/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2026-09-12'
description: Agraga (operated by Virya Logistics Technologies Private Limited) is a Chennai, India based digital cross-border logistics platform founded in 2021 by Anoop Raghavan and Venkatesh Narayanaswamy. It positions itself as a single operator for every leg of a shipment, bringing ocean freight, air freight, domestic transport, customs broking, warehousing, e-commerce fulfilment and embedded trade finance onto one booking and tracking platform aimed at underserved Indian MSME exporters and importers. It reports 700+ customers and 1,000+ vendors across 40-plus markets, and raised INR 100 crore in a pre-Series B round led by Bajaj Finserv with IvyCap Ventures. As of this profile Agraga publishes no public developer program, API documentation, SDK or machine-readable API contract; its platform backends are private and answer every anonymous request with an authentication error.
image: https://www.agraga.com/assets/agraga-logo-BtkIvqFd.png
layout: provider
modified: '2026-09-12'
name: Agraga
nav: Providers
network: true
overview: 'Agraga is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Freight, Freight Forwarding, Supply Chain, and Shipping.


  Agraga''s developer surface includes support, signup flow, and 14 more developer resources.'
plans:
- name: Agraga Plans Pricing
  plan_count: 0
  slug: agraga-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Agraga Rate Limits
  slug: agraga-rate-limits
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.28
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 5.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agraga/agraga-2026-10-11T093150.png
security:
- kind: domain-security
  name: Agraga Domain Security
  slug: agraga-domain-security
  summary_line: TLSv1.3 · DMARC
slug: agraga
tags:
- Logistics
- Freight
- Freight Forwarding
- Supply Chain
- Shipping
- Customs
- Warehousing
- Embedded Finance
- Trade
- India
- Company
website: https://www.agraga.com/
---
