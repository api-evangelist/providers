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
  href: https://artifacts.apis.io/evermore/security/evermore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evermore-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evermoreoutcomes.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.evermoreoutcomes.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.evermoreoutcomes.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sodahealth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evermoreoutcomes.com/wp-content/uploads/2025/10/evermore-Terms-of-Use-10.15.25.pdf
- group: company
  title: ''
  type: About
  url: https://evermoreoutcomes.com/about-us/
- group: commercial
  href: https://artifacts.apis.io/evermore/terms/evermore-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evermore-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evermore/eligibility/evermore-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/evermore-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/evermore/ai-preferences/evermore-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/evermore-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/evermore/data-license/evermore-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/evermore-data-license.yml
created: '2026-07-17'
description: Evermore (formerly Soda Health, rebranded in October 2025) is a Chicago-based healthcare technology company, founded in 2021, that administers "Smart Benefits" — supplemental benefit programs connecting Medicare Advantage, Medicaid, and commercial health-plan members to the products and services they need. Its Smart Benefits card restricts spending to eligible items at the point of sale (item-level adjudication) across categories such as healthy food, OTC medications, transportation, and utilities, and can hold separate funds per benefit type. Evermore partners with payers, health plans, and a retail network (including grocers such as Save A Lot) to deliver consumer-directed health (CDH) accounts, Medicare Advantage supplemental benefits, Medicaid value-added benefits, and ICHRA administration through an API-based platform. The company runs a HIPAA/CMS-compliant program and is backed by General Catalyst, Lightspeed Venture Partners, Qiming, Define Ventures, and SVB Capital.
image: https://docs.evermoreoutcomes.com/favicon-192.png
layout: provider
modified: '2026-07-19'
name: Evermore
nav: Providers
network: true
overview: 'Evermore is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Benefits, Benefits Administration, and Medicare Advantage.


  Evermore''s developer surface includes documentation and 10 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 8.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.87
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/evermore/evermore-2026-07-25T213736.png
security:
- kind: domain-security
  name: Evermore Domain Security
  slug: evermore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: evermore
tags:
- Company
- Healthcare
- Health Benefits
- Benefits Administration
- Medicare Advantage
- Medicaid
- Smart Benefits
- Health Plans
- Fintech
website: https://evermoreoutcomes.com/
---
