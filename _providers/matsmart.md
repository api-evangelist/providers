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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.matsmart.se/stories
- group: company
  title: ''
  type: Website
  url: https://www.matsmart.se
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.matsmart.se/info/allmanna-villkor
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.matsmart.se/info/integritetspolicy
- group: operate
  title: ''
  type: Support
  url: https://www.matsmart.se/info/kundservice
- group: auth
  href: https://artifacts.apis.io/matsmart/well-known/matsmart-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/matsmart-security.txt
- group: agent
  href: https://artifacts.apis.io/matsmart/well-known/matsmart-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/matsmart-well-known.yml
- group: auth
  href: https://artifacts.apis.io/matsmart/security/matsmart-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/matsmart-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/matsmart/security/matsmart-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/matsmart-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/matsmart/security/matsmart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matsmart-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/matsmart/terms/matsmart-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/matsmart-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/matsmart/privacy/matsmart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/matsmart-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/matsmart/eligibility/matsmart-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/matsmart-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/matsmart/data-license/matsmart-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/matsmart-data-license.yml
created: '2026-07-17'
description: Matsmart (operating internationally as Motatos) is a Swedish e-commerce company that fights food waste by selling surplus, short-dated, and overstocked groceries and household goods at a discount, with average savings of up to 50%. Its catalog spans pantry staples, beverages, snacks, candy, baby food, health and beauty, cleaning supplies, pet food, and non-food surplus, sourced from manufacturers and retailers and shipped across Sweden and other European markets via partners including Bring, Airmee, and PostNord. The company runs a consumer web storefront and iOS/Android apps. It was surfaced as a portfolio company of Northzone and added to the API Evangelist network; it publishes no public developer API or documentation, so this profile captures its public web, security, and identity surface.
image: https://www.matsmart.se/favicon.ico
layout: provider
modified: '2026-10-06'
name: Matsmart
nav: Providers
network: true
overview: 'Matsmart is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, E-Commerce, Retail, and Grocery.


  Matsmart''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 14.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.32
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/matsmart/matsmart-2026-07-25T230429.png
security:
- kind: domain-security
  name: Matsmart Domain Security
  slug: matsmart-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Matsmart Vulnerability Disclosure
  slug: matsmart-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: matsmart
tags:
- Company
- Consumer
- E-Commerce
- Retail
- Grocery
- Food Waste
- Sustainability
- Sweden
website: https://www.matsmart.se
---
