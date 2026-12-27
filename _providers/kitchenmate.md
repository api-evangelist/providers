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
  url: https://kitchenmate.com/
- group: company
  title: ''
  type: About
  url: https://kitchenmate.com/about
- group: operate
  title: ''
  type: Support
  url: https://help.kitchenmate.com/en
- group: start
  title: ''
  type: Login
  url: https://my.kitchenmate.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kitchenmate.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kitchenmate.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/micromart-tech
- group: auth
  href: https://artifacts.apis.io/kitchenmate/security/kitchenmate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kitchenmate-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kitchenmate/llms/kitchenmate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kitchenmate-llms.txt
- group: commercial
  href: https://artifacts.apis.io/kitchenmate/terms/kitchenmate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kitchenmate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kitchenmate/privacy/kitchenmate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kitchenmate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kitchenmate/eligibility/kitchenmate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kitchenmate-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kitchenmate/data-license/kitchenmate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kitchenmate-data-license.yml
created: '2026-07-17'
description: KitchenMate is a Toronto-based autonomous retail and workplace food-service company that operates 24/7 unattended micro-markets built around two pieces of proprietary hardware, a checkout-free Smart Fridge that uses vision sensors to detect what a customer removes and bill them automatically, and induction-based Smart Cookers that heat chef-prepared entrees in seven to ten minutes. The kiosks are installed in workplaces, condominiums, schools, hospitals and other commercial locations, require roughly seven square feet plus standard electrical and network connectivity, and accept Visa, Mastercard, Amex, Apple Pay and Google Pay at the unit. A companion iOS and Android app carries loyalty rewards, dietary filters and meal feedback. The company has since rebranded its platform business as Micromart, which markets the same autonomous smart-store technology under the tagline "Be anywhere. Sell anything." across a stated 2,000+ locations in North America. KitchenMate publishes no
  public API, developer portal or SDKs; this profile captures its identity and probed security posture only.
image: https://cdn.prod.website-files.com/60e462dc1873a51fdff1b813/6668a09702fdb8b3ed017797_Logo2%20(2).svg
layout: provider
modified: '2026-07-19'
name: KitchenMate
nav: Providers
network: true
overview: 'KitchenMate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Autonomous Retail, Vending, and Smart Devices.


  KitchenMate''s developer surface includes support and 12 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.36
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.4
  provenance: null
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
screenshot: https://apis.io/screenshots/kitchenmate/kitchenmate-2026-07-25T223904.png
security:
- kind: domain-security
  name: KitchenMate Domain Security
  slug: kitchenmate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kitchenmate
tags:
- Company
- Food and Beverage
- Autonomous Retail
- Vending
- Smart Devices
- IoT
- Workplace Services
- Hardware
website: https://kitchenmate.com/
---
