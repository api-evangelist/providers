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
    auth_clarity: served
    cli: half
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Outcometick Agentic Access
  operation_count: 38
  slug: outcometick-com-agentic-access
  summary_line: 38 operations · 15 acting
api_count: 1
apis:
- baseURL: https://outcometick.com
  baseurl_source: declared
  description: Hosted backtester
  name: Outcometick Backtest API
  slug: outcometick-com-backtest-api
- baseURL: https://outcometick.com
  baseurl_source: declared
  description: Archive data; data subscription key
  name: Outcometick Data API
  slug: outcometick-com-data-api
- baseURL: https://outcometick.com
  baseurl_source: declared
  description: No key
  name: Outcometick Public API
  slug: outcometick-com-public-api
- baseURL: https://outcometick.com
  baseurl_source: declared
  description: Buying plans, ranges and credits
  name: Outcometick Purchase API
  slug: outcometick-com-purchase-api
- baseURL: https://outcometick.com
  baseurl_source: declared
  description: Smart-money wallet lists; smart-money key
  name: Outcometick Smart Money API
  slug: outcometick-com-smart-money-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/outcometick-com/capabilities/outcometick-com-capability-edges.yml
  title: Outcometick Business Capability Map
  type: CapabilityMap
  url: capabilities/outcometick-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/outcometick-com/agentic-access/outcometick-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/outcometick-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/outcometick-com/rules/outcometick-com-rules.yml
  title: ''
  type: Spectral
  url: rules/outcometick-com-rules.yml
- group: design
  href: https://artifacts.apis.io/outcometick-com/json-ld/outcometick-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/outcometick-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/outcometick-com/vocabulary/outcometick-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/outcometick-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/outcometick-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/outcometick-com/data-model/outcometick-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/outcometick-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/outcometick-com/cli/outcometick-com-cli.yml
  title: ''
  type: CLI
  url: cli/outcometick-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/outcometick-com/authentication/outcometick-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/outcometick-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/outcometick-com/errors/outcometick-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/outcometick-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/outcometick-com/conformance/outcometick-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/outcometick-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/outcometick-com/llms/outcometick-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/outcometick-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/outcometick-com/well-known/outcometick-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/outcometick-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/outcometick-com/hosts/outcometick-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/outcometick-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/outcometick-com/packages/outcometick-com-packages.yml
  title: ''
  type: SDKs
  url: packages/outcometick-com-packages.yml
- group: build
  href: https://artifacts.apis.io/outcometick-com/packages/outcometick-com-packages.yml
  title: ''
  type: Packages
  url: packages/outcometick-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://outcometick.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://outcometick.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/outcometick/predict.fun-data-samples/releases/latest/download/predict-fun-data-samples.tar.gz
- group: docs
  title: ''
  type: APIReference
  url: https://outcometick.com/docs
- group: auth
  href: https://artifacts.apis.io/outcometick-com/security/outcometick-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outcometick-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://outcometick.com/
created: '2026-11-20'
description: Outcometick provides tick‑level historical data for prediction‑market platforms Polymarket and Predict.fun. Since June 2026 it continuously archives settlement feeds, order‑book snapshots, trade prints and OHLC candles, offering a self‑serve HTTP API with per‑venue pricing. The service includes SDKs, backtesting tools, and community support via Telegram and Discord, targeting quant analysts, developers and researchers needing granular market data.
image: https://outcometick.com/opengraph-image?43ad3b685499b06d
json_schemas:
- name: ApiFile
  property_count: 11
  slug: outcometick-com-api-file
- name: BacktestScope
  property_count: 7
  slug: outcometick-com-backtest-scope
- name: Meta
  property_count: 10
  slug: outcometick-com-meta
- name: Plan
  property_count: 10
  slug: outcometick-com-plan
- name: Quote
  property_count: 15
  slug: outcometick-com-quote
- name: Run
  property_count: 21
  slug: outcometick-com-run
jsonld:
- class_count: 17
  name: Outcometick Com Context
  property_count: 86
  slug: outcometick-com-context
layout: provider
modified: '2026-11-20'
name: Outcometick
nav: Providers
network: true
overview: 'Outcometick publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Backtest API, Data API, Public API, and 2 more. Tagged areas include Data, Finance, Cryptocurrency, and Market Data.


  The Outcometick catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Outcometick''s developer surface includes CLI, authentication, changelog, API reference, and 18 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Outcometick API Rules
  rule_count: 63
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 9
  slug: outcometick-com-rules
score:
  band: thin
  composite: 37.2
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
    base: 38.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.17
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 66.0
    developer_ergonomics: 36.6
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Outcometick Authentication
  slug: outcometick-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Outcometick Domain Security
  slug: outcometick-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: outcometick-com-purchase-plan
  slug: outcometick-com-purchase-plan
  url: https://artifacts.apis.io/outcometick-com/skills/outcometick-com-purchase-plan.md
- name: outcometick-com-run-backtest
  slug: outcometick-com-run-backtest
  url: https://artifacts.apis.io/outcometick-com/skills/outcometick-com-run-backtest.md
slug: outcometick-com
tags:
- Data
- Finance
- Cryptocurrency
- Market Data
website: https://outcometick.com/
---
