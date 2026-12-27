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
  href: https://artifacts.apis.io/becu/security/becu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/becu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.becu.org/
- group: start
  title: ''
  type: Login
  url: https://onlinebanking.becu.org/BECUBankingWeb/Login.aspx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.becu.org/online-privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.becu.org/website-terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.becu.org/support/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.becu.org/blog
- group: commercial
  href: https://artifacts.apis.io/becu/terms/becu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/becu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/becu/privacy/becu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/becu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/becu/eligibility/becu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/becu-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/becu/data-license/becu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/becu-data-license.yml
created: '2026-07-23'
description: BECU (Boeing Employees' Credit Union) is a member-owned, not-for-profit state-chartered credit union founded in 1935 and headquartered in Tukwila, Washington (NMLS ID 490518). Originally serving Boeing employees, it is today one of the largest credit unions in the United States, offering consumer and business deposit accounts, lending, mortgages, and investment services across the Pacific Northwest and nationally through digital channels. Like the vast majority of US credit unions, BECU exposes no public first-party developer API or developer portal; its digital banking runs on established core and fintech vendors (FIS, LPL/Client Point, ICE/Ellie Mae for mortgage), and consumer-permissioned data access for third-party fintech apps is intermediated through data aggregators rather than a documented, self-serve BECU API. US open finance is voluntary and fragmented, and no mandated open-banking API contract applies here; the CFPB Section 1033 Personal Financial Data Rights rule
  is the emerging framework that will shape BECU's future data-access posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: BECU
nav: Providers
network: true
overview: 'BECU is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Credit Union, and Open Finance.


  BECU''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 20.4
      score: 10.5
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.82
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/becu/becu-2026-07-25T202614.png
security:
- kind: domain-security
  name: BECU Domain Security
  slug: becu-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: becu
tags:
- Financial Services
- Banking
- United States
- Credit Union
- Open Finance
- CFPB 1033
website: https://www.becu.org/
---
