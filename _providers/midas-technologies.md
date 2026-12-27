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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/midas-technologies/security/midas-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/midas-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.midascash.app/
- group: company
  title: ''
  type: Blog
  url: https://www.midascash.app/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.midascash.app/tyc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.midascash.app/politica-de-privacidad
- group: commercial
  href: https://artifacts.apis.io/midas-technologies/terms/midas-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/midas-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/midas-technologies/privacy/midas-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/midas-technologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/midas-technologies/eligibility/midas-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/midas-technologies-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/midas-technologies/ai-preferences/midas-technologies-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/midas-technologies-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/midas-technologies/data-license/midas-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/midas-technologies-data-license.yml
created: '2026-07-17'
description: Midas (Midas Technologies / Midas Inc.) is a free consumer cash-rewards and loyalty app in Mexico, built around the slogan "Tu efectivo cuenta" (your cash counts). Shoppers earn points worth up to 5% back when paying at affiliated merchants, where one Midas point equals one Mexican peso and accumulated points can be spent to pay the full total of a bill at participating stores. The app lets users create an account in under three minutes with just a name and phone number, view their points balance, browse promotions and discounts, find nearby affiliated stores on an interactive map, and track a full history of transactions and purchase tickets. Merchants can affiliate their business ("Afilia tu negocio") to reward customers. The company is a consumer-facing mobile app and publishes no public developer API, SDK, or API documentation. It was surfaced as a 500 Global portfolio company and added to the API Evangelist network for enrichment.
image: https://framerusercontent.com/images/Zp1k7IKerOBc1LNiegjCX6HA.png
layout: provider
modified: '2026-07-20'
name: MIDAS Technologies
nav: Providers
network: true
overview: 'MIDAS Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Loyalty, and Rewards.


  MIDAS Technologies'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.06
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 10.1
  provenance: null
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
screenshot: https://apis.io/screenshots/midas-technologies/midas-technologies-2026-08-07T172849.png
security:
- kind: domain-security
  name: MIDAS Technologies Domain Security
  slug: midas-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: midas-technologies
tags:
- Company
- Fintech
- Payments
- Loyalty
- Rewards
- Consumer
- Mobile App
- Cashback
- Mexico
- Financial Inclusion
website: https://www.midascash.app/
---
