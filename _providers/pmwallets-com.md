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
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: PMWallets Agentic Access
  operation_count: 47
  slug: pmwallets-com-agentic-access
  summary_line: 47 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.pmwallets.com
  baseurl_source: declared
  description: Identity, balance, statement and invites.
  name: PMWallets Account API
  slug: pmwallets-com-account-api
- baseURL: https://api.pmwallets.com
  baseurl_source: declared
  description: Leaderboard, entity pages and market aggregates.
  name: PMWallets Board API
  slug: pmwallets-com-board-api
- baseURL: https://api.pmwallets.com
  baseurl_source: declared
  description: Per-wallet daily trade-history files.
  name: PMWallets Exports API
  slug: pmwallets-com-exports-api
- baseURL: https://api.pmwallets.com
  baseurl_source: declared
  description: Monthly plans (Base / Pro / Max).
  name: PMWallets Plans API
  slug: pmwallets-com-plans-api
- baseURL: https://api.pmwallets.com
  baseurl_source: declared
  description: Live fill subscriptions, webhook health and fill replay.
  name: PMWallets Push API
  slug: pmwallets-com-push-api
- baseURL: https://api.pmwallets.com
  baseurl_source: declared
  description: Smart-money signals and the radar (Pro and Max).
  name: PMWallets Signals API
  slug: pmwallets-com-signals-api
- baseURL: https://api.pmwallets.com
  baseurl_source: declared
  description: Service health and latency.
  name: PMWallets Status API
  slug: pmwallets-com-status-api
- baseURL: https://api.pmwallets.com
  baseurl_source: declared
  description: Buying the address behind a handle.
  name: PMWallets Unlocks API
  slug: pmwallets-com-unlocks-api
artifact_total: 22
asyncapis:
- description: ''
  name: Pmwallets Com Webhooks
  slug: pmwallets-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/pmwallets-com/capabilities/pmwallets-com-capability-edges.yml
  title: PMWallets Business Capability Map
  type: CapabilityMap
  url: capabilities/pmwallets-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pmwallets-com/agentic-access/pmwallets-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pmwallets-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pmwallets-com/plans/pmwallets-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pmwallets-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pmwallets-com/rules/pmwallets-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pmwallets-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pmwallets-com/json-ld/pmwallets-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pmwallets-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pmwallets-com/vocabulary/pmwallets-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pmwallets-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pmwallets-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pmwallets-com/asyncapi/pmwallets-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pmwallets-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pmwallets-com/data-model/pmwallets-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pmwallets-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/pmwallets-com/conventions/pmwallets-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pmwallets-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/pmwallets-com/errors/pmwallets-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pmwallets-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pmwallets-com/conformance/pmwallets-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pmwallets-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pmwallets-com/llms/pmwallets-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pmwallets-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pmwallets-com/well-known/pmwallets-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pmwallets-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pmwallets-com/hosts/pmwallets-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pmwallets-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pmwallets-com/vendors/pmwallets-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pmwallets-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/pmwallets-com/packages/pmwallets-com-packages.yml
  title: ''
  type: Packages
  url: packages/pmwallets-com-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://pmwallets.com/sdk
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/polymarketwallets
- group: start
  title: ''
  type: GettingStarted
  url: https://pmwallets.com/guides/polymarket-copy-trading-bot-setup
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.pmwallets.com\
- group: docs
  title: ''
  type: APIReference
  url: https://pmwallets.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/pmwallets-com/authentication/pmwallets-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pmwallets-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pmwallets-com/security/pmwallets-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pmwallets-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pmwallets.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pmwallets.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://pmwallets.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pmwallets.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pmwallets.com/terms
- group: company
  title: ''
  type: About
  url: https://pmwallets.com/about
- group: operate
  title: ''
  type: Support
  url: https://pmwallets.com/faq
- group: company
  title: ''
  type: Blog
  url: https://pmwallets.com/learn
created: '2026-11-21'
description: PMWallets provides a Polymarket leaderboard and smart‑money wallet tracking service. It computes forward‑only PnL metrics from the Polygon ledger, offering real‑time fills via WebSocket, subscription feeds, and a suite of pricing plans. The platform includes documentation, pricing, privacy policy, terms of service, and community links such as Discord and Telegram.
image: https://pmwallets.com/opengraph-image.png?opengraph-image.18ixo36xb9x84.png
json_schemas:
- name: Entity
  property_count: 26
  slug: pmwallets-com-entity
- name: ExportQuote
  property_count: 15
  slug: pmwallets-com-export-quote
- name: Fill
  property_count: 17
  slug: pmwallets-com-fill
- name: Leaderboard
  property_count: 15
  slug: pmwallets-com-leaderboard
- name: PlanStatus
  property_count: 6
  slug: pmwallets-com-plan-status
- name: Subscription
  property_count: 21
  slug: pmwallets-com-subscription
jsonld:
- class_count: 32
  name: Pmwallets Com Context
  property_count: 213
  slug: pmwallets-com-context
layout: provider
modified: '2026-11-21'
name: PMWallets
nav: Providers
network: true
overview: 'PMWallets publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Board API, Exports API, and 5 more. Tagged areas include Company, Polymarket, Leaderboards, Cryptocurrency, and Finance.


  The PMWallets catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PMWallets'' developer surface includes getting-started guide, API reference, authentication, documentation, pricing, support, engineering blog, and 25 more developer resources.'
plans:
- name: PMWallets Plans Pricing
  plan_count: 4
  slug: pmwallets-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: PMWallets API Rules
  rule_count: 72
  severity_counts:
    error: 59
    hint: 0
    info: 3
    warn: 10
  slug: pmwallets-com-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.07
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 78.1
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.1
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PMWallets Authentication
  slug: pmwallets-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: PMWallets Domain Security
  slug: pmwallets-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-ready
  slug: pmwallets-com-getReady-skill
  url: https://artifacts.apis.io/pmwallets-com/skills/pmwallets-com-getReady-skill.md
slug: pmwallets-com
tags:
- Company
- Polymarket
- Leaderboards
- Cryptocurrency
- Finance
website: https://pmwallets.com/
---
