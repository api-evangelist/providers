---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: TradingPal Agentic Access
  operation_count: 24
  slug: tradingpal-io-agentic-access
  summary_line: 24 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.tradingpal.io/api/v1
  baseurl_source: declared
  description: The calling key, its plan and its limits.
  name: TradingPal Account API
  slug: tradingpal-io-account-api
- baseURL: https://api.tradingpal.io/api/v1
  baseurl_source: declared
  description: 'The keyless demo: real answers for a fixed set of symbols, so an agent can show TradingPal working before its user has a key.'
  name: TradingPal Demo API
  slug: tradingpal-io-demo-api
- baseURL: https://api.tradingpal.io/api/v1
  baseurl_source: declared
  description: 'Agent onboarding: the index, the reference (llms.txt), the installable skill and this document. Keyless.'
  name: TradingPal Docs API
  slug: tradingpal-io-docs-api
- baseURL: https://api.tradingpal.io/api/v1
  baseurl_source: declared
  description: The five pattern families with their 20-year track record, and the symbols the nightly covers. Keyless.
  name: TradingPal Families API
  slug: tradingpal-io-families-api
- baseURL: https://api.tradingpal.io/api/v1
  baseurl_source: declared
  description: Key management for the signed-in site user, authenticated by the site session cookie rather than an API key.
  name: TradingPal Keys API
  slug: tradingpal-io-keys-api
- baseURL: https://api.tradingpal.io/api/v1
  baseurl_source: declared
  description: Current setups, past occurrences and chart images on any ticker. Need a key.
  name: TradingPal Patterns API
  slug: tradingpal-io-patterns-api
- baseURL: https://api.tradingpal.io/api/v1
  baseurl_source: declared
  description: What the nightly scan found across the whole market, ranked as the screener ranks it. Needs a key; no ticker needs to be tracked.
  name: TradingPal Scan API
  slug: tradingpal-io-scan-api
- baseURL: https://api.tradingpal.io/api/v1
  baseurl_source: declared
  description: The account's tracked tickers, the same list as the site's My watchlist.
  name: TradingPal Tickers API
  slug: tradingpal-io-tickers-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/tradingpal-io/capabilities/tradingpal-io-capability-edges.yml
  title: TradingPal Business Capability Map
  type: CapabilityMap
  url: capabilities/tradingpal-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tradingpal-io/agentic-access/tradingpal-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tradingpal-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tradingpal-io/plans/tradingpal-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tradingpal-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tradingpal-io/rules/tradingpal-io-rules.yml
  title: ''
  type: Spectral
  url: rules/tradingpal-io-rules.yml
- group: design
  href: https://artifacts.apis.io/tradingpal-io/json-ld/tradingpal-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tradingpal-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/tradingpal-io/vocabulary/tradingpal-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tradingpal-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tradingpal-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tradingpal-io/data-model/tradingpal-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tradingpal-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tradingpal-io/changelog/tradingpal-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tradingpal-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/tradingpal-io/authentication/tradingpal-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tradingpal-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/tradingpal-io/errors/tradingpal-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tradingpal-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tradingpal-io/conformance/tradingpal-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tradingpal-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tradingpal-io/llms/tradingpal-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tradingpal-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/tradingpal-io/well-known/tradingpal-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tradingpal-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/tradingpal-io/hosts/tradingpal-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tradingpal-io-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://tradingpal.io/support
- group: start
  title: ''
  type: SignUp
  url: https://tradingpal.io/account/signup
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tradingpal.io/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://tradingpal.io/developers/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://tradingpal.io/developers/changelog
- group: auth
  href: https://artifacts.apis.io/tradingpal-io/scopes/tradingpal-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tradingpal-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/tradingpal-io/security/tradingpal-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradingpal-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tradingpal.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tradingpal.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tradingpal.io/privacy
created: '2026-11-26'
description: TradingPal provides a stock and cryptocurrency scanner that identifies momentum breakout patterns across thousands of assets each night. Users receive entry, stop, and target recommendations for each setup, with optional edge filters to focus on the most promising opportunities. The service aims to automate breakout research, reducing the need for manual chart monitoring.
image: https://tradingpal.io/og/tradingpal-v4.jpg
json_schemas:
- name: FilterTrackRecord
  property_count: 15
  slug: tradingpal-io-filter-track-record
- name: Index
  property_count: 12
  slug: tradingpal-io-index
- name: Me
  property_count: 11
  slug: tradingpal-io-me
- name: Patterns
  property_count: 12
  slug: tradingpal-io-patterns
- name: Scan
  property_count: 13
  slug: tradingpal-io-scan
- name: Similar
  property_count: 15
  slug: tradingpal-io-similar
jsonld:
- class_count: 21
  name: Tradingpal Io Context
  property_count: 116
  slug: tradingpal-io-context
layout: provider
modified: '2026-11-26'
name: TradingPal
nav: Providers
network: true
overview: 'TradingPal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Demo API, Docs API, and 5 more. Tagged areas include Finance, Stock Market, Cryptocurrency, Trading Tools, and Breakout Scanner.


  The TradingPal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TradingPal''s developer surface includes changelog, authentication, support, signup flow, getting-started guide, API reference, and 19 more developer resources.'
plans:
- name: TradingPal Plans Pricing
  plan_count: 3
  slug: tradingpal-io-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 118
  extends:
  - spectral:oas
  name: TradingPal API Rules
  rule_count: 77
  severity_counts:
    error: 70
    hint: 0
    info: 2
    warn: 5
  slug: tradingpal-io-rules
scopes:
- name: TradingPal Scopes
  scope_count: 1
  slug: tradingpal-io-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.99
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TradingPal Authentication
  slug: tradingpal-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: TradingPal Domain Security
  slug: tradingpal-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: tradingpal-io-manage-keys
  slug: tradingpal-io-manage-keys
  url: https://artifacts.apis.io/tradingpal-io/skills/tradingpal-io-manage-keys.md
slug: tradingpal-io
tags:
- Finance
- Stock Market
- Cryptocurrency
- Trading Tools
- Breakout Scanner
website: https://tradingpal.io/
---
