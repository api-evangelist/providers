---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - rate-limits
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
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free, read-only remote MCP server (streamable HTTP, no account and no key) that returns live Bitcoin power-law readings from the same daily refit as the btclaw.io dashboard -- the current price agains
  name: Bitcoin Power Law MCP Server
  slug: btclaw-io-mcp-server
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/btclaw-io/rate-limits/btclaw-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/btclaw-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/btclaw-io/plans/btclaw-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/btclaw-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/btclaw-io/components/btclaw-io-components.yml
  title: ''
  type: Components
  url: components/btclaw-io-components.yml
- group: design
  href: https://artifacts.apis.io/btclaw-io/conventions/btclaw-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/btclaw-io-conventions.yml
- group: agent
  href: https://artifacts.apis.io/btclaw-io/llms/btclaw-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/btclaw-io-llms.txt
- group: other
  href: https://artifacts.apis.io/btclaw-io/hosts/btclaw-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/btclaw-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/btclaw-io/security/btclaw-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/btclaw-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://btclaw.io/
- group: docs
  title: ''
  type: Documentation
  url: https://btclaw.io/learn/what-is-the-bitcoin-power-law/
- group: start
  title: ''
  type: GettingStarted
  url: https://btclaw.io/agents/
created: '2026-12-24'
description: Bitcoin Power Law (btclaw.io, branded BTC Power Law) is a free live dashboard that tracks the Bitcoin price against a power-law trend, an ordinary least squares fit of log10(price) on log10(days since the genesis block), refit daily at 03:00 UTC on the full Coin Metrics history, with lower (0.36x) and upper (3x) bands. It offers a calculator, savings and retirement planners, embeddable widgets, and a free, read-only remote MCP server that lets AI agents query the same numbers. Educational, not investment advice.
image: https://btclaw.io/icons/icon-192.png
layout: provider
mcp_servers:
- description: 'Live Bitcoin power-law readings: today''s price against the trend, trend and band values on any date, and when the trend reaches a price.'
  name: Bitcoin Power Law (btclaw.io) MCP server
  slug: btclaw
modified: '2026-12-24'
name: Bitcoin Power Law
nav: Providers
network: true
overview: 'Bitcoin Power Law is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bitcoin, Cryptocurrency, Market Data, and MCP.


  Bitcoin Power Law''s developer surface includes documentation, getting-started guide, and 8 more developer resources.'
plans:
- name: Bitcoin Power Law Plans Pricing
  plan_count: 1
  slug: btclaw-io-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Bitcoin Power Law Rate Limits
  slug: btclaw-io-rate-limits
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 20.6
      score: 7.4
      weight: 0.15
    base: 17.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.57
  coverage:
    artifact_dirs: 12
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bitcoin Power Law Domain Security
  slug: btclaw-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: btclaw-io
tags:
- Company
- Bitcoin
- Cryptocurrency
- Market Data
- MCP
- Financial Modeling
website: https://btclaw.io/
---
