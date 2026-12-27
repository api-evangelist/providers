---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/canadian-tire-bank/security/canadian-tire-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/canadian-tire-bank-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/canadian-tire-bank/well-known/canadian-tire-bank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/canadian-tire-bank-well-known.yml
- group: auth
  href: https://artifacts.apis.io/canadian-tire-bank/authentication/canadian-tire-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/canadian-tire-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/canadian-tire-bank/scopes/canadian-tire-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/canadian-tire-bank-scopes.yml
- group: design
  href: https://artifacts.apis.io/canadian-tire-bank/conformance/canadian-tire-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/canadian-tire-bank-conformance.yml
- group: agent
  href: https://artifacts.apis.io/canadian-tire-bank/llms/canadian-tire-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/canadian-tire-bank-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.ctfs.com
- group: company
  title: ''
  type: About
  url: https://www.ctfs.com/content/ctfs/en/about-us.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ctfs.com/content/ctfs3/en/legal.html
- group: company
  title: ''
  type: LinkedIn
  url: https://ca.linkedin.com/company/canadian-tire-bank
created: '2026-07-23'
description: Canadian Tire Bank (operating as Canadian Tire Financial Services) is a federally regulated Schedule I bank, wholly owned by Canadian Tire Corporation, Limited and federally chartered in 2003. Headquartered in Oakville, Ontario with operations in St. Catharines and Welland, the bank is the financial-services arm of one of Canada's best-known retailers. It issues the Triangle Mastercard, Triangle World Mastercard, Triangle World Elite Mastercard, Gas Advantage and Cash Advantage Mastercards, and offers high-interest savings accounts and GICs, all tied to the Triangle Rewards loyalty program. On open finance, the bank exposes no first-party public developer API or banking API portal. Canada's Consumer-Driven Banking framework (Budget 2024 / Fall Economic Statement 2024, overseen by the FCAC) is legislated but not yet operational, so consumer data access today is voluntary and aggregator-based — Canadian Tire Bank card and account data is reached through aggregators such as Finicity
  (by Mastercard), Flinks and Plaid rather than a first-party API. The cantire.com developer portal is run by the retail parent Canadian Tire Corporation, not the bank, is gated behind sign-in, and its TLS certificate expired in February 2026.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Canadian Tire Bank
nav: Providers
network: true
overview: 'Canadian Tire Bank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, Canada, Schedule I Bank, and Credit Cards.


  Canadian Tire Bank''s developer surface includes authentication and 9 more developer resources.'
random_paper: 33
scopes:
- name: Canadian Tire Bank Scopes
  scope_count: 4
  slug: canadian-tire-bank-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 20.4
      score: 24.2
      weight: 0.15
    base: 10.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.67
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.7
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/canadian-tire-bank/canadian-tire-bank-2026-07-25T204326.png
security:
- kind: authentication
  name: Canadian Tire Bank Authentication
  slug: canadian-tire-bank-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Canadian Tire Bank Domain Security
  slug: canadian-tire-bank-domain-security
  summary_line: TLSv1.3 · DMARC
slug: canadian-tire-bank
tags:
- Financial Services
- Banking
- Canada
- Schedule I Bank
- Credit Cards
- Mastercard
- Consumer-Driven Banking
website: https://www.ctfs.com
---
