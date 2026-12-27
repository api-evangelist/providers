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
  href: https://artifacts.apis.io/happytal/security/happytal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/happytal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.happytal.com/
- group: company
  title: ''
  type: About
  url: https://www.happytal.com/a-propos
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/happytal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.happytal.com/legal/cgu-marketplace
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.happytal.com/legal/ppdp
- group: commercial
  href: https://artifacts.apis.io/happytal/terms/happytal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/happytal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/happytal/privacy/happytal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/happytal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/happytal/eligibility/happytal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/happytal-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/happytal/data-license/happytal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/happytal-data-license.yml
created: '2026-07-17'
description: Happytal is a French healthtech and services company founded in 2013 and acquired by La Poste Group's health division (La Poste Santé) in 2022. It operates a hospital concierge service (conciergerie hospitalière) that combines a digital platform with on-site human concierges to simplify the administrative, medical and hotel journey of each patient. Services include in-room delivery, a comfort-products marketplace, private-room and admission paperwork assistance, and support for patients, their families and hospital staff across French healthcare establishments, alongside elder-care/EHPAD offerings and the careside.care business-to-business product for care facilities. Happytal exposes no public developer API; this profile is maintained in the API Evangelist network as a company record enriched from public sources.
image: https://www.happytal.com/logo-happytal-desktop.svg
layout: provider
modified: '2026-07-19'
name: Happytal
nav: Providers
network: true
overview: Happytal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Healthcare, Health, and France.
random_paper: 27
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.76
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/happytal/happytal-2026-07-25T220701.png
security:
- kind: domain-security
  name: Happytal Domain Security
  slug: happytal-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: happytal
tags:
- Company
- Consumer
- Healthcare
- Health
- France
- Concierge
- Marketplace
- Elder Care
- Patient Experience
- Health Tech
website: https://www.happytal.com/
---
