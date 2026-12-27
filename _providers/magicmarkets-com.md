---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: MagicMarkets Agentic Access
  operation_count: 25
  slug: magicmarkets-com-agentic-access
  summary_line: 25 operations · 10 acting
api_count: 1
apis:
- baseURL: https://magicmarkets.com/v2
  baseurl_source: declared
  description: 'Account-level information: current balance, open stake, and smart credit, all in USDT.'
  name: MagicMarkets Account API
  slug: magicmarkets-com-account-api
- baseURL: https://magicmarkets.com/v2
  baseurl_source: declared
  description: 'Create, retrieve and close betslips. Quotes arrive asynchronously as a single `price_list` (stakes in USDT): poll `GET /v2/betslips/{betslip_id}/` or watch the stream.'
  name: MagicMarkets Betslips API
  slug: magicmarkets-com-betslips-api
- baseURL: https://magicmarkets.com/v2
  baseurl_source: declared
  description: Heartbeat timers that automatically close all open orders when they expire. Use these as a dead-man's switch for automated trading.
  name: MagicMarkets Heartbeats API
  slug: magicmarkets-com-heartbeats-api
- baseURL: https://magicmarkets.com/v2
  baseurl_source: declared
  description: 'Event and market discovery over REST. Entries have the same shape as the stream''s `event` and `offer` entries. For live prices, use the streaming API: it pushes each change as it happens.'
  name: MagicMarkets Market data API
  slug: magicmarkets-com-market-data-api
- baseURL: https://magicmarkets.com/v2
  baseurl_source: declared
  description: 'Place and retrieve orders. All stake fields are converted to USDT. Supports three order formats: normal (match sports), multirunner (outrights), and parlay (accumulators).'
  name: MagicMarkets Orders API
  slug: magicmarkets-com-orders-api
- baseURL: https://magicmarkets.com/v2
  baseurl_source: declared
  description: Exchange rates and bet type information.
  name: MagicMarkets Reference API
  slug: magicmarkets-com-reference-api
- baseURL: https://magicmarkets.com/v2
  baseurl_source: declared
  description: 'Real-time WebSocket stream: event discovery, live prices with stakes in USDT (updated every 2 seconds), and account updates (betslips, quotes, orders, bets, balance) on a single socket. Runs as a sepa'
  name: MagicMarkets Streaming API
  slug: magicmarkets-com-streaming-api-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/magicmarkets-com/capabilities/magicmarkets-com-capability-edges.yml
  title: MagicMarkets Business Capability Map
  type: CapabilityMap
  url: capabilities/magicmarkets-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/magicmarkets-com/agentic-access/magicmarkets-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/magicmarkets-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/magicmarkets-com/rate-limits/magicmarkets-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/magicmarkets-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/magicmarkets-com/rules/magicmarkets-com-rules.yml
  title: ''
  type: Spectral
  url: rules/magicmarkets-com-rules.yml
- group: design
  href: https://artifacts.apis.io/magicmarkets-com/json-ld/magicmarkets-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/magicmarkets-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/magicmarkets-com/vocabulary/magicmarkets-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/magicmarkets-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/magicmarkets-com/data-model/magicmarkets-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/magicmarkets-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/magicmarkets-com/cli/magicmarkets-com-cli.yml
  title: ''
  type: CLI
  url: cli/magicmarkets-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/magicmarkets-com/changelog/magicmarkets-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/magicmarkets-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/magicmarkets-com/conventions/magicmarkets-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/magicmarkets-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/magicmarkets-com/authentication/magicmarkets-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/magicmarkets-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/magicmarkets-com/errors/magicmarkets-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/magicmarkets-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/magicmarkets-com/conformance/magicmarkets-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/magicmarkets-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/magicmarkets-com/llms/magicmarkets-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/magicmarkets-com-llms.txt
- group: other
  href: https://artifacts.apis.io/magicmarkets-com/a2a/magicmarkets-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/magicmarkets-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/magicmarkets-com/well-known/magicmarkets-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/magicmarkets-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/magicmarkets-com/hosts/magicmarkets-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/magicmarkets-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/magicmarkets-com/vendors/magicmarkets-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/magicmarkets-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/magicmarkets-com/packages/magicmarkets-com-packages.yml
  title: ''
  type: SDKs
  url: packages/magicmarkets-com-packages.yml
- group: build
  href: https://artifacts.apis.io/magicmarkets-com/packages/magicmarkets-com-packages.yml
  title: ''
  type: Packages
  url: packages/magicmarkets-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://magicmarkets.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://magicmarkets.com/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.magicmarkets.com/traders/getting-started/create-account
- group: docs
  title: ''
  type: APIReference
  url: https://docs.magicmarkets.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/magicmarkets
- group: auth
  href: https://artifacts.apis.io/magicmarkets-com/security/magicmarkets-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magicmarkets-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://magicmarkets.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/magicmarkets/magic-api
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/magicmarkets/magicmarkets-data-feed
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.magicmarkets.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.magicmarkets.com/.well-known/skills/index.json
created: '2026-11-17'
description: MagicMarkets operates a sports prediction market platform allowing serious traders to buy and sell outcomes on a wide range of sports events. It offers zero commission trading, real‑time in‑play markets, and a Learn hub with tutorials. The company is incorporated in Costa Rica (Company Number 3-102-947650) and licensed by Anjouan Gaming. It serves users globally with markets for soccer, basketball, eSports, cricket and more, providing transparent pricing and responsible gambling resources.
image: https://magicmarkets.com/og/og-default-v1.png
json_schemas:
- name: BetslipCreateRequest
  property_count: 9
  slug: magicmarkets-com-betslip-create-request
- name: BetslipListEnvelope
  property_count: 2
  slug: magicmarkets-com-betslip-list-envelope
- name: HeartbeatCancelEnvelope
  property_count: 2
  slug: magicmarkets-com-heartbeat-cancel-envelope
- name: HeartbeatListEnvelope
  property_count: 2
  slug: magicmarkets-com-heartbeat-list-envelope
- name: OrderCreateRequest
  property_count: 16
  slug: magicmarkets-com-order-create-request
- name: OrderListEnvelope
  property_count: 2
  slug: magicmarkets-com-order-list-envelope
jsonld:
- class_count: 40
  name: Magicmarkets Com Context
  property_count: 136
  slug: magicmarkets-com-context
layout: provider
modified: '2026-11-17'
name: MagicMarkets
nav: Providers
network: true
overview: 'MagicMarkets publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Betslips API, Heartbeats API, and 4 more. Tagged areas include Sports, Prediction-Market, Trading, Finance, and Costa-Rica.


  The MagicMarkets catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MagicMarkets'' developer surface includes CLI, changelog, authentication, getting-started guide, API reference, and 26 more developer resources.'
random_paper: 36
rate_limits:
- limit_count: 6
  name: MagicMarkets Rate Limits
  slug: magicmarkets-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: MagicMarkets API Rules
  rule_count: 49
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 9
  slug: magicmarkets-com-rules
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 20.6
      score: 18.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.16
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 52.8
    discoverability: 73.2
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/magicmarkets-com/magicmarkets-com-2026-12-08T225740.png
security:
- kind: authentication
  name: MagicMarkets Authentication
  slug: magicmarkets-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: MagicMarkets Domain Security
  slug: magicmarkets-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: magicmarkets-com
tags:
- Sports
- Prediction-Market
- Trading
- Finance
- Costa-Rica
website: https://magicmarkets.com/
---
