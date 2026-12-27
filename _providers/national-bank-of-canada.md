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
- description: 'National Bank of Canada exposes no public, self-serve first-party developer API. Consumer financial-data access is consent-based and aggregator-mediated: when a customer links a fintech app, National '
  name: National Bank Consumer Data Access (Aggregator-Mediated)
  slug: consumer-data-access-aggregator
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/national-bank-of-canada/security/national-bank-of-canada-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/national-bank-of-canada-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/national-bank-of-canada/llms/national-bank-of-canada-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/national-bank-of-canada-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.nbc.ca/
- group: company
  title: ''
  type: About
  url: https://www.nbc.ca/about-us.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/national-bank-of-canada
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.nbc.ca/about-us/investors.html
- group: company
  title: ''
  type: Newsroom
  url: https://www.nbc.ca/about-us/news-media/press-release.html
- group: company
  title: ''
  type: Careers
  url: https://emplois.bnc.ca/en_CA/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nbc.ca/privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nbc.ca/terms-of-use.html
- group: other
  title: ''
  type: DataAccess
  url: https://www.flinks.com/go/open-banking-api
- group: commercial
  href: https://artifacts.apis.io/national-bank-of-canada/terms/national-bank-of-canada-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/national-bank-of-canada-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/national-bank-of-canada/privacy/national-bank-of-canada-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/national-bank-of-canada-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/national-bank-of-canada/eligibility/national-bank-of-canada-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/national-bank-of-canada-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/national-bank-of-canada/data-license/national-bank-of-canada-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/national-bank-of-canada-data-license.yml
created: '2026-07-23'
description: 'National Bank of Canada (Banque Nationale du Canada, TSX: NA) is a Schedule I chartered bank headquartered in Montreal, Quebec, founded in 1859. It is the sixth-largest of Canada''s Big Six banks and the leading bank in Quebec, serving personal, commercial, wealth-management, and financial-markets clients. On open finance, National Bank is a notable first-mover: it was the first major Canadian bank to launch a secure, consent-based data-sharing API for retail customers, but it does NOT operate a public self-serve first-party developer portal. Programmatic access to customer financial data is delivered through aggregators rather than a downloadable public API — principally Flinks, the Montreal aggregator in which National Bank holds an ~80% stake, via its Open Banking Environment (OBE), and also through Plaid. National Bank and Flinks are founding participants of the FDX Canada working group, aligning their data-sharing on the FDX technical standard, and the bank is positioning
  ahead of Canada''s forthcoming, legislated-but-not-yet-operational Consumer-Driven Banking framework (Budget 2024 / FCAC oversight). Today access is voluntary and aggregator-mediated; there is no operational open-banking mandate and no public first-party API surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: National Bank of Canada
nav: Providers
network: true
overview: National Bank of Canada is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, Canada, Big Six, and Open Banking.
random_paper: 14
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 14.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.68
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/national-bank-of-canada/national-bank-of-canada-2026-08-07T184639.png
security:
- kind: domain-security
  name: National Bank of Canada Domain Security
  slug: national-bank-of-canada-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: national-bank-of-canada
tags:
- Financial Services
- Banking
- Canada
- Big Six
- Open Banking
- Consumer-Driven Banking
- FDX
- Payments
website: https://www.nbc.ca/
---
