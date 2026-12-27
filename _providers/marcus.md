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
- description: 'Marcus by Goldman Sachs does not publish a first-party consumer developer API. Consumer-permissioned account data is available only through third-party open-finance aggregators. Plaid supports Marcus '
  name: Marcus Consumer Data Access (Aggregator-Only)
  slug: marcus-aggregator-data-access
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/marcus/security/marcus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marcus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.marcus.com/us/en
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/goldman-sachs
- group: operate
  title: ''
  type: Support
  url: https://www.marcus.com/us/en/help-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.marcus.com/us/en/site-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.marcus.com/us/en/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/marcus/terms/marcus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/marcus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/marcus/privacy/marcus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/marcus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/marcus/eligibility/marcus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/marcus-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/marcus/data-license/marcus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/marcus-data-license.yml
created: '2026-07-23'
description: Marcus by Goldman Sachs is the U.S. consumer banking brand of The Goldman Sachs Group, launched in 2016 to offer no-fee high-yield Online Savings Accounts and Certificates of Deposit (CDs) directly to retail customers online. Deposits are held at Goldman Sachs Bank USA, a New York State-chartered bank and member of the Federal Reserve System, insured by the FDIC. After Goldman's broad retreat from consumer lending, Marcus no longer originates personal loans and now centers on digital deposit products. Marcus operates NO public first-party consumer developer API and runs no self-serve developer portal for its retail banking products; the Goldman Sachs Developer platform (developer.gs.com) serves institutional Transaction Banking and Marquee offerings, not Marcus consumer banking. Consumer-permissioned account data (balances, transactions, account/holder info) is reachable only through third-party open-finance aggregators such as Plaid, Flinks, and MX, not a documented Marcus
  API. As a bank chartered in the U.S., Goldman Sachs Bank USA is subject to the emerging CFPB Section 1033 personal financial data rights framework, but no first-party FDX-conformant Marcus developer interface is publicly documented as of this record.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Marcus by Goldman Sachs
nav: Providers
network: true
overview: 'Marcus by Goldman Sachs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Consumer Banking, and Neobank.


  Marcus by Goldman Sachs'' developer surface includes support and 9 more developer resources.'
random_paper: 11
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
    base: 14.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.72
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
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
security:
- kind: domain-security
  name: Marcus by Goldman Sachs Domain Security
  slug: marcus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: marcus
tags:
- Financial Services
- Banking
- United States
- Consumer Banking
- Neobank
- Digital Banking
- Savings
- Open Finance
website: https://www.marcus.com/us/en
---
