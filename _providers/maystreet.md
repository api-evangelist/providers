---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  - '{''url'': ''https://maystreet.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.lseg.com/en/data-analytics/market-data/data-feeds — a different registrable domain (maystreet.com -> lseg.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Low-latency, near-time market data query API delivered as a streaming WebSockets service so clients can process arbitrarily-sized result sets frame-by-frame without pagination. Publicly documented onl
  name: MayStreet High Performance Query (HPQ) API
  slug: maystreet-high-performance-query-api
- description: Query access to MayStreet's 20+ petabyte Market Data Lake of historical exchange data captured as PCAP and converted to Parquet, exposed as Athena SQL plus a growing set of client functions through th
  name: MayStreet Market Data Lake Query API
  slug: maystreet-data-lake-query-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/maystreet/security/maystreet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maystreet-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/maystreet/authentication/maystreet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/maystreet-authentication.yml
- group: design
  href: https://artifacts.apis.io/maystreet/conventions/maystreet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/maystreet-conventions.yml
- group: design
  href: https://artifacts.apis.io/maystreet/errors/maystreet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/maystreet-problem-types.yml
- group: start
  href: https://artifacts.apis.io/maystreet/sandbox/maystreet-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/maystreet-sandbox.yml
- group: design
  href: https://artifacts.apis.io/maystreet/lifecycle/maystreet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/maystreet-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/maystreet/llms/maystreet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maystreet-llms.txt
- group: company
  title: ''
  type: Website
  url: https://maystreet.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/maystreet
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/maystreet
created: '2026-07-21'
description: MayStreet is a low-latency market data infrastructure vendor founded in 2012 and acquired by London Stock Exchange Group (LSEG) in May 2022, with maystreet.com now redirecting into LSEG's data feeds pages. The company captures full-depth exchange feeds in raw PCAP form across 300+ venues and sells them through the Bellport feed handler (C++ library, on-premises or managed), a 20+ petabyte Market Data Lake of historical tick data (PCAP/Parquet queried via Athena SQL and the Medusa Python client), the cloud Analytics Workbench (JupyterLab), and the High Performance Query (HPQ) streaming WebSocket API for near-time data. Access is sales-gated and entitlement-managed with no self-serve signup or public developer portal; the public API surface that exists is documented through example "springboard" repositories on the MayStreet GitHub organization rather than a docs site.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/maystreet.png
layout: provider
modified: '2026-07-22'
name: MayStreet
nav: Providers
network: true
overview: 'MayStreet is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Market Data, Real-Time, Trading, and Low Latency.


  MayStreet''s developer surface includes authentication, sandbox, and 8 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 20.6
      score: 8.4
      weight: 0.15
    base: 11.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.08
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 8.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maystreet/maystreet-2026-07-22T202504.png
security:
- kind: authentication
  name: MayStreet Authentication
  slug: maystreet-authentication
  summary_line: http-bearer/custom-header · 2 schemes
- kind: domain-security
  name: MayStreet Domain Security
  slug: maystreet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: maystreet
tags:
- Finance
- Market Data
- Real-Time
- Trading
- Low Latency
- Tick Data
- Order Book
- Stocks
- Options
- Feed Handlers
- PCAP
website: https://maystreet.com/
---
