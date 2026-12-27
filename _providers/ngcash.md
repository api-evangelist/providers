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
  href: https://artifacts.apis.io/ngcash/security/ngcash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ngcash-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ng.cash/
- group: operate
  title: ''
  type: Support
  url: https://help.ng.cash/pt-BR/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.ng.cash/pt-BR/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ng.cash/termos-de-uso
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ng.cash/politica-de-privacidade
- group: commercial
  href: https://artifacts.apis.io/ngcash/terms/ngcash-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ngcash-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ngcash/privacy/ngcash-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ngcash-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ngcash/eligibility/ngcash-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ngcash-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ngcash/ai-preferences/ngcash-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ngcash-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ngcash/data-license/ngcash-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ngcash-data-license.yml
created: '2026-07-17'
description: NG.CASH is a Brazilian digital banking platform built for the new generation (roughly ages 12 to 30), founded in 2021 and headquartered in Rio de Janeiro. Authorized by Brazil's Central Bank as a payment institution and electronic currency issuer, it offers a digital account with Pix instant payments, a personalized Mastercard prepaid and virtual card, bill payment, mobile top-ups, a savings feature ("Cofrinho"), allowance management, and a discount marketplace, plus credit products offered as a banking correspondent through partners such as BTG Pactual and QI SCD. NG.CASH is a consumer-facing mobile application (iOS and Android) with over three million active accounts; it publishes no public developer API, developer portal, or OpenAPI specification. This profile was surfaced as a portfolio company of a16z and enriched by the API Evangelist network from public sources.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ngcash.png
layout: provider
modified: '2026-07-20'
name: NG.Cash
nav: Providers
network: true
overview: 'NG.Cash is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Digital Banking, Payments, and Pix.


  NG.Cash''s developer surface includes support and 10 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.69
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 10.7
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
screenshot: https://apis.io/screenshots/ngcash/ngcash-2026-08-07T185231.png
security:
- kind: domain-security
  name: NG.Cash Domain Security
  slug: ngcash-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ngcash
tags:
- Company
- Fintech
- Digital Banking
- Payments
- Pix
- Prepaid Cards
- Brazil
- Consumer Finance
- Generation Z
website: https://www.ng.cash/
---
