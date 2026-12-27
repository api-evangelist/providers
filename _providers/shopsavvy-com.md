---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Product details, current prices, price history, deals, and expert reviews for 30M+ products across tens of thousands of retailers.
  name: ShopSavvy Data API
  slug: shopsavvy-data-api
- baseURL: https://api.shopsavvy.com/v1
  baseurl_source: declared
  description: Product details, current prices, price history, deals, and expert reviews for 30M+ products across tens of thousands of retailers. Look up by barcode, UPC/EAN, ASIN, model number, MPN, URL, or product
  name: ShopSavvy Data API API
  slug: shopsavvy-data-api-api
artifact_total: 18
asyncapis:
- description: ''
  name: Shopsavvy Com Webhooks
  slug: shopsavvy-com-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/shopsavvy-com/rate-limits/shopsavvy-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shopsavvy-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shopsavvy-com/plans/shopsavvy-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shopsavvy-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shopsavvy-com/rules/shopsavvy-com-rules.yml
  title: ''
  type: Spectral
  url: rules/shopsavvy-com-rules.yml
- group: design
  href: https://artifacts.apis.io/shopsavvy-com/json-ld/shopsavvy-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shopsavvy-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/shopsavvy-com/vocabulary/shopsavvy-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shopsavvy-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/shopsavvy-com/asyncapi/shopsavvy-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shopsavvy-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/shopsavvy-com/data-model/shopsavvy-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shopsavvy-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/shopsavvy-com/changelog/shopsavvy-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/shopsavvy-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/shopsavvy-com/authentication/shopsavvy-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shopsavvy-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/shopsavvy-com/errors/shopsavvy-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shopsavvy-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shopsavvy-com/conformance/shopsavvy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shopsavvy-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shopsavvy-com/llms/shopsavvy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shopsavvy-com-llms.txt
- group: other
  href: https://artifacts.apis.io/shopsavvy-com/a2a/shopsavvy-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/shopsavvy-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/shopsavvy-com/mcp/shopsavvy-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shopsavvy-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/shopsavvy-com/well-known/shopsavvy-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shopsavvy-com-security.txt
- group: agent
  href: https://artifacts.apis.io/shopsavvy-com/well-known/shopsavvy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shopsavvy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/shopsavvy-com/hosts/shopsavvy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shopsavvy-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/shopsavvy-com/packages/shopsavvy-com-packages.yml
  title: ''
  type: SDKs
  url: packages/shopsavvy-com-packages.yml
- group: build
  href: https://artifacts.apis.io/shopsavvy-com/packages/shopsavvy-com-packages.yml
  title: ''
  type: Packages
  url: packages/shopsavvy-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://shopsavvy.com/integrations/webhooks
- group: operate
  title: ''
  type: Support
  url: https://shopsavvy.com/help
- group: auth
  title: ''
  type: Security
  url: https://shopsavvy.com/security
- group: start
  title: ''
  type: Sandbox
  url: https://shopsavvy.com/data/playground
- group: commercial
  title: ''
  type: Pricing
  url: https://shopsavvy.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://shopsavvy.com/news
- group: start
  title: ''
  type: Login
  url: https://shopsavvy.com/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://shopsavvy.com/data/changelog
- group: company
  title: ''
  type: Blog
  url: https://shopsavvy.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://shopsavvy.com/data/documentation/quickstart
- group: auth
  href: https://artifacts.apis.io/shopsavvy-com/security/shopsavvy-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/shopsavvy-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/shopsavvy-com/security/shopsavvy-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shopsavvy-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shopsavvy-com/security/shopsavvy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shopsavvy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shopsavvy.com/data
- group: docs
  title: ''
  type: Documentation
  url: https://shopsavvy.com/data/documentation
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shopsavvy.com/terms/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shopsavvy.com/privacy
created: '2026-11-22'
description: ShopSavvy Data API provides product and price data via a REST API, allowing lookup by barcode, ASIN, URL, model number or MPN. It returns current offers from thousands of retailers, price history back to 2011, and supports bulk licensing for retailers and businesses. The service includes API documentation, pricing plans, and a developer portal for integration into price‑comparison, catalog enrichment, and market analytics applications.
image: https://shopsavvy.com/assets/og/data.jpg
json_schemas:
- name: BatchResult
  property_count: 6
  slug: shopsavvy-com-batch-result
- name: Deal
  property_count: 12
  slug: shopsavvy-com-deal
- name: Meta
  property_count: 4
  slug: shopsavvy-com-meta
- name: Product
  property_count: 20
  slug: shopsavvy-com-product
- name: Usage
  property_count: 4
  slug: shopsavvy-com-usage
- name: Webhook
  property_count: 9
  slug: shopsavvy-com-webhook
jsonld:
- class_count: 16
  name: Shopsavvy Com Context
  property_count: 87
  slug: shopsavvy-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.shopsavvy.com.
  name: Monolith Technologies, Inc. MCP Server
  slug: shopsavvy-com-mcp-yml
modified: '2026-11-22'
name: Monolith Technologies, Inc.
nav: Providers
network: true
overview: 'Monolith Technologies, Inc. publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including ShopSavvy Data API API, and 1 more. Tagged areas include Company.


  The Monolith Technologies, Inc. catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Monolith Technologies, Inc.''s developer surface includes changelog, authentication, support, sandbox, pricing, engineering blog, getting-started guide, and 29 more developer resources.'
plans:
- name: Monolith Technologies, Inc. Plans Pricing
  plan_count: 15
  slug: shopsavvy-com-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: Monolith Technologies, Inc. Rate Limits
  slug: shopsavvy-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Monolith Technologies, Inc. API Rules
  rule_count: 62
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 3
  slug: shopsavvy-com-rules
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.37
  coverage:
    artifact_dirs: 26
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 64.9
    developer_ergonomics: 53.5
    discoverability: 85.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.4
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Monolith Technologies, Inc. Authentication
  slug: shopsavvy-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Monolith Technologies, Inc. Domain Security
  slug: shopsavvy-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Monolith Technologies, Inc. Vulnerability Disclosure
  slug: shopsavvy-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Monolith Technologies, Inc. Trust Center
  slug: shopsavvy-com-trust-center
  summary_line: trust center published
slug: shopsavvy-com
tags:
- Company
website: https://shopsavvy.com/data
---
