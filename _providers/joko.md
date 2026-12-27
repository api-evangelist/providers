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
  href: https://artifacts.apis.io/joko/security/joko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joko-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://home.joko.com/
- group: operate
  title: ''
  type: Support
  url: https://support.joko.com/fr
- group: commercial
  title: ''
  type: TermsOfService
  url: https://home.joko.com/fr/legal/conditions-generales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://home.joko.com/fr/legal/politique-de-confidentialite
- group: start
  title: ''
  type: Login
  url: https://app.joko.com/auth/sign-in
- group: other
  title: ''
  type: Business
  url: https://home.joko.com/fr/business
- group: commercial
  href: https://artifacts.apis.io/joko/terms/joko-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/joko-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/joko/privacy/joko-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/joko-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/joko/eligibility/joko-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/joko-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/joko/ai-preferences/joko-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/joko-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/joko/data-license/joko-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/joko-data-license.yml
created: '2026-07-17'
description: Joko is a French fintech company operating a consumer cashback, rewards, and savings application that connects shoppers with more than 3,500 partner brands online and in physical stores. Users earn cashback and automatically apply promo codes through the Joko iOS and Android apps and browser extensions (Chrome, Firefox, Safari), while also managing budgets, loyalty cards, gift cards, and split (3x installment) payments. Joko also runs a business solution offering brand partnerships and consumer market research. Backed by Partech, Joko is tracked in the API Evangelist network as a company profile; it publishes no public developer API, developer portal, or API documentation at this time.
image: https://app.joko.com/logo192.png
layout: provider
modified: '2026-07-19'
name: Joko
nav: Providers
network: true
overview: 'Joko is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Cashback, and Rewards.


  Joko''s developer surface includes support and 11 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.83
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/joko/joko-2026-07-25T223229.png
security:
- kind: domain-security
  name: Joko Domain Security
  slug: joko-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: joko
tags:
- Company
- Financial Services
- Fintech
- Cashback
- Rewards
- Loyalty
- Consumer
- Payments
- Retail
- France
website: https://home.joko.com/
---
