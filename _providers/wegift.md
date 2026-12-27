---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Wegift Agentic Access
  operation_count: 13
  slug: wegift-agentic-access
  summary_line: 13 operations · 3 acting
api_count: 1
apis:
- baseURL: https://playground.runa.io/v2
  baseurl_source: declared
  description: Operations related to account balance.
  name: Wegift Balance API
  slug: wegift-balance-api
- baseURL: https://playground.runa.io/v2
  baseurl_source: declared
  description: Operations related to ordering and orders.
  name: Wegift Orders API
  slug: wegift-orders-api
- baseURL: https://playground.runa.io/v2
  baseurl_source: declared
  description: Operations related to products.
  name: Wegift Products API
  slug: wegift-products-api
- baseURL: https://playground.runa.io/v2
  baseurl_source: declared
  description: Operations related to Runa shops.
  name: Wegift Shop API
  slug: wegift-shop-api
- baseURL: https://playground.runa.io/v2
  baseurl_source: declared
  description: Utility endpoints.
  name: Wegift Utility API
  slug: wegift-utility-api
artifact_total: 24
asyncapis:
- description: ''
  name: Wegift Webhooks
  slug: wegift-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/wegift/agentic-access/wegift-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wegift-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/wegift/rate-limits/wegift-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wegift-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/wegift/rules/wegift-rules.yml
  title: ''
  type: Spectral
  url: rules/wegift-rules.yml
- group: design
  href: https://artifacts.apis.io/wegift/json-ld/wegift-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wegift-context.jsonld
- group: design
  href: https://artifacts.apis.io/wegift/vocabulary/wegift-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wegift-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wegift/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wegift/asyncapi/wegift-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wegift-webhooks.yml
- group: design
  href: https://artifacts.apis.io/wegift/data-model/wegift-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wegift-data-model.yml
- group: design
  href: https://artifacts.apis.io/wegift/components/wegift-components.yml
  title: ''
  type: Components
  url: components/wegift-components.yml
- group: operate
  href: https://artifacts.apis.io/wegift/changelog/wegift-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wegift-changelog.yml
- group: design
  href: https://artifacts.apis.io/wegift/conventions/wegift-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wegift-conventions.yml
- group: design
  href: https://artifacts.apis.io/wegift/conventions/wegift-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wegift-conventions.yml
- group: start
  href: https://artifacts.apis.io/wegift/sandbox/wegift-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/wegift-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/wegift/scopes/wegift-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wegift-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.runa.io/changelog/api
- group: operate
  title: ''
  type: StatusPage
  url: https://status.runa.io
- group: design
  href: https://artifacts.apis.io/wegift/lifecycle/wegift-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wegift-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wegift/errors/wegift-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wegift-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wegift/conformance/wegift-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wegift-conformance.yml
- group: other
  href: https://artifacts.apis.io/wegift/overlays/wegift-runa-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wegift-runa-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/wegift/llms/wegift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wegift-llms.txt
- group: other
  href: https://artifacts.apis.io/wegift/a2a/wegift-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/wegift-a2a.yml
- group: build
  href: https://artifacts.apis.io/wegift/mcp/wegift-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/wegift-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/wegift/mcp/wegift-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wegift-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wegift/well-known/wegift-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wegift-well-known.yml
- group: other
  href: https://artifacts.apis.io/wegift/hosts/wegift-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wegift-hosts.yml
- group: build
  href: https://artifacts.apis.io/wegift/integrations/wegift-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wegift-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wegift/vendors/wegift-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wegift-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wegift/security/wegift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wegift-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wegift/authentication/wegift-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wegift-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://runa.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.runa.io/welcome
created: '2026-12-24'
description: 'Wegift is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: Fulfilment details
  property_count: 5
  slug: wegift-fulfilment-details
- name: Order estimate response
  property_count: 6
  slug: wegift-order-estimate-response
- name: Order summary
  property_count: 9
  slug: wegift-order-summary
- name: Product
  property_count: 14
  slug: wegift-product
- name: Checkout handoff
  property_count: 9
  slug: wegift-shop-checkout-handoff
- name: Shop handoff request
  property_count: 6
  slug: wegift-shop-handoff-request
jsonld:
- class_count: 59
  name: Wegift Context
  property_count: 128
  slug: wegift-context
layout: provider
mcp_servers:
- description: Official remote MCP server published by Runa (formerly WeGift) for its Developer Hub (Mintlify-hosted). It is a DOCUMENTATION MCP server - it searches and reads the public docs and accepts docs feedba
  name: Runa Developer Hub MCP Server
  slug: runa-developer-hub-mcp-server
modified: '2026-12-24'
name: Wegift
nav: Providers
network: true
overview: 'Wegift publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Balance API, Orders API, Products API, and 2 more. Tagged areas include Company.


  The Wegift catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Wegift''s developer surface includes changelog, sandbox, authentication, documentation, and 28 more developer resources.'
plans:
- name: Wegift Plans Pricing
  plan_count: 0
  slug: wegift-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Wegift Rate Limits
  slug: wegift-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Wegift API Rules
  rule_count: 73
  severity_counts:
    error: 68
    hint: 0
    info: 1
    warn: 4
  slug: wegift-rules
scopes:
- name: Wegift Scopes
  scope_count: 6
  slug: wegift-scopes
  summary_line: 6 scopes
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 15.1
      score: 23.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.82
  coverage:
    artifact_dirs: 32
    catalog_earned: 58.8
    catalog_earned_first_party: 8.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 35.6
    contract_quality: 77.8
    developer_ergonomics: 29.7
    discoverability: 55.0
    operational_transparency: 61.9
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
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Wegift Authentication
  slug: wegift-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Wegift Domain Security
  slug: wegift-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: browse-catalog
  slug: wegift-browse-catalog
  url: https://artifacts.apis.io/wegift/skills/wegift-browse-catalog.md
- name: place-payout-order
  slug: wegift-place-payout-order
  url: https://artifacts.apis.io/wegift/skills/wegift-place-payout-order.md
- name: shop-handoff
  slug: wegift-shop-handoff
  url: https://artifacts.apis.io/wegift/skills/wegift-shop-handoff.md
slug: wegift
tags:
- Company
website: https://runa.io/
---
