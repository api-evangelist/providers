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
- group: agent
  href: https://artifacts.apis.io/coinroutes/llms/coinroutes-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coinroutes-llms.txt
- group: other
  href: https://artifacts.apis.io/coinroutes/hosts/coinroutes-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coinroutes-hosts.yml
- group: other
  href: https://artifacts.apis.io/coinroutes/vendors/coinroutes-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coinroutes-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coinroutes.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://coinroutes.com/insights/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CoinRoutes
- group: auth
  href: https://artifacts.apis.io/coinroutes/security/coinroutes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coinroutes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coinroutes.com/
- group: other
  href: https://artifacts.apis.io/coinroutes/privacy/coinroutes-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coinroutes-privacy-policy.yml
coverage:
  checked: '2026-10-09'
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine-readable contract found on discovered hosts.
  evidence:
  - status: 0
    url: https://api.coinroutes.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-09'
description: CoinRoutes provides an institutional algorithmic crypto trading platform offering portfolio management, risk solutions, and execution across multiple digital asset exchanges. The company delivers award‑winning algorithms, real‑time market data, advanced charting, and order management tools for asset managers, prop traders, and prime brokers.
image: https://coinroutes.com/og-image.png
layout: provider
modified: '2026-10-09'
name: CoinRoutes
nav: Providers
network: true
overview: CoinRoutes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Algorithmic Trading, Cryptocurrency, Institutional Trading, Portfolio Management, and Risk Management.
random_paper: 19
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.09
      facet: regulatory
      mean: 20.6
      score: 6.7
      weight: 0.15
    base: 8.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.81
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 6.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coinroutes/coinroutes-2026-11-03T124820.png
security:
- kind: domain-security
  name: CoinRoutes Domain Security
  slug: coinroutes-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coinroutes
tags:
- Algorithmic Trading
- Cryptocurrency
- Institutional Trading
- Portfolio Management
- Risk Management
- Execution Services
website: https://coinroutes.com/
---
