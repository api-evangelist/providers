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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: One API for every lane and every kind of seller software. Provides endpoints for accounts, catalog, listings, orders, chat, disputes, boosting, stock syncs, webhooks, and sandbox.
  name: Freeport Seller API
  slug: freeport-seller-api
- baseURL: https://api.freeport.gg
  baseurl_source: declared
  description: One API for every lane and every kind of seller software.
  name: Freeport Seller API API
  slug: freeport-seller-api-api
artifact_total: 15
asyncapis:
- description: ''
  name: Freeport Gg Webhooks
  slug: freeport-gg-webhooks
common:
- group: design
  href: https://artifacts.apis.io/freeport-gg/rules/freeport-gg-rules.yml
  title: ''
  type: Spectral
  url: rules/freeport-gg-rules.yml
- group: design
  href: https://artifacts.apis.io/freeport-gg/json-ld/freeport-gg-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/freeport-gg-context.jsonld
- group: design
  href: https://artifacts.apis.io/freeport-gg/vocabulary/freeport-gg-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/freeport-gg-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/freeport-gg/asyncapi/freeport-gg-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/freeport-gg-webhooks.yml
- group: design
  href: https://artifacts.apis.io/freeport-gg/data-model/freeport-gg-data-model.yml
  title: ''
  type: DataModel
  url: data-model/freeport-gg-data-model.yml
- group: design
  href: https://artifacts.apis.io/freeport-gg/conventions/freeport-gg-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/freeport-gg-conventions.yml
- group: design
  href: https://artifacts.apis.io/freeport-gg/conventions/freeport-gg-conventions.yml
  title: ''
  type: Conventions
  url: conventions/freeport-gg-conventions.yml
- group: auth
  href: https://artifacts.apis.io/freeport-gg/authentication/freeport-gg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freeport-gg-authentication.yml
- group: design
  href: https://artifacts.apis.io/freeport-gg/errors/freeport-gg-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/freeport-gg-problem-types.yml
- group: design
  href: https://artifacts.apis.io/freeport-gg/conformance/freeport-gg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freeport-gg-conformance.yml
- group: agent
  href: https://artifacts.apis.io/freeport-gg/llms/freeport-gg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freeport-gg-llms.txt
- group: agent
  href: https://artifacts.apis.io/freeport-gg/mcp/freeport-gg-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/freeport-gg-mcp.yml
- group: auth
  href: https://artifacts.apis.io/freeport-gg/well-known/freeport-gg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/freeport-gg-security.txt
- group: agent
  href: https://artifacts.apis.io/freeport-gg/well-known/freeport-gg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freeport-gg-well-known.yml
- group: other
  href: https://artifacts.apis.io/freeport-gg/hosts/freeport-gg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freeport-gg-hosts.yml
- group: other
  href: https://artifacts.apis.io/freeport-gg/vendors/freeport-gg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freeport-gg-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://freeport.gg/.well-known/security.txt
- group: docs
  title: ''
  type: APIReference
  url: https://docs.freeport.gg/llms.txt
- group: auth
  href: https://artifacts.apis.io/freeport-gg/security/freeport-gg-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/freeport-gg-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/freeport-gg/security/freeport-gg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freeport-gg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freeport.gg
- group: docs
  title: ''
  type: Documentation
  url: https://docs.freeport.gg/
- group: docs
  title: ''
  type: OpenAPI
  url: https://docs.freeport.gg/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.freeport.gg/guides/getting-started.html
- group: operate
  title: ''
  type: Support
  url: https://freeport.gg/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freeport.gg/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freeport.gg/privacy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://freeport.gg/.well-known/agent-skills/index.json
created: '2026-11-23'
description: Freeport Marketplace is an online gaming marketplace where players can buy, sell, and trade in-game currency, accounts, items, and boosting services across multiple popular games such as Old School RuneScape, World of Warcraft, Roblox, and others. The platform offers a secure environment with listings, stock synchronization, order management, chat, disputes, and webhooks, supporting developers via a comprehensive Seller API. It aims to connect gamers worldwide, providing a streamlined experience for virtual goods transactions and boosting services.
image: https://freeport.gg/og-1200x630.png
json_schemas:
- name: BalanceTransaction
  property_count: 10
  slug: freeport-gg-balance-transaction
- name: Dispute
  property_count: 20
  slug: freeport-gg-dispute
- name: Listing
  property_count: 24
  slug: freeport-gg-listing
- name: Me
  property_count: 18
  slug: freeport-gg-me
- name: Order
  property_count: 26
  slug: freeport-gg-order
- name: Withdrawal
  property_count: 14
  slug: freeport-gg-withdrawal
jsonld:
- class_count: 43
  name: Freeport Gg Context
  property_count: 198
  slug: freeport-gg-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.freeport.gg.
  name: Freeport Marketplace MCP Server
  slug: freeport-gg-mcp-yml
modified: '2026-11-23'
name: Freeport Marketplace
nav: Providers
network: true
overview: 'Freeport Marketplace publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Freeport Seller API API, and 1 more. Tagged areas include Company, Gaming, Marketplace, and Virtual Goods.


  The Freeport Marketplace catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Freeport Marketplace''s developer surface includes authentication, API reference, documentation, getting-started guide, support, and 23 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Freeport Marketplace API Rules
  rule_count: 59
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 9
  slug: freeport-gg-rules
score:
  band: developing
  composite: 49.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 42.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.38
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 64.9
    developer_ergonomics: 50.5
    discoverability: 76.7
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.4
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/freeport-gg/freeport-gg-2026-12-08T210801.png
security:
- kind: authentication
  name: Freeport Marketplace Authentication
  slug: freeport-gg-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Freeport Marketplace Domain Security
  slug: freeport-gg-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Freeport Marketplace Vulnerability Disclosure
  slug: freeport-gg-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: freeport-gg
tags:
- Company
- Gaming
- Marketplace
- Virtual Goods
website: https://freeport.gg
---
