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
api_count: 1
apis:
- description: First Hawaiian Bank exposes no public first-party API. Consumer-permissioned account and transaction data is available only through third-party financial data aggregators such as Plaid, which handle a
  name: First Hawaiian Bank Consumer Data Access (Aggregator-Only)
  slug: consumer-data-access
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/first-hawaiian-bank/security/first-hawaiian-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/first-hawaiian-bank-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/first-hawaiian-bank/llms/first-hawaiian-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/first-hawaiian-bank-llms.txt
- group: agent
  href: https://artifacts.apis.io/first-hawaiian-bank/well-known/first-hawaiian-bank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/first-hawaiian-bank-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://www.fhb.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.fhb.com/en/online-mobile-banking
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/first-hawaiian-bank
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fhb.com/en/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fhb.com/en/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.fhb.com/en/contact-us
- group: commercial
  href: https://artifacts.apis.io/first-hawaiian-bank/terms/first-hawaiian-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/first-hawaiian-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/first-hawaiian-bank/eligibility/first-hawaiian-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/first-hawaiian-bank-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/first-hawaiian-bank/data-license/first-hawaiian-bank-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/first-hawaiian-bank-data-license.yml
created: '2026-07-23'
description: First Hawaiian Bank is Hawaii's oldest and largest financial institution, founded in 1858 and headquartered at First Hawaiian Center in Honolulu. It is a Hawaii state-chartered commercial bank and member FDIC, operating as the principal subsidiary of First Hawaiian, Inc. (NASDAQ ticker FHB), a publicly traded bank holding company. The bank serves consumer and commercial customers through roughly 57 branches in Hawaii plus locations in Guam and Saipan, offering deposit accounts, lending, wealth management, treasury/cash management, and merchant services. On the open-finance front, First Hawaiian operates no public first-party developer portal and publishes no downloadable OpenAPI/Swagger specifications; probes of developer.fhb.com, api.fhb.com, and fhb.com/en/developers returned no host or HTTP 404. Consumer-permissioned account data is reachable only through third-party aggregators (notably Plaid), not a direct bank API. No documented Financial Data Exchange (FDX) participation
  or published CFPB Section 1033 data-access posture was found as of this record. Its commercial online banking product (FHB Commercial Online, formerly OBC) is a traditional web application rather than a developer-facing API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: First Hawaiian Bank
nav: Providers
network: true
overview: 'First Hawaiian Bank is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Hawaii, and Regional Bank.


  First Hawaiian Bank''s developer surface includes documentation, support, and 10 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 20.4
      score: 7.8
      weight: 0.15
    base: 14.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.44
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/first-hawaiian-bank/first-hawaiian-bank-2026-07-25T214608.png
security:
- kind: domain-security
  name: First Hawaiian Bank Domain Security
  slug: first-hawaiian-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: first-hawaiian-bank
tags:
- Financial Services
- Banking
- United States
- Hawaii
- Regional Bank
- Open Finance
- Commercial Banking
website: https://www.fhb.com
---
