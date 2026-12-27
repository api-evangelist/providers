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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: RAVN provides a swap API enabling quoting, execution, and monitoring of cryptocurrency swaps across multiple blockchains.
  name: RAVN Integrator API
  slug: ravn-integrator-api
- baseURL: https://app.ravn.exchange
  baseurl_source: declared
  description: 'RAVN API as documented publicly: 29 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: RAVN API
  slug: ravn-exchange-api
artifact_total: 14
asyncapis:
- description: ''
  name: Ravn Exchange Webhooks
  slug: ravn-exchange-webhooks
common:
- group: other
  href: https://artifacts.apis.io/ravn-exchange/capabilities/ravn-exchange-capability-edges.yml
  title: RAVN Business Capability Map
  type: CapabilityMap
  url: capabilities/ravn-exchange-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/ravn-exchange/plans/ravn-exchange-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ravn-exchange-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ravn-exchange/rules/ravn-exchange-rules.yml
  title: ''
  type: Spectral
  url: rules/ravn-exchange-rules.yml
- group: design
  href: https://artifacts.apis.io/ravn-exchange/json-ld/ravn-exchange-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ravn-exchange-context.jsonld
- group: design
  href: https://artifacts.apis.io/ravn-exchange/vocabulary/ravn-exchange-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ravn-exchange-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ravn-exchange/asyncapi/ravn-exchange-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ravn-exchange-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ravn-exchange/data-model/ravn-exchange-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ravn-exchange-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ravn-exchange/changelog/ravn-exchange-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ravn-exchange-changelog.yml
- group: auth
  href: https://artifacts.apis.io/ravn-exchange/authentication/ravn-exchange-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ravn-exchange-authentication.yml
- group: operate
  href: https://artifacts.apis.io/ravn-exchange/lifecycle/ravn-exchange-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ravn-exchange-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ravn-exchange/lifecycle/ravn-exchange-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ravn-exchange-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ravn-exchange/conformance/ravn-exchange-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ravn-exchange-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ravn-exchange/llms/ravn-exchange-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ravn-exchange-llms.txt
- group: other
  href: https://artifacts.apis.io/ravn-exchange/a2a/ravn-exchange-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ravn-exchange-a2a.yml
- group: other
  href: https://artifacts.apis.io/ravn-exchange/hosts/ravn-exchange-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ravn-exchange-hosts.yml
- group: other
  href: https://artifacts.apis.io/ravn-exchange/vendors/ravn-exchange-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ravn-exchange-vendors.yml
- group: build
  href: https://artifacts.apis.io/ravn-exchange/packages/ravn-exchange-packages.yml
  title: ''
  type: Packages
  url: packages/ravn-exchange-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://ravn.exchange/status
- group: auth
  title: ''
  type: Security
  url: https://ravn.exchange/security
- group: build
  title: ''
  type: SDKs
  url: https://ravn.exchange/products/sdks
- group: auth
  href: https://artifacts.apis.io/ravn-exchange/security/ravn-exchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ravn-exchange-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ravn.exchange/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ravn.exchange/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ravn.exchange/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ravn.exchange/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://ravn.exchange/pricing
- group: company
  title: ''
  type: Blog
  url: https://ravn.exchange/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ravn.exchange/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ravn.exchange/terms
coverage:
  checked: '2026-11-22'
  detail: Documentation is rendered via Mintlify JavaScript and no machine‑readable OpenAPI spec is publicly available.
  evidence:
  - status: 200
    url: https://docs.ravn.exchange
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: RAVN provides a swap API that enables developers to quote, execute, and monitor cryptocurrency swaps across multiple blockchains without requiring API keys or user accounts. The platform supports native Bitcoin, Solana, and numerous EVM chains, offering real-time routing, fee customization, and integration via SDKs, widgets, and MCP agents. It emphasizes security with no custody of user funds and transparent pricing, targeting DeFi applications, wallets, and DEXs. RAVN aims to simplify cross-chain asset movement for developers and enterprises.
image: https://ravn.exchange/og-image.jpg
json_schemas:
- name: GetApiV1TokensResolveResponse
  property_count: 1
  slug: ravn-exchange-get-api-v1-tokens-resolve-response
- name: GetApiV1TokensResponse
  property_count: 1
  slug: ravn-exchange-get-api-v1-tokens-response
- name: PatchV1KeysRequest
  property_count: 4
  slug: ravn-exchange-patch-v1-keys-request
- name: PostApiV1QuoteRequest
  property_count: 7
  slug: ravn-exchange-post-api-v1-quote-request
- name: PostApiV1RecoverResponse
  property_count: 1
  slug: ravn-exchange-post-api-v1-recover-response
- name: PostV1KeysRequest
  property_count: 11
  slug: ravn-exchange-post-v1-keys-request
jsonld:
- class_count: 15
  name: Ravn Exchange Context
  property_count: 30
  slug: ravn-exchange-context
layout: provider
modified: '2026-11-22'
name: RAVN
nav: Providers
network: true
overview: 'RAVN is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, DeFi, and Swap.


  The RAVN catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  RAVN''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: RAVN Plans Pricing
  plan_count: 4
  slug: ravn-exchange-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: RAVN API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: ravn-exchange-rules
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 44.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.96
  coverage:
    artifact_dirs: 26
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 48.8
    discoverability: 64.3
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: RAVN Authentication
  slug: ravn-exchange-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: RAVN Domain Security
  slug: ravn-exchange-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ravn-exchange
tags:
- Company
- Cryptocurrency
- DeFi
- Swap
website: https://ravn.exchange/
---
