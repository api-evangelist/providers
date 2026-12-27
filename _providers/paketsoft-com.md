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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: PaketSoft Agentic Access
  operation_count: 20
  slug: paketsoft-com-agentic-access
  summary_line: 20 operations · 9 acting
api_count: 1
apis:
- baseURL: https://magazaniz.paketsoft.com/api/v1
  baseurl_source: declared
  description: 'PaketSoft Katalog API: Read the store category tree and brand list. Served from each store''s own domain under /api/v1 with X-Api-Key/X-Api-Secret or Basic auth.'
  name: PaketSoft Katalog API
  slug: paketsoft-com-katalog-api
- baseURL: https://magazaniz.paketsoft.com/api/v1
  baseurl_source: declared
  description: 'PaketSoft Kuponlar API: List and create campaign coupons (percentage values are percent x 100). Served from each store''s own domain under /api/v1 with X-Api-Key/X-Api-Secret or Basic auth.'
  name: PaketSoft Kuponlar API
  slug: paketsoft-com-kuponlar-api
- baseURL: https://magazaniz.paketsoft.com/api/v1
  baseurl_source: declared
  description: 'PaketSoft Müşteriler API: Read customer cards and their recent orders. Served from each store''s own domain under /api/v1 with X-Api-Key/X-Api-Secret or Basic auth.'
  name: PaketSoft Müşteriler API
  slug: paketsoft-com-m-teriler-api
- baseURL: https://magazaniz.paketsoft.com/api/v1
  baseurl_source: declared
  description: 'PaketSoft Ürünler API: List, create and update products, write absolute stock and bulk-update stock and price in batches. Served from each store''s own domain under /api/v1 with X-Api-Key/X-Api-Secret '
  name: PaketSoft Ürünler API
  slug: paketsoft-com-r-nler-api
- baseURL: https://magazaniz.paketsoft.com/api/v1
  baseurl_source: declared
  description: 'PaketSoft Rapor API: Sales summary for a date range: revenue, order count, average basket and status distribution. Served from each store''s own domain under /api/v1 with X-Api-Key/X-Api-Secret or Basi'
  name: PaketSoft Rapor API
  slug: paketsoft-com-rapor-api
- baseURL: https://magazaniz.paketsoft.com/api/v1
  baseurl_source: declared
  description: 'PaketSoft Siparişler API: Filter and read orders, write tracking numbers and change order status in bulk. Served from each store''s own domain under /api/v1 with X-Api-Key/X-Api-Secret or Basic auth.'
  name: PaketSoft Siparişler API
  slug: paketsoft-com-sipari-ler-api
- baseURL: https://magazaniz.paketsoft.com/api/v1
  baseurl_source: declared
  description: 'PaketSoft Webhooklar API: Register, list and delete HMAC-SHA256 signed webhook targets for order, stock and price events (Konteyner package). Served from each store''s own domain under /api/v1 with X-A'
  name: PaketSoft Webhooklar API
  slug: paketsoft-com-webhooklar-api
- description: Per-store remote MCP server (Streamable HTTP, JSON-RPC over POST at the store root /api/mcp) exposing documented read and write tools for products, stock, categories, orders, customers, campaigns, cou
  name: PaketSoft MCP
  slug: paketsoft-com-mcp
artifact_total: 22
asyncapis:
- description: ''
  name: Paketsoft Com Webhooks
  slug: paketsoft-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/paketsoft-com/capabilities/paketsoft-com-capability-edges.yml
  title: PaketSoft Business Capability Map
  type: CapabilityMap
  url: capabilities/paketsoft-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/paketsoft-com/rate-limits/paketsoft-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paketsoft-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/paketsoft-com/plans/paketsoft-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paketsoft-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/paketsoft-com/asyncapi/paketsoft-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/paketsoft-com-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/paketsoft-com/changelog/paketsoft-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/paketsoft-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/paketsoft-com/conventions/paketsoft-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paketsoft-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/paketsoft-com/scopes/paketsoft-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/paketsoft-com-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://paketsoft.com/durum
- group: design
  href: https://artifacts.apis.io/paketsoft-com/lifecycle/paketsoft-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/paketsoft-com-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/paketsoft-com/mcp/paketsoft-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/paketsoft-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/paketsoft-com/mcp/paketsoft-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/paketsoft-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/paketsoft-com/integrations/paketsoft-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/paketsoft-com-integration-edges.yml
- group: start
  title: ''
  type: Signup
  url: https://paketsoft.com/kayit
- group: agent
  href: https://artifacts.apis.io/paketsoft-com/agentic-access/paketsoft-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paketsoft-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/paketsoft-com/rules/paketsoft-com-rules.yml
  title: ''
  type: Spectral
  url: rules/paketsoft-com-rules.yml
- group: design
  href: https://artifacts.apis.io/paketsoft-com/json-ld/paketsoft-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/paketsoft-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/paketsoft-com/vocabulary/paketsoft-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paketsoft-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/paketsoft-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/paketsoft-com/data-model/paketsoft-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paketsoft-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/paketsoft-com/errors/paketsoft-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paketsoft-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paketsoft-com/conformance/paketsoft-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paketsoft-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/paketsoft-com/llms/paketsoft-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paketsoft-com-llms.txt
- group: other
  href: https://artifacts.apis.io/paketsoft-com/hosts/paketsoft-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paketsoft-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/paketsoft-com/authentication/paketsoft-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paketsoft-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/paketsoft-com/security/paketsoft-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paketsoft-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paketsoft.com
- group: docs
  title: ''
  type: Documentation
  url: https://paketsoft.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.paketsoft.com
- group: commercial
  title: ''
  type: Pricing
  url: https://paketsoft.com/fiyatlar
- group: docs
  title: ''
  type: APIReference
  url: https://developer.paketsoft.com/urunler
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.paketsoft.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paketsoft.com/hesap-kosullari
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paketsoft.com/hukuki/kvkk-aydinlatma
- group: operate
  title: ''
  type: Support
  url: https://paketsoft.com/iletisim
created: '2026-11-16'
description: PaketSoft is a Turkish e-commerce platform (Paketsoft) that sells packaged online stores and custom software. Every store exposes a REST Mağaza API on its own domain for products, absolute stock, orders, customers, categories, brands, coupons, sales reports and HMAC-signed webhooks, published as an OpenAPI 3.1 contract, plus a per-store remote MCP server with OAuth 2.1 + PKCE that lets assistants such as Claude read and, with scoped approval, manage catalog, orders, campaigns, design and mail. REST read access starts on the Koli package, writes on Palet and webhooks on Konteyner.
image: https://paketsoft.com/favicon.ico
json_schemas:
- name: Liste
  property_count: 2
  slug: paketsoft-com-liste
jsonld:
- class_count: 2
  name: Paketsoft Com Context
  property_count: 3
  slug: paketsoft-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at magazaniz.paketsoft.com over streamable HTTP requiring OAuth; 36 tools listed.
  name: PaketSoft MCP
  slug: paketsoft-mcp
modified: '2026-12-03'
name: PaketSoft
nav: Providers
network: true
overview: 'PaketSoft publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Katalog API, Kuponlar API, Müşteriler API, and 5 more. Tagged areas include E-Commerce, Turkish, Store, Webhook, and MCP.


  The PaketSoft catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PaketSoft''s developer surface includes changelog, signup flow, authentication, documentation, pricing, API reference, getting-started guide, and 27 more developer resources.'
plans:
- name: PaketSoft Plans Pricing
  plan_count: 5
  slug: paketsoft-com-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: PaketSoft Rate Limits
  slug: paketsoft-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: PaketSoft API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: paketsoft-com-rules
scopes:
- name: PaketSoft Scopes
  scope_count: 7
  slug: paketsoft-com-scopes
  summary_line: 7 scopes
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.46
  coverage:
    artifact_dirs: 28
    catalog_earned: 77.2
    catalog_earned_first_party: 24.0
    catalog_gap: 37.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.4
    developer_ergonomics: 55.2
    discoverability: 81.7
    operational_transparency: 64.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - turkey
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PaketSoft Authentication
  slug: paketsoft-com-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: PaketSoft Domain Security
  slug: paketsoft-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: paketsoft-com-add-and-retrieve-product
  slug: paketsoft-com-add-and-retrieve-product
  url: https://artifacts.apis.io/paketsoft-com/skills/paketsoft-com-add-and-retrieve-product.md
- name: paketsoft-com-kuponlar-create
  slug: paketsoft-com-kuponlar-create
  url: https://artifacts.apis.io/paketsoft-com/skills/paketsoft-com-kuponlar-create.md
- name: paketsoft-com-webhook-management
  slug: paketsoft-com-webhook-management
  url: https://artifacts.apis.io/paketsoft-com/skills/paketsoft-com-webhook-management.md
slug: paketsoft-com
tags:
- E-Commerce
- Turkish
- Store
- Webhook
- MCP
- Order
- Inventory
website: https://paketsoft.com
---
