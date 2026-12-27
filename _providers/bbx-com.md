---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public read‑only market data API providing JSON price, volume, order book, open interest, index price and funding rate data for BBX spot and perpetual markets.
  name: BBX DEX Public Market Data API
  slug: bbx-dex-public-market-data-api
- baseURL: https://open.bbx.com
  baseurl_source: declared
  description: BBX API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: BBX API
  slug: bbx-com-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/bbx-com/rules/bbx-com-rules.yml
  title: ''
  type: Spectral
  url: rules/bbx-com-rules.yml
- group: design
  href: https://artifacts.apis.io/bbx-com/vocabulary/bbx-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bbx-com-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/bbx-com/authentication/bbx-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bbx-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/bbx-com/conformance/bbx-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bbx-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bbx-com/llms/bbx-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bbx-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/bbx-com/well-known/bbx-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bbx-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/bbx-com/hosts/bbx-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bbx-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bbx-com/vendors/bbx-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bbx-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://bbx.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bbx.com/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bbx.com/getting-started/llms.txt
- group: auth
  href: https://artifacts.apis.io/bbx-com/security/bbx-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bbx-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bbx.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bbx.com/bbx-dex-public-api/overview
coverage:
  checked: '2026-12-25'
  detail: Documentation provides market data details but no OpenAPI or other machine‑readable contract is available.
  evidence:
  - status: 200
    url: https://docs.bbx.com/bbx-dex-public-api/overview
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: BBX is a stablecoin‑based trading platform that enables users to buy US and Hong Kong stocks using USDT or USDC. It offers spot and perpetual contracts, providing market data such as prices, trading volume, order books, open interest, index prices and funding rates through a public, read‑only API that requires no authentication. The platform also supports deposits, transfers and withdrawals, and aims to bridge traditional equities with crypto assets.
image: https://webassets.bbx.com/static/images/og-large-default.png
layout: provider
modified: '2026-12-25'
name: BBX
nav: Providers
network: true
overview: 'BBX is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Trading, Stocks, and Cryptocurrency.


  The BBX catalog on APIs.io includes 1 Spectral governance ruleset.


  BBX''s developer surface includes authentication, getting-started guide, documentation, and 11 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: BBX API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: bbx-com-rules
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.17
      facet: regulatory
      mean: 20.6
      score: 19.5
      weight: 0.15
    base: 21.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.41
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BBX Authentication
  slug: bbx-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BBX Domain Security
  slug: bbx-com-domain-security
  summary_line: TLSv1.3
slug: bbx-com
tags:
- Company
- Finance
- Trading
- Stocks
- Cryptocurrency
website: https://bbx.com/
---
