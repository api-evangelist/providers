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
  url: https://paynas.com
- group: start
  title: ''
  type: Login
  url: https://app.paynas.com
- group: operate
  title: ''
  type: Support
  url: https://paynas.com/contact.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paynas.com/privacy.html
- group: auth
  href: https://artifacts.apis.io/paynas/security/paynas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paynas-domain-security.yml
- group: other
  href: https://artifacts.apis.io/paynas/privacy/paynas-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paynas-privacy-policy.yml
created: '2026-07-17'
description: Paynas is an Egyptian HR, payroll, and employee-benefits platform offering hassle-free, digitized human-resources management for businesses. Through a single web and mobile interface, Paynas handles attendance tracking, vacation and leave management, payroll processing, and reporting analytics, while extending financial services to employees through the Paynas Card — a Visa-powered payroll card issued in partnership with Banque Misr — and affordable medical-insurance packages provided in partnership with Libano-Suisse. Backed by 500 Global, the company serves employers across Egypt. Paynas publishes no public developer or API surface; this profile is a company record in the API Evangelist network.
image: https://paynas.com/images/logos/logo.png
layout: provider
modified: '2026-07-20'
name: Paynas
nav: Providers
network: true
overview: 'Paynas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Payroll, Employee Benefits, and Fintech.


  Paynas'' developer surface includes support and 5 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 16.6
      score: 4.6
      weight: 0.15
    base: 10.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.64
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/paynas/paynas-2026-08-07T191649.png
security:
- kind: domain-security
  name: Paynas Domain Security
  slug: paynas-domain-security
  summary_line: DMARC
slug: paynas
tags:
- Company
- Human Resources
- Payroll
- Employee Benefits
- Fintech
- Payroll Cards
- Insurance
- Egypt
website: https://paynas.com
---
