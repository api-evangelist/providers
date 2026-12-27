---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Shumi AI Agentic Access
  operation_count: 41
  slug: shumi-ai-agentic-access
  summary_line: 41 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.shumi.ai
  baseurl_source: declared
  description: Your plan.
  name: Shumi AI Account API
  slug: shumi-ai-account-api
- baseURL: https://api.shumi.ai
  baseurl_source: declared
  description: Questions in plain words, answered by Shumi.
  name: Shumi AI Ask API
  slug: shumi-ai-ask-api
- baseURL: https://api.shumi.ai
  baseurl_source: declared
  description: Category listings, membership, and sentiment.
  name: Shumi AI Categories API
  slug: shumi-ai-categories-api
- baseURL: https://api.shumi.ai
  baseurl_source: declared
  description: Single-asset lookup, risk context, sentiment, and history.
  name: Shumi AI Coins API
  slug: shumi-ai-coins-api
- baseURL: https://api.shumi.ai
  baseurl_source: declared
  description: Market-wide prices, breadth, and baselines.
  name: Shumi AI Market API
  slug: shumi-ai-market-api
- baseURL: https://api.shumi.ai
  baseurl_source: declared
  description: 'Real-world assets that trade as perps: stocks, ETFs, metals, commodities, indices and FX.'
  name: Shumi AI RWA API
  slug: shumi-ai-rwa-api
- baseURL: https://api.shumi.ai
  baseurl_source: declared
  description: Crowd sentiment and narrative momentum.
  name: Shumi AI Sentiment API
  slug: shumi-ai-sentiment-api
- baseURL: https://api.shumi.ai
  baseurl_source: declared
  description: Live NDJSON streams.
  name: Shumi AI Streaming API
  slug: shumi-ai-streaming-api
- baseURL: https://api.shumi.ai
  baseurl_source: declared
  description: Watched holders, wallets, baskets, and transcripts.
  name: Shumi AI Tracking API
  slug: shumi-ai-tracking-api
- baseURL: https://api.shumi.ai
  baseurl_source: declared
  description: Regime, funding, futures, pairs, and per-coin verdicts.
  name: Shumi AI Trade decisions API
  slug: shumi-ai-trade-decisions-api
- baseURL: https://api.shumi.ai
  baseurl_source: declared
  description: Scheduled token unlocks for one coin or across the market.
  name: Shumi AI Unlocks API
  slug: shumi-ai-unlocks-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/shumi-ai/capabilities/shumi-ai-capability-edges.yml
  title: Shumi AI Business Capability Map
  type: CapabilityMap
  url: capabilities/shumi-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shumi-ai/agentic-access/shumi-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shumi-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/shumi-ai/plans/shumi-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shumi-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shumi-ai/rules/shumi-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/shumi-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/shumi-ai/json-ld/shumi-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shumi-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/shumi-ai/vocabulary/shumi-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shumi-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/shumi-ai/data-model/shumi-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shumi-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/shumi-ai/cli/shumi-ai-cli.yml
  title: ''
  type: CLI
  url: cli/shumi-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/shumi-ai/changelog/shumi-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/shumi-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/shumi-ai/authentication/shumi-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shumi-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/shumi-ai/errors/shumi-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shumi-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shumi-ai/conformance/shumi-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shumi-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shumi-ai/llms/shumi-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shumi-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/shumi-ai/a2a/shumi-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/shumi-ai-a2a.yml
- group: other
  href: https://artifacts.apis.io/shumi-ai/hosts/shumi-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shumi-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/shumi-ai/vendors/shumi-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shumi-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shumi.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shumi.ai/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.shumi.ai/platform/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://shumi.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.shumi.ai/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shumi.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.shumi.ai/api-reference/introduction
- group: auth
  href: https://artifacts.apis.io/shumi-ai/security/shumi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shumi-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shumi.ai/
created: '2026-11-24'
description: Shumi AI provides AI‑powered cryptocurrency research and market analysis tools. It offers trend studies, sentiment scoring, token analytics, and mechanical trading insights through a web app, CLI, and MCP integration. Users can query market regimes, identify over‑leveraged assets, and receive trade plans for various coins, all powered by multimodal AI models.
image: https://shumi.ai/images/og-home.png
json_schemas:
- name: Envelope
  property_count: 3
  slug: shumi-ai-envelope
jsonld:
- class_count: 2
  name: Shumi Ai Context
  property_count: 4
  slug: shumi-ai-context
layout: provider
modified: '2026-11-24'
name: Shumi AI
nav: Providers
network: true
overview: 'Shumi AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, Ask API, Categories API, and 8 more. Tagged areas include Company, Artificial Intelligence, Cryptocurrency, Market Analysis, and Trading.


  The Shumi AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Shumi AI''s developer surface includes CLI, changelog, authentication, pricing, getting-started guide, documentation, API reference, and 18 more developer resources.'
plans:
- name: Shumi AI Plans Pricing
  plan_count: 4
  slug: shumi-ai-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Shumi AI API Rules
  rule_count: 54
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 4
  slug: shumi-ai-rules
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.13
      facet: regulatory
      mean: 20.6
      score: 21.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.03
  coverage:
    artifact_dirs: 25
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 63.2
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Shumi AI Authentication
  slug: shumi-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Shumi AI Domain Security
  slug: shumi-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shumi-ai
tags:
- Company
- Artificial Intelligence
- Cryptocurrency
- Market Analysis
- Trading
website: https://shumi.ai/
---
