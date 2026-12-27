---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for accessing menus, orders, customers, and other resources.
  name: OlaClick Public API
  slug: olaclick-public-api
- baseURL: https://public-api.olaclick.app
  baseurl_source: declared
  description: 'OlaClick API as documented publicly: 20 operations. Contract generated from the documentation by API Evangelist (2026-10-29); not the provider''s own document.'
  name: OlaClick API
  slug: olaclick-api
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/olaclick/rate-limits/olaclick-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/olaclick-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/olaclick/rules/olaclick-rules.yml
  title: ''
  type: Spectral
  url: rules/olaclick-rules.yml
- group: design
  href: https://artifacts.apis.io/olaclick/json-ld/olaclick-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/olaclick-context.jsonld
- group: design
  href: https://artifacts.apis.io/olaclick/vocabulary/olaclick-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/olaclick-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/olaclick/data-model/olaclick-data-model.yml
  title: ''
  type: DataModel
  url: data-model/olaclick-data-model.yml
- group: operate
  href: https://artifacts.apis.io/olaclick/changelog/olaclick-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/olaclick-changelog.yml
- group: design
  href: https://artifacts.apis.io/olaclick/conventions/olaclick-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/olaclick-conventions.yml
- group: design
  href: https://artifacts.apis.io/olaclick/conventions/olaclick-conventions.yml
  title: ''
  type: Conventions
  url: conventions/olaclick-conventions.yml
- group: auth
  href: https://artifacts.apis.io/olaclick/authentication/olaclick-authentication.yml
  title: ''
  type: Authentication
  url: authentication/olaclick-authentication.yml
- group: auth
  href: https://artifacts.apis.io/olaclick/scopes/olaclick-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/olaclick-scopes.yml
- group: design
  href: https://artifacts.apis.io/olaclick/errors/olaclick-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/olaclick-problem-types.yml
- group: design
  href: https://artifacts.apis.io/olaclick/conformance/olaclick-conformance.yml
  title: ''
  type: Conformance
  url: conformance/olaclick-conformance.yml
- group: agent
  href: https://artifacts.apis.io/olaclick/llms/olaclick-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/olaclick-llms.txt
- group: agent
  href: https://artifacts.apis.io/olaclick/mcp/olaclick-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/olaclick-mcp.yml
- group: agent
  href: https://artifacts.apis.io/olaclick/well-known/olaclick-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/olaclick-well-known.yml
- group: other
  href: https://artifacts.apis.io/olaclick/hosts/olaclick-hosts.yml
  title: ''
  type: Hosts
  url: hosts/olaclick-hosts.yml
- group: other
  href: https://artifacts.apis.io/olaclick/vendors/olaclick-vendors.yml
  title: ''
  type: Vendors
  url: vendors/olaclick-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://olaclick.com/fr/news/olaclick-is-part-of-y-combinator/
- group: docs
  title: ''
  type: Documentation
  url: https://help.olaclick.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.olaclick.app/docs/
- group: auth
  href: https://artifacts.apis.io/olaclick/security/olaclick-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/olaclick-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.olaclick.com/?lang=en
- group: company
  title: ''
  type: Blog
  url: https://olaclick.com/blog-pt/
- group: commercial
  title: ''
  type: Pricing
  url: https://pricing.olaclick.app/pt
- group: operate
  title: ''
  type: Support
  url: https://help.olaclick.com/pt-br/help/falar-com-o-suporte
- group: start
  title: ''
  type: GettingStarted
  url: https://olaclick.com/ponto-de-venda/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://olaclick.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.olaclick.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-10-29'
  detail: Documentation provides a Base URL but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec.
  evidence:
  - status: 200
    url: https://developers.olaclick.app/docs#base-url
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: OlaClick provides an AI‑powered point‑of‑sale (POS) system for restaurants, offering digital menus, WhatsApp chatbot ordering, delivery integration, QR code ordering, inventory management, and analytics. Over 40,000 restaurants use the platform, backed by Google and Meta technologies, with a free trial and pricing starting at R$35 per month.
image: https://dtw3vywy1uzct.cloudfront.net/olaclick-logo-azul.webp
json_schemas:
- name: GetV1CompanyResponse
  property_count: 9
  slug: olaclick-get-v1-company-response
- name: GetV1MenuProductsIdResponse
  property_count: 7
  slug: olaclick-get-v1-menu-products-id-response
- name: GetV1MenuProductsIdVariantsResponse
  property_count: 9
  slug: olaclick-get-v1-menu-products-id-variants-response
- name: GetV1MenuProductsResponse
  property_count: 6
  slug: olaclick-get-v1-menu-products-response
- name: PostOauthTokenRequest
  property_count: 3
  slug: olaclick-post-oauth-token-request
- name: PostV1OrdersRequest
  property_count: 10
  slug: olaclick-post-v1-orders-request
jsonld:
- class_count: 19
  name: Olaclick Context
  property_count: 41
  slug: olaclick-context
layout: provider
mcp_servers:
- description: Remote MCP server at public-api.olaclick.app.
  name: OlaClick MCP Server
  slug: olaclick-mcp-yml
modified: '2026-10-29'
name: OlaClick
nav: Providers
network: true
overview: 'OlaClick is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Point-of-Sale, Artificial Intelligence, Software-as-a-Service, and Delivery.


  The OlaClick catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OlaClick''s developer surface includes changelog, authentication, documentation, engineering blog, pricing, support, getting-started guide, and 21 more developer resources.'
random_paper: 34
rate_limits:
- limit_count: 1
  name: OlaClick Rate Limits
  slug: olaclick-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: OlaClick API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: olaclick-rules
scopes:
- name: OlaClick Scopes
  scope_count: 23
  slug: olaclick-scopes
  summary_line: 23 scopes
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 32.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.65
  coverage:
    artifact_dirs: 28
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 55.1
    discoverability: 76.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/olaclick/olaclick-2026-11-03T140509.png
security:
- kind: authentication
  name: OlaClick Authentication
  slug: olaclick-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: OlaClick Domain Security
  slug: olaclick-domain-security
  summary_line: TLSv1.3 · DMARC
slug: olaclick
tags:
- Restaurant
- Point-of-Sale
- Artificial Intelligence
- Software-as-a-Service
- Delivery
website: https://www.olaclick.com/?lang=en
---
