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
- group: auth
  href: https://artifacts.apis.io/hijup/security/hijup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hijup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hijup.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hijup.com/policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hijup.com/policy
- group: start
  title: ''
  type: Login
  url: https://www.hijup.com/sign_in
- group: commercial
  href: https://artifacts.apis.io/hijup/terms/hijup-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hijup-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hijup/privacy/hijup-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hijup-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hijup/eligibility/hijup-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hijup-eligibility.yml
created: '2026-07-17'
description: HijUp is an Indonesia-based modest-fashion e-commerce marketplace selling Muslim women's clothing online — abayas, blouses, dresses, tunics, printed scarves, hijabs, mukena, khimar, and related accessories — aggregating a large catalog of local Indonesian modest-wear brands (over a hundred labels listed under its brands directory) into a single storefront with international shipping. The company operates a consumer-facing shopping site (product catalog, categories, cart, checkout, and customer accounts) rather than a public developer platform; it publishes no API, SDK, or developer portal at this time. HijUp is backed by 500 Global and is tracked in the API Evangelist network as a company profile. Public contact is customer@hijup.com and +6221-78-24-001.
image: https://www.hijup.com/assets/9732cebf98100019c95db8eb483c528e.png
layout: provider
modified: '2026-07-19'
name: HijUp
nav: Providers
network: true
overview: HijUp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Fashion, Retail, and Marketplace.
random_paper: 24
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.82
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 11.8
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
screenshot: https://apis.io/screenshots/hijup/hijup-2026-07-25T221222.png
security:
- kind: domain-security
  name: HijUp Domain Security
  slug: hijup-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: hijup
tags:
- Company
- E-Commerce
- Fashion
- Retail
- Marketplace
- Modest Fashion
- Islamic Fashion
- Apparel
- Indonesia
website: https://www.hijup.com
---
