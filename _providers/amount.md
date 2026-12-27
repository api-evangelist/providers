---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://amount.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.fisglobal.com/products/fis-origination-suite — a different registrable domain (amount.com -> fisglobal.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  url: https://www.fisglobal.com/insights
- group: auth
  href: https://artifacts.apis.io/amount/security/amount-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amount-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://amount.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/amount
created: '2026-07-17'
description: Amount is a Chicago-based financial technology company that provides banks, credit unions, and fintechs with a digital lending and account-origination platform. Spun out of the consumer lender Avant in 2020 and backed by QED Investors, Amount delivers configurable software for personal loans, point-of-sale and buy-now-pay-later financing, deposit and account opening, and integrated fraud, identity verification, and decisioning. Its product API is delivered to enterprise banking customers through a private, credentialed developer portal (docs.amount.com) rather than a public self-serve API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amount.png
layout: provider
modified: '2026-10-06'
name: Amount
nav: Providers
network: true
overview: 'Amount is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Banking, and Financial Services.


  Amount''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.66
      facet: regulatory
      mean: 20.4
      score: 2.7
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.25
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amount/amount-2026-10-11T141737.png
security:
- kind: domain-security
  name: Amount Domain Security
  slug: amount-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: amount
tags:
- Company
- Fintech
- Lending
- Banking
- Financial Services
- Loan Origination
- Account Opening
- Fraud Prevention
- Decisioning
- Buy Now Pay Later
website: https://amount.com
---
