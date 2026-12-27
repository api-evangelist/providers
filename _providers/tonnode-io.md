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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public API reference for TONNode services, including MCP, LiteServers, and blockchain data endpoints.
  name: TONNode API
  slug: tonnode-api
- baseURL: https://mcp.tonnode.io
  baseurl_source: declared
  description: TONNode API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: TONNode API
  slug: tonnode-io-api
artifact_total: 14
common:
- group: operate
  href: https://artifacts.apis.io/tonnode-io/rate-limits/tonnode-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tonnode-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tonnode-io/plans/tonnode-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tonnode-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tonnode-io/rules/tonnode-io-rules.yml
  title: ''
  type: Spectral
  url: rules/tonnode-io-rules.yml
- group: design
  href: https://artifacts.apis.io/tonnode-io/json-ld/tonnode-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tonnode-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/tonnode-io/vocabulary/tonnode-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tonnode-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tonnode-io/data-model/tonnode-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tonnode-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/tonnode-io/cli/tonnode-io-cli.yml
  title: ''
  type: CLI
  url: cli/tonnode-io-cli.yml
- group: auth
  href: https://artifacts.apis.io/tonnode-io/authentication/tonnode-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tonnode-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/tonnode-io/conformance/tonnode-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tonnode-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tonnode-io/llms/tonnode-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tonnode-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/tonnode-io/well-known/tonnode-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tonnode-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/tonnode-io/hosts/tonnode-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tonnode-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/tonnode-io/vendors/tonnode-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tonnode-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tonnode.io/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tonnode.io/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://tonnode.io/en/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tonnode
- group: company
  title: ''
  type: Blog
  url: https://tonnode.io/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://tonnode.io/en/docs
- group: auth
  href: https://artifacts.apis.io/tonnode-io/security/tonnode-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tonnode-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tonnode.io/
created: '2026-11-26'
description: TONNode provides TON blockchain infrastructure, offering hosted MCP servers for AI agents, private Mainnet LiteServer access, archive node history, and developer APIs. It enables developers to integrate TON services, access reliable node endpoints, and leverage Model Context Protocol for advanced blockchain applications.
image: https://tonnode.io/og-default.png
json_schemas:
- name: GetHealthzResponse
  property_count: 2
  slug: tonnode-io-get-healthz-response
- name: GetMcpResponse
  property_count: 2
  slug: tonnode-io-get-mcp-response
- name: GetV1AccountsEqResponse
  property_count: 4
  slug: tonnode-io-get-v1-accounts-eq-response
- name: GetV1AccountsEqResponse2
  property_count: 1
  slug: tonnode-io-get-v1-accounts-eq-response2
- name: PostMcpRequest
  property_count: 4
  slug: tonnode-io-post-mcp-request
- name: PostMcpResponse
  property_count: 1
  slug: tonnode-io-post-mcp-response
jsonld:
- class_count: 6
  name: Tonnode Io Context
  property_count: 14
  slug: tonnode-io-context
layout: provider
modified: '2026-11-26'
name: TONNode
nav: Providers
network: true
overview: 'TONNode is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Analytics, and Cross-Chain.


  The TONNode catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TONNode''s developer surface includes CLI, authentication, pricing, engineering blog, getting-started guide, and 16 more developer resources.'
plans:
- name: TONNode Plans Pricing
  plan_count: 16
  slug: tonnode-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 4
  name: TONNode Rate Limits
  slug: tonnode-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: TONNode API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: tonnode-io-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    base: 36.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.37
  coverage:
    artifact_dirs: 22
    catalog_earned: 76.8
    catalog_earned_first_party: 24.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.1
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.4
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TONNode Authentication
  slug: tonnode-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TONNode Domain Security
  slug: tonnode-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tonnode-io
tags:
- Payments
- Analytics
- Cross-Chain
website: https://tonnode.io/
---
