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
- group: auth
  href: https://artifacts.apis.io/stockpile/security/stockpile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stockpile-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stockpile.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/StockpileInc
- group: build
  href: https://artifacts.apis.io/stockpile/packages/stockpile-packages.yml
  title: ''
  type: Packages
  url: packages/stockpile-packages.yml
- group: design
  href: https://artifacts.apis.io/stockpile/components/stockpile-components.yml
  title: ''
  type: Components
  url: components/stockpile-components.yml
- group: design
  href: https://artifacts.apis.io/stockpile/lifecycle/stockpile-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stockpile-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/stockpile/llms/stockpile-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stockpile-llms.txt
coverage:
  checked: '2026-08-29'
  detail: Stockpile closed on 2026-04-17 and moved its customers to Public, Stash and Apex; www.stockpile.com now returns 200 for a single CIMI2603-operated gift-card refund form while /fees, /developers, /api and every /.well-known/* path 404, and help., api., developer., docs. and modal.stockpile.com no longer resolve at all.
  evidence:
  - status: 200
    url: https://www.stockpile.com/
  - status: 404
    url: https://www.stockpile.com/.well-known/agent-card.json
  - status: 404
    url: https://www.stockpile.com/openapi.json
  - status: 404
    url: https://www.stockpile.com/developers
  - status: 0
    url: https://help.stockpile.com/
  reason: defunct
  state: none
created: '2026-08-29'
description: Stockpile was a Palo Alto, California consumer investing company — "the money app for families" — that let people buy, sell and gift fractional shares in stocks and ETFs, and that popularized the stock gift card, a physical or digital card redeemed into a brokerage account at Stockpile Investments, Inc. (a FINRA/SIPC member broker-dealer). Alongside custodial kid and teen accounts it sold Family Base and Family Plus subscriptions bundling debit cards and savings. The company wound down on April 17, 2026; customer accounts were moved to Public, Stash and Apex, and www.stockpile.com now serves only a Stockpile gift-card refund request form operated on the issuer's behalf by CIMI2603, Inc. Stockpile never published a public API, developer portal or machine-readable contract; its only public developer surface was an embeddable stock/brand modal, archived in 2016.
image: https://avatars.githubusercontent.com/u/5335174?v=4
layout: provider
modified: '2026-09-15'
name: Stockpile
nav: Providers
network: true
overview: Stockpile is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Investing, Brokerage, and Fractional Shares.
random_paper: 14
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stockpile/stockpile-2026-09-02T160915.png
security:
- kind: domain-security
  name: Stockpile Domain Security
  slug: stockpile-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stockpile
tags:
- Company
- Financial Services
- Investing
- Brokerage
- Fractional Shares
- Stock Gifting
- Gift Cards
- Consumer Finance
- Defunct
website: https://www.stockpile.com/
---
