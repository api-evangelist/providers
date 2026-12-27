---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PNL Agentic Access
  operation_count: 22
  slug: pnl-social-agentic-access
  summary_line: 22 operations
api_count: 1
apis:
- description: Provides trader rankings, open positions and market data for Hyperliquid and Solana memecoins via pay-per-call endpoints.
  name: PNL Data API
  slug: pnl-data-api
- baseURL: https://pnl.social
  baseurl_source: declared
  description: The calls API from PNL, for calls.
  name: PNL Calls API
  slug: pnl-social-calls-api
- baseURL: https://pnl.social
  baseurl_source: declared
  description: The candles API from PNL, for candles.
  name: PNL Candles API
  slug: pnl-social-candles-api
- baseURL: https://pnl.social
  baseurl_source: declared
  description: The clans API from PNL, for clans.
  name: PNL Clans API
  slug: pnl-social-clans-api
- baseURL: https://pnl.social
  baseurl_source: declared
  description: The hyperliquid API from PNL, for hyperliquid.
  name: PNL Hyperliquid API
  slug: pnl-social-hyperliquid-api
- baseURL: https://pnl.social
  baseurl_source: declared
  description: The launches API from PNL, for launches.
  name: PNL Launches API
  slug: pnl-social-launches-api
- baseURL: https://pnl.social
  baseurl_source: declared
  description: The launchpads API from PNL, for launchpads.
  name: PNL Launchpads API
  slug: pnl-social-launchpads-api
- baseURL: https://pnl.social
  baseurl_source: declared
  description: The memecoins API from PNL, for memecoins.
  name: PNL Memecoins API
  slug: pnl-social-memecoins-api
- baseURL: https://pnl.social
  baseurl_source: declared
  description: The mindshare API from PNL, for mindshare.
  name: PNL Mindshare API
  slug: pnl-social-mindshare-api
- baseURL: https://pnl.social
  baseurl_source: declared
  description: The perps API from PNL, for perps.
  name: PNL Perps API
  slug: pnl-social-perps-api
- baseURL: https://pnl.social
  baseurl_source: declared
  description: The prices API from PNL, for prices.
  name: PNL Prices API
  slug: pnl-social-prices-api
- baseURL: https://pnl.social
  baseurl_source: declared
  description: The solana API from PNL, for solana.
  name: PNL Solana API
  slug: pnl-social-solana-api
- baseURL: https://pnl.social
  baseurl_source: declared
  description: The theses API from PNL, for theses.
  name: PNL Theses API
  slug: pnl-social-theses-api
- baseURL: https://pnl.social
  baseurl_source: declared
  description: The traders API from PNL, for traders.
  name: PNL Traders API
  slug: pnl-social-traders-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/pnl-social/agentic-access/pnl-social-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pnl-social-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pnl-social/rate-limits/pnl-social-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pnl-social-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pnl-social/plans/pnl-social-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pnl-social-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pnl-social/rules/pnl-social-rules.yml
  title: ''
  type: Spectral
  url: rules/pnl-social-rules.yml
- group: design
  href: https://artifacts.apis.io/pnl-social/vocabulary/pnl-social-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pnl-social-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pnl-social/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pnl-social/conventions/pnl-social-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pnl-social-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://pnl.social/trust
- group: auth
  href: https://artifacts.apis.io/pnl-social/authentication/pnl-social-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pnl-social-authentication.yml
- group: design
  href: https://artifacts.apis.io/pnl-social/errors/pnl-social-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pnl-social-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pnl-social/conformance/pnl-social-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pnl-social-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pnl-social/llms/pnl-social-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pnl-social-llms.txt
- group: agent
  href: https://artifacts.apis.io/pnl-social/mcp/pnl-social-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pnl-social-mcp.yml
- group: auth
  href: https://artifacts.apis.io/pnl-social/well-known/pnl-social-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pnl-social-security.txt
- group: agent
  href: https://artifacts.apis.io/pnl-social/well-known/pnl-social-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pnl-social-well-known.yml
- group: other
  href: https://artifacts.apis.io/pnl-social/hosts/pnl-social-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pnl-social-hosts.yml
- group: other
  href: https://artifacts.apis.io/pnl-social/vendors/pnl-social-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pnl-social-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://pnl.social/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pnl.social/terms
- group: operate
  title: ''
  type: Support
  url: https://pnl.social/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pnl.social/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://pnl.social/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://pnl.social/whats-new
- group: company
  title: ''
  type: Blog
  url: https://pnl.social/blog
- group: docs
  title: ''
  type: APIReference
  url: https://pnl.social/llms.txt
- group: auth
  href: https://artifacts.apis.io/pnl-social/security/pnl-social-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pnl-social-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pnl-social/security/pnl-social-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pnl-social-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pnl.social
- group: docs
  title: ''
  type: Documentation
  url: https://pnl.social/docs
created: '2026-12-23'
description: PNL provides a social layer of on‑chain trading data, exposing who trades, their positions, and performance across Solana memecoins and Hyperliquid perpetuals. Through a single API key, wallets, terminals, launchpads and AI agents can query trader rankings, open positions, and historical records. The service offers a free tier of 500 calls per day and pay‑per‑call pricing for higher volume.
image: https://pnl.social/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at pnl.meme.
  name: PNL MCP Server
  slug: pnl-social-mcp-yml
modified: '2026-12-23'
name: PNL
nav: Providers
network: true
overview: 'PNL publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Calls API, Candles API, Clans API, and 11 more. Tagged areas include Company, Cryptocurrency, Trading, Onchain, and Data.


  The PNL catalog on APIs.io includes 1 Spectral governance ruleset.


  PNL''s developer surface includes authentication, support, pricing, changelog, engineering blog, API reference, documentation, and 22 more developer resources.'
plans:
- name: PNL Plans Pricing
  plan_count: 5
  slug: pnl-social-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 4
  name: PNL Rate Limits
  slug: pnl-social-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: PNL API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 3
  slug: pnl-social-rules
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.91
      facet: regulatory
      mean: 20.6
      score: 40.0
      weight: 0.15
    base: 51.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.53
  coverage:
    artifact_dirs: 20
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 55.8
    developer_ergonomics: 41.2
    discoverability: 85.0
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 40.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: PNL Authentication
  slug: pnl-social-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PNL Domain Security
  slug: pnl-social-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PNL Vulnerability Disclosure
  slug: pnl-social-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pnl-social
tags:
- Company
- Cryptocurrency
- Trading
- Onchain
- Data
website: https://pnl.social
---
