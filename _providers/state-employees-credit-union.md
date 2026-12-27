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
  type: Blog
  url: https://www.ncsecu.org/newsroom
- group: auth
  href: https://artifacts.apis.io/state-employees-credit-union/security/state-employees-credit-union-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/state-employees-credit-union-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ncsecu.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ncsecu.org/about-us
- group: docs
  title: ''
  type: Documentation
  url: https://www.ncsecu.org/services/online
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ncsecu.org/pdfs/privacy-and-legal/SECUTermsOfUse.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onlineaccess.ncsecu.org/O/SECUContent/PDF/SECUPrivacyNotice_English.pdf
- group: commercial
  href: https://artifacts.apis.io/state-employees-credit-union/terms/state-employees-credit-union-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/state-employees-credit-union-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/state-employees-credit-union/eligibility/state-employees-credit-union-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/state-employees-credit-union-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/state-employees-credit-union/data-license/state-employees-credit-union-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/state-employees-credit-union-data-license.yml
created: '2026-07-23'
description: 'State Employees'' Credit Union (SECU / NCSECU) is a member-owned, not-for-profit financial cooperative headquartered in Raleigh, North Carolina. Founded in 1937 with 17 members and $437 in deposits, it is a state-chartered credit union regulated by the Credit Union Division of the North Carolina Department of Commerce and federally insured by the NCUA (NMLS #430055). SECU is the second-largest natural-person credit union in the United States by both assets and membership, serving nearly 2.9 million member-owners with roughly $56 billion in assets across 275 branches in all 100 North Carolina counties. Membership is primarily limited to North Carolina state employees and their families. On the open-finance front, SECU operates no public first-party developer portal and publishes no downloadable OpenAPI/Swagger specifications; its consumer digital banking (Member Access) supports connecting external accounts for aggregation, and outbound consumer-permissioned data sharing is
  handled through data aggregators rather than a documented first-party API. No public FDX-conformant data-access endpoint or CFPB Section 1033 data-rights posture is published as of July 2026.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: State Employees' Credit Union
nav: Providers
network: true
overview: 'State Employees'' Credit Union is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, Credit Union, United States, and North Carolina.


  State Employees'' Credit Union''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.2
      facet: regulatory
      mean: 20.4
      score: 5.7
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.34
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/state-employees-credit-union/state-employees-credit-union-2026-09-02T160815.png
security:
- kind: domain-security
  name: State Employees' Credit Union Domain Security
  slug: state-employees-credit-union-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: state-employees-credit-union
tags:
- Financial Services
- Banking
- Credit Union
- United States
- North Carolina
- Open Finance
website: https://www.ncsecu.org/
---
