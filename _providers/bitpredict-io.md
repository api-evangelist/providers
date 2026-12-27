---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://app.bitpredict.io
  baseurl_source: declared
  description: 'Keyless, CORS-open GET endpoints on app.bitpredict.io that serve the live BitPredict crowd read for one crypto asset (price, trailing-24h up/down split, 24h crowd accuracy and call volume, CDN-cached '
  name: BitPredict Public Crowd API
  slug: bitpredict-public-crowd-api
- description: Public, read-only remote MCP server (streamable HTTP, no key and no sign-in) that lets AI assistants read what BitPredict members are calling on a coin, the Daily Call, and the crowd record on settled
  name: BitPredict MCP Server
  slug: bitpredict-mcp-server
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/bitpredict-io/plans/bitpredict-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bitpredict-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bitpredict-io/rules/bitpredict-io-rules.yml
  title: ''
  type: Spectral
  url: rules/bitpredict-io-rules.yml
- group: design
  href: https://artifacts.apis.io/bitpredict-io/json-ld/bitpredict-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bitpredict-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/bitpredict-io/vocabulary/bitpredict-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bitpredict-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bitpredict-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bitpredict-io/data-model/bitpredict-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bitpredict-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/bitpredict-io/components/bitpredict-io-components.yml
  title: ''
  type: Components
  url: components/bitpredict-io-components.yml
- group: design
  href: https://artifacts.apis.io/bitpredict-io/conventions/bitpredict-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bitpredict-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bitpredict-io/authentication/bitpredict-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitpredict-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/bitpredict-io/conformance/bitpredict-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitpredict-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/bitpredict-io/overlays/bitpredict-io-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bitpredict-io-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bitpredict-io/llms/bitpredict-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitpredict-io-llms.txt
- group: build
  href: https://artifacts.apis.io/bitpredict-io/mcp/bitpredict-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/bitpredict-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bitpredict-io/mcp/bitpredict-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bitpredict-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/bitpredict-io/hosts/bitpredict-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bitpredict-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/bitpredict-io/integrations/bitpredict-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/bitpredict-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bitpredict-io/vendors/bitpredict-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bitpredict-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bitpredict-io/security/bitpredict-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitpredict-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bitpredict.io/
- group: docs
  title: ''
  type: Documentation
  url: https://app.bitpredict.io/developers
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.bitpredict.io/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bitpredict.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bitpredict.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bitpredict.io/terms
- group: start
  title: ''
  type: SignUp
  url: https://app.bitpredict.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.bitpredict.io/
- group: company
  title: ''
  type: Blog
  url: https://www.bitpredict.io/crypto-news
created: '2026-12-24'
description: 'BitPredict is a free-to-play crypto price-prediction game and public accuracy leaderboard: members call whether one of roughly two hundred crypto assets goes up or down over a set window, each call is timestamped, published as a permanent receipt and settled automatically against Binance market data, and no money is ever staked. For developers it publishes a keyless, CORS-open public REST API serving the live crowd read per asset (price, bull/bear split, 24h crowd accuracy, call volume) and a hash-chained settlement digest anyone can re-verify, an embeddable SVG/iframe crowd widget, API keys for Elite members, and a public read-only remote MCP server listed in the official MCP registry.'
image: https://www.bitpredict.io/icon-512.png
json_schemas:
- name: GetApiPublicSettlementDigestResponse
  property_count: 4
  slug: bitpredict-io-get-api-public-settlement-digest-response
jsonld:
- class_count: 1
  name: Bitpredict Io Context
  property_count: 4
  slug: bitpredict-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.bitpredict.io over streamable HTTP; 4 tools listed.
  name: BitPredict MCP Server
  slug: bitpredict
modified: '2026-12-24'
name: BitPredict
nav: Providers
network: true
overview: 'BitPredict is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Public Crowd API, and 1 more. Tagged areas include Company, Cryptocurrency, Prediction Markets, Sentiment, and Leaderboards.


  The BitPredict catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BitPredict''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, and 22 more developer resources.'
plans:
- name: BitPredict Plans Pricing
  plan_count: 3
  slug: bitpredict-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: BitPredict Rate Limits
  slug: bitpredict-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: BitPredict API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: bitpredict-io-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 20.6
      score: 25.1
      weight: 0.15
    base: 34.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.32
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BitPredict Authentication
  slug: bitpredict-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: BitPredict Domain Security
  slug: bitpredict-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: read-crowd-sentiment
  slug: bitpredict-io-read-crowd-sentiment
  url: https://artifacts.apis.io/bitpredict-io/skills/bitpredict-io-read-crowd-sentiment.md
- name: verify-settlement-chain
  slug: bitpredict-io-verify-settlement-chain
  url: https://artifacts.apis.io/bitpredict-io/skills/bitpredict-io-verify-settlement-chain.md
slug: bitpredict-io
tags:
- Company
- Cryptocurrency
- Prediction Markets
- Sentiment
- Leaderboards
- MCP
- Gaming
- Market Data
website: https://bitpredict.io/
---
