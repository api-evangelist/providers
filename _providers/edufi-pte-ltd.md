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
  href: https://artifacts.apis.io/edufi-pte-ltd/security/edufi-pte-ltd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edufi-pte-ltd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edufi.tech
- group: company
  title: ''
  type: Blog
  url: https://www.edufi.tech/news/
- group: operate
  title: ''
  type: Support
  url: https://www.edufi.tech/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.edufi.tech/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.edufi.tech/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/edufi-pte-ltd/terms/edufi-pte-ltd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/edufi-pte-ltd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/edufi-pte-ltd/privacy/edufi-pte-ltd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/edufi-pte-ltd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/edufi-pte-ltd/eligibility/edufi-pte-ltd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/edufi-pte-ltd-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/edufi-pte-ltd/data-license/edufi-pte-ltd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/edufi-pte-ltd-data-license.yml
created: '2026-07-17'
description: EduFi (EDUFI PTE. LTD) is a Singapore-incorporated education-financing fintech operating Pakistan's first Study Now, Pay Later (SNPL) digital platform, with expansion into Saudi Arabia and Oman. The Shariah-approved platform lets parents and students finance private schooling, higher education, and international student loans through quick, collateral-free approvals with direct disbursement to educational institutes and convenient monthly installments. EduFi also provides partner educational institutes a free ERP system and subsidized SNPL for their students, and works with financial institutions to fund receivables. Backed by 500 Global. This profile is maintained by API Evangelist; EduFi publishes a consumer marketing and application surface but no public developer/API program.
image: https://www.edufi.tech/wp-content/uploads/2022/03/EduFi_logo.svg
layout: provider
modified: '2026-07-19'
name: EDUFI
nav: Providers
network: true
overview: 'EDUFI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Education, Lending, and Financial Services.


  EDUFI''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.7
  coverage:
    artifact_dirs: 10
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - pakistan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/edufi-pte-ltd/edufi-pte-ltd-2026-07-25T212914.png
security:
- kind: domain-security
  name: EDUFI Domain Security
  slug: edufi-pte-ltd-domain-security
  summary_line: TLSv1.3 · DMARC
slug: edufi-pte-ltd
tags:
- Company
- Fintech
- Education
- Lending
- Financial Services
- Study Now Pay Later
- Islamic Finance
- Pakistan
website: https://edufi.tech
---
