---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: start
  title: ''
  type: Login
  url: https://www.salliemae.com/login/
- group: auth
  href: https://artifacts.apis.io/sallie-mae/security/sallie-mae-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sallie-mae-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.salliemae.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.salliemae.com/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salliemae.com/legal/privacy-policies-and-notices/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SallieMae
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/salliemae
- group: company
  title: ''
  type: Blog
  url: https://www.salliemae.com/resources/
created: '2026-07-23'
description: 'Sallie Mae Bank is a Utah state-chartered industrial bank (industrial loan company) founded on November 28, 2005 and headquartered in Salt Lake City, Utah, operating as the FDIC-insured banking subsidiary (FDIC cert #58177) of SLM Corporation (NASDAQ SLM), the publicly traded, S&P 400 consumer-finance company best known as the largest originator of private student loans in the United States. Beyond student and education lending, the bank offers retail deposit products including high-yield savings accounts, money market accounts, and certificates of deposit through salliemae.com. Sallie Mae Bank does not operate a first-party public developer program - there is no developer.salliemae.com portal, no api.salliemae.com host, and no published OpenAPI/Swagger definitions. Consumer account and transaction data is reachable only on a permissioned basis through third-party data aggregators (historically Plaid), and no first-party FDX data-access API or published CFPB Section 1033 data-rights
  posture could be confirmed. This is an identity-only, aggregator-access record reflecting the honest reality that this institution exposes no public API surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Sallie Mae Bank
nav: Providers
network: true
overview: 'Sallie Mae Bank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Industrial Bank, and Student Loans.


  Sallie Mae Bank''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.39
      facet: regulatory
      mean: 20.4
      score: 4.5
      weight: 0.15
    base: 8.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.64
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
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
  previous_composite: 5.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sallie-mae/sallie-mae-2026-09-02T154327.png
security:
- kind: domain-security
  name: Sallie Mae Bank Domain Security
  slug: sallie-mae-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sallie-mae
tags:
- Financial Services
- Banking
- United States
- Industrial Bank
- Student Loans
- Savings
- Consumer Finance
website: https://www.salliemae.com/
---
