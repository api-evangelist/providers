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
- group: company
  title: ''
  type: Website
  url: https://ejari.sa
- group: company
  title: ''
  type: About
  url: https://www.ejari.sa/en/about
- group: company
  title: ''
  type: Blog
  url: https://www.ejari.sa/en/blog
- group: operate
  title: ''
  type: Support
  url: https://www.ejari.sa/en/faq
- group: start
  title: ''
  type: Login
  url: https://app.ejari.sa
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ejari.sa/en/tnc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ejari.sa/en/pp
- group: auth
  href: https://artifacts.apis.io/ejari-co/security/ejari-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ejari-co-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ejari-co/terms/ejari-co-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ejari-co-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ejari-co/privacy/ejari-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ejari-co-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ejari-co/eligibility/ejari-co-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ejari-co-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ejari-co/ai-preferences/ejari-co-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ejari-co-ai-preferences.yml
created: '2026-07-17'
description: Ejari (ايجاري) is a Riyadh-based property-technology and fintech company transforming the rental market in Saudi Arabia with a rent-now, pay-later (RNPL) model. Ejari pays a tenant's full annual rent to the landlord up front, then lets the tenant repay in twelve calm monthly installments, replacing the Kingdom's traditional single-cheque annual rent requirement. Founded in 2022 by Yazeed Al-Shamsi, Fahad Albedah, Mohammed Alkhelewy and Khalid Almunif, the company operates across 17+ Saudi cities and is building toward a full-service, Sharia-compliant real-estate super app. Ejari is backed by 500 Global and won the 2024 KPMG Global Tech Innovator competition.
image: https://ejari.sa/og-image.png
layout: provider
modified: '2026-07-19'
name: Ejari Co.
nav: Providers
network: true
overview: 'Ejari Co. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Fintech, and Rent Now Pay Later.


  Ejari Co.''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.57
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 13.6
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
screenshot: https://apis.io/screenshots/ejari-co/ejari-co-2026-07-25T213032.png
security:
- kind: domain-security
  name: Ejari Co. Domain Security
  slug: ejari-co-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ejari-co
tags:
- Company
- Real Estate
- PropTech
- Fintech
- Rent Now Pay Later
- Payments
- Leasing
- Housing
- Saudi Arabia
website: https://ejari.sa
---
