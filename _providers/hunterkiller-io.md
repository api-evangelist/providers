---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Hunter Killer Agentic Access
  operation_count: 22
  slug: hunterkiller-io-agentic-access
  summary_line: 22 operations · 3 acting
api_count: 2
apis:
- baseURL: https://hunterkiller.io
  baseurl_source: declared
  description: Free, no-auth, rate-limited JSON API publishing Hunter Killer's delayed liquidation tape, per-coin teasers and its measured accuracy track record, for integrations, research and independent verificati
  name: Hunter Killer Public API
  slug: public-api
- baseURL: https://hunterkiller.io
  baseurl_source: declared
  description: Liquidation levels for trading bots - the nearest liquidation walls above and below the mark price per coin, each with price, side, USD size, signed distance, age and an evidence label, plus batch rea
  name: Hunter Killer Liquidation Levels API
  slug: levels-api
- baseURL: https://hunterkiller.io
  baseurl_source: declared
  description: The agents API from Hunter Killer, for agents.
  name: Hunter Killer Agents API
  slug: hunterkiller-io-agents-api
- baseURL: https://hunterkiller.io
  baseurl_source: declared
  description: The desk-read API from Hunter Killer, for desk-read.
  name: Hunter Killer Desk Read API
  slug: hunterkiller-io-desk-read-api
- baseURL: https://hunterkiller.io
  baseurl_source: declared
  description: The Feeds API from Hunter Killer, for feeds.
  name: Hunter Killer Feeds API
  slug: hunterkiller-io-feeds-api
- baseURL: https://hunterkiller.io
  baseurl_source: declared
  description: The Healthz API from Hunter Killer, for healthz.
  name: Hunter Killer Healthz API
  slug: hunterkiller-io-healthz-api
- baseURL: https://hunterkiller.io
  baseurl_source: declared
  description: The Proof API from Hunter Killer, for proof.
  name: Hunter Killer Proof API
  slug: hunterkiller-io-proof-api
- baseURL: https://hunterkiller.io
  baseurl_source: declared
  description: The Receipts.json API from Hunter Killer, for receipts.json.
  name: Hunter Killer Receipts.json API
  slug: hunterkiller-io-receipts-json-api
- baseURL: https://hunterkiller.io
  baseurl_source: declared
  description: The .well Known API from Hunter Killer, for .well known.
  name: Hunter Killer .well Known API
  slug: hunterkiller-io-well-known-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/hunterkiller-io/agentic-access/hunterkiller-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hunterkiller-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hunterkiller-io/rate-limits/hunterkiller-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hunterkiller-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hunterkiller-io/plans/hunterkiller-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hunterkiller-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hunterkiller-io/rules/hunterkiller-io-rules.yml
  title: ''
  type: Spectral
  url: rules/hunterkiller-io-rules.yml
- group: design
  href: https://artifacts.apis.io/hunterkiller-io/json-ld/hunterkiller-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hunterkiller-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/hunterkiller-io/vocabulary/hunterkiller-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hunterkiller-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hunterkiller-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hunterkiller-io/data-model/hunterkiller-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hunterkiller-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/hunterkiller-io/changelog/hunterkiller-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hunterkiller-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/hunterkiller-io/conventions/hunterkiller-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hunterkiller-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hunterkiller-io/security/hunterkiller-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/hunterkiller-io-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/hunterkiller-io/lifecycle/hunterkiller-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/hunterkiller-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hunterkiller-io/lifecycle/hunterkiller-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hunterkiller-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hunterkiller-io/errors/hunterkiller-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/hunterkiller-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/hunterkiller-io/errors/hunterkiller-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hunterkiller-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hunterkiller-io/conformance/hunterkiller-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hunterkiller-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/hunterkiller-io/overlays/hunterkiller-io-levels-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hunterkiller-io-levels-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hunterkiller-io/llms/hunterkiller-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hunterkiller-io-llms.txt
- group: other
  href: https://artifacts.apis.io/hunterkiller-io/a2a/hunterkiller-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hunterkiller-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/hunterkiller-io/mcp/hunterkiller-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/hunterkiller-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hunterkiller-io/mcp/hunterkiller-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hunterkiller-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/hunterkiller-io/well-known/hunterkiller-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hunterkiller-io-security.txt
- group: agent
  href: https://artifacts.apis.io/hunterkiller-io/well-known/hunterkiller-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hunterkiller-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/hunterkiller-io/hosts/hunterkiller-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hunterkiller-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/hunterkiller-io/integrations/hunterkiller-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hunterkiller-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hunterkiller-io/vendors/hunterkiller-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hunterkiller-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/hunterkiller-io/packages/hunterkiller-io-packages.yml
  title: ''
  type: SDKs
  url: packages/hunterkiller-io-packages.yml
- group: build
  href: https://artifacts.apis.io/hunterkiller-io/packages/hunterkiller-io-packages.yml
  title: ''
  type: Packages
  url: packages/hunterkiller-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/hunterkiller-io/authentication/hunterkiller-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hunterkiller-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://hunterkiller.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hunterkiller.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://hunterkiller.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://hunterkiller.io/docs
- group: build
  title: ''
  type: Postman
  url: https://hunterkiller.io/developers/postman_collection.json
- group: company
  title: ''
  type: Blog
  url: https://hunterkiller.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://hunterkiller.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://hunterkiller.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://hunterkiller.io/signup
- group: start
  title: ''
  type: Login
  url: https://hunterkiller.io/login
- group: operate
  title: ''
  type: StatusPage
  url: https://hunterkiller.io/status
- group: auth
  title: ''
  type: TrustCenter
  url: https://hunterkiller.io/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hunterkiller.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hunterkiller.io/legal/privacy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/HunterKillerHQ
- group: other
  title: ''
  type: Telegram
  url: https://t.me/hunterkillerhq
- group: auth
  href: https://artifacts.apis.io/hunterkiller-io/security/hunterkiller-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hunterkiller-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hunterkiller-io/security/hunterkiller-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hunterkiller-io-domain-security.yml
created: '2026-12-25'
description: 'Hunter Killer (hunterkiller.io) is a crypto derivatives analytics service built around a liquidation map: it models where leveraged traders would be force closed above and below price for BTC, ETH, SOL and other coins, alongside a heat board, a liquidation feed, cascade paths, funding rates and open interest. A free map runs two hours delayed with no account, while the Pro plan is real time. Developers get a free, no-auth, rate-limited public JSON API serving the delayed liquidation tape and the published accuracy track record, a paid B2B Data API documented in its diligence pack, a Postman collection, and an MCP server for AI agents.'
image: https://hunterkiller.io/assets/og-brand-home-314a1fde4884.png
json_schemas:
- name: Levels
  property_count: 16
  slug: hunterkiller-io-levels
jsonld:
- class_count: 3
  name: Hunterkiller Io Context
  property_count: 33
  slug: hunterkiller-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at hunterkiller.io over streamable HTTP requiring an API key; 18 tools listed.
  name: Hunter Killer MCP server
  slug: hunterkiller
modified: '2026-12-25'
name: Hunter Killer
nav: Providers
network: true
overview: 'Hunter Killer publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Public API, Liquidation Levels API, Agents API, and 6 more. Tagged areas include Company, Cryptocurrency, Derivatives, Liquidations, and Market Data.


  The Hunter Killer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hunter Killer''s developer surface includes changelog, authentication, documentation, API reference, engineering blog, pricing, signup flow, and 40 more developer resources.'
plans:
- name: Hunter Killer Plans Pricing
  plan_count: 4
  slug: hunterkiller-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: Hunter Killer Rate Limits
  slug: hunterkiller-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Hunter Killer API Rules
  rule_count: 51
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 5
  slug: hunterkiller-io-rules
score:
  band: strong
  composite: 65.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.91
      facet: regulatory
      mean: 20.6
      score: 40.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.42
  coverage:
    artifact_dirs: 29
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 66.6
    developer_ergonomics: 52.9
    discoverability: 85.0
    operational_transparency: 73.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 40.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Hunter Killer Authentication
  slug: hunterkiller-io-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Hunter Killer Domain Security
  slug: hunterkiller-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Hunter Killer Vulnerability Disclosure
  slug: hunterkiller-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: batch-levels-and-usage
  slug: hunterkiller-io-batch-levels-and-usage
  url: https://artifacts.apis.io/hunterkiller-io/skills/hunterkiller-io-batch-levels-and-usage.md
- name: read-liquidation-levels
  slug: hunterkiller-io-read-liquidation-levels
  url: https://artifacts.apis.io/hunterkiller-io/skills/hunterkiller-io-read-liquidation-levels.md
slug: hunterkiller-io
tags:
- Company
- Cryptocurrency
- Derivatives
- Liquidations
- Market Data
- Trading
- Analytics
- MCP
website: https://hunterkiller.io/
---
