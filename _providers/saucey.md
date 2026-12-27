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
  type: BlogRSS
  url: https://blog.saucey.com/feed/
- group: auth
  href: https://artifacts.apis.io/saucey/security/saucey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saucey-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saucey.com
- group: company
  title: ''
  type: Blog
  url: https://blog.saucey.com
- group: operate
  title: ''
  type: Support
  url: https://intercom.help/saucey
- group: commercial
  title: ''
  type: TermsOfService
  url: https://saucey.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://saucey.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/saucey/terms/saucey-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/saucey-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/saucey/privacy/saucey-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/saucey-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/saucey/eligibility/saucey-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/saucey-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/saucey/ai-preferences/saucey-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/saucey-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/saucey/data-license/saucey-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/saucey-data-license.yml
created: '2026-07-17'
description: Saucey is an on-demand alcohol delivery service that brings beer, wine, and spirits from local retailers to customers' doors, often in under an hour, across a growing list of US markets. Founded in 2013 and headquartered in Los Angeles, the company operates consumer iOS, Android, and web ordering experiences, a Saucey Club membership offering free delivery and perks, and a retailer/brand partnership program. Saucey is backed by 500 Global and Bullpen Capital. This profile tracks Saucey in the API Evangelist network; as of this enrichment pass Saucey publishes no public developer portal, API reference, or machine-readable API specification.
image: https://saucey.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Saucey
nav: Providers
network: true
overview: 'Saucey is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Alcohol Delivery, On-Demand Delivery, E-Commerce, and Logistics.


  Saucey''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.61
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/saucey/saucey-2026-10-11T192352.png
security:
- kind: domain-security
  name: Saucey Domain Security
  slug: saucey-domain-security
  summary_line: TLSv1.2 · DMARC
slug: saucey
tags:
- Company
- Alcohol Delivery
- On-Demand Delivery
- E-Commerce
- Logistics
- Consumer
- Marketplace
- Alcohol
- Delivery
- On-Demand
website: https://saucey.com
---
