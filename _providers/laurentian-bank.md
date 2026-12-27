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
  type: BlogRSS
  url: https://news.laurentianbank.ca/latest-news?pagetemplate=rss
- group: auth
  href: https://artifacts.apis.io/laurentian-bank/security/laurentian-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/laurentian-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.laurentianbank.ca/en
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.laurentianbank.ca/en/about-us/investor-relations
- group: company
  title: ''
  type: Blog
  url: https://news.laurentianbank.ca/
- group: company
  title: ''
  type: LinkedIn
  url: https://ca.linkedin.com/company/banque-laurentienne
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.laurentianbank.ca/en/personal/privacy-and-security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.laurentianbank.ca/en/personal/legal-notice
- group: auth
  title: ''
  type: Security
  url: https://www.laurentianbank.ca/en/personal/ways-to-bank/security
- group: operate
  title: ''
  type: Support
  url: https://www.laurentianbank.ca/en/contact-us
- group: commercial
  href: https://artifacts.apis.io/laurentian-bank/terms/laurentian-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/laurentian-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/laurentian-bank/privacy/laurentian-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/laurentian-bank-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/laurentian-bank/eligibility/laurentian-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/laurentian-bank-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/laurentian-bank/data-license/laurentian-bank-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/laurentian-bank-data-license.yml
created: '2026-07-23'
description: Laurentian Bank of Canada (Banque Laurentienne du Canada) is a Montreal-headquartered Schedule I chartered bank, founded in 1846 as the Montreal City and District Savings Bank and listed on the Toronto Stock Exchange as LB. With roughly CA$47 billion in assets, about 3,000 employees, and approximately 1.5 million clients, it serves personal, commercial, and capital-markets customers - concentrated in Quebec with commercial offices across Canada - through subsidiaries including B2B Bank, Laurentian Bank Securities, and LBC Capital. The bank operates no public developer portal and exposes no first-party or FDX-style data-access API; consumer data access is aggregator-mediated today (screen-scraping via providers such as Flinks and Plaid), and Canada's federal Consumer-Driven Banking framework remains legislated but not yet operational, so participation is voluntary. In December 2025 the bank announced a proposed sale to Fairstone Bank of Canada, with National Bank of Canada acquiring
  its retail operations.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: Laurentian Bank of Canada
nav: Providers
network: true
overview: 'Laurentian Bank of Canada is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, Canada, Schedule I Bank, and Consumer Banking.


  Laurentian Bank of Canada''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 20.4
      score: 13.2
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.1
  coverage:
    artifact_dirs: 11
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
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/laurentian-bank/laurentian-bank-2026-07-25T224628.png
security:
- kind: domain-security
  name: Laurentian Bank of Canada Domain Security
  slug: laurentian-bank-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: laurentian-bank
tags:
- Financial Services
- Banking
- Canada
- Schedule I Bank
- Consumer Banking
- Quebec
- Interac
website: https://www.laurentianbank.ca/en
---
