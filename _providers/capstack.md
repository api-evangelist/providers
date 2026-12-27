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
  href: https://artifacts.apis.io/capstack/security/capstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capstack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://capstack.ai
- group: start
  title: ''
  type: Login
  url: https://app.capstack.ai/
- group: company
  title: ''
  type: Blog
  url: https://capstack.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://capstack.ai/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://capstack.ai/privacy-policy
- group: company
  title: ''
  type: News
  url: https://capstack.ai/news
- group: commercial
  href: https://artifacts.apis.io/capstack/terms/capstack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/capstack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/capstack/privacy/capstack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/capstack-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/capstack/eligibility/capstack-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/capstack-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/capstack/data-license/capstack-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/capstack-data-license.yml
created: '2026-07-17'
description: Capstack Technologies operates a digital bank-to-bank marketplace that lets banks, credit unions, and other financial institutions trade whole loans and loan participations, access liquidity, and manage portfolio concentration risk. Founded in 2023 and headquartered in Miami, FL, the SaaS platform integrates with originating banks' core banking systems and loan-origination systems (LOS) to surface loans available for syndication, then lets participating institutions search by criteria, ask questions live, and submit bids. It adds loan servicing (payment processing, remittance reporting, loan status tracking) and real-time portfolio analytics, specializing in commercial real estate, multifamily residential, and farmland loans. The marketplace has featured over $2B in assets across 200+ registered banks and credit unions. Capstack is backed by Cowboy Ventures and Citi Ventures. This is a private enterprise platform accessed via a demo/onboarding flow; no public developer API,
  SDKs, or documentation are published at this time.
image: https://cdn.prod.website-files.com/680e1a1aae58387b8bb8c846/680e204ddfbff60dbb7906ec_capstack-logo.svg
layout: provider
modified: '2026-07-18'
name: Capstack
nav: Providers
network: true
overview: 'Capstack is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Loan Marketplace, and Loan Trading.


  Capstack''s developer surface includes engineering blog, product news, and 9 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 13.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.79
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.8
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
screenshot: https://apis.io/screenshots/capstack/capstack-2026-07-25T204434.png
security:
- kind: domain-security
  name: Capstack Domain Security
  slug: capstack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: capstack
tags:
- Company
- Fintech
- Banking
- Loan Marketplace
- Loan Trading
- Loan Servicing
- Portfolio Analytics
- Credit Union
- Capital Markets
website: https://capstack.ai
---
