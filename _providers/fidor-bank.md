---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
- description: 'Fidor''s REST API for Customers, Accounts, Transfers, Transactions and Account Information, secured with OAuth2 (authorization-code flow). Now retired: the sandbox (*.sandbox.fidor.com) and production '
  name: Fidor Germany Banking API
  slug: fidor-germany-banking-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/fidor-bank/security/fidor-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fidor-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fidor.de
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/fidor/fidor_api/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/fidor/fidor_api/blob/master/LICENSE
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fidor
- group: build
  href: https://artifacts.apis.io/fidor-bank/packages/fidor-bank-packages.yml
  title: ''
  type: Packages
  url: packages/fidor-bank-packages.yml
- group: build
  href: https://artifacts.apis.io/fidor-bank/packages/fidor-bank-packages.yml
  title: ''
  type: SDKs
  url: packages/fidor-bank-packages.yml
- group: auth
  href: https://artifacts.apis.io/fidor-bank/authentication/fidor-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fidor-bank-authentication.yml
- group: design
  href: https://artifacts.apis.io/fidor-bank/lifecycle/fidor-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fidor-bank-lifecycle.yml
created: '2026-07-17'
description: 'Fidor Bank was a German digital challenger bank founded in Munich in 2009 and an early pioneer of Banking-as-a-Service and open banking through its fidorOS / bankOS middleware platform and public REST API, which covered Customers, Accounts, Transfers, Transactions and Account Information over an OAuth2 authorization-code flow. Fidor was acquired by France''s Groupe BPCE in 2016; following years of post-acquisition integration struggles the bank ceased business operations in mid-2023 and entered liquidation. Its developer portal (fidor.com) is now a parked domain and the sandbox and production API hosts are offline. The surviving first-party developer artifacts are the archived official Ruby client (RubyGems: fidor_api, by Fidor Solutions AG) and the github.com/fidor organization. This is a retired provider retained for historical reference.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fidor-bank.png
layout: provider
modified: '2026-09-16'
name: Fidor Bank
nav: Providers
network: true
overview: 'Fidor Bank is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Banking as a Service, and Open Banking.


  Fidor Bank''s developer surface includes authentication and 8 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  lifecycle: defunct
  open_source:
    applies: true
    score: 0.0
  previous_composite: 0.0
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
screenshot: https://apis.io/screenshots/fidor-bank/fidor-bank-2026-07-25T214428.png
security:
- kind: authentication
  name: Fidor Bank Authentication
  slug: fidor-bank-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Fidor Bank Domain Security
  slug: fidor-bank-domain-security
  summary_line: TLSv1.3
slug: fidor-bank
tags:
- Company
- Fintech
- Banking
- Banking as a Service
- Open Banking
- Digital Bank
- Neobank
- Germany
- Retired
website: https://fidor.de
---
