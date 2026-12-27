---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 1
  name: Getir Agentic Access
  operation_count: 62
  slug: getir-agentic-access
  summary_line: 62 operations · 35 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://food-external-api-gateway.getirapi.com
  baseurl_source: declared
  description: 'Secret keys provided to your company will be used for login. After successful login, you must use the token returned to your company in other endpoints. The validity period of the token is 1 hour, at '
  name: Getir Auth API
  slug: getir-auth-api
- baseURL: https://food-external-api-gateway.getirapi.com
  baseurl_source: declared
  description: The chain-menus API from Getir — 4 operation(s) for chain-menus.
  name: Getir Chain Menus API
  slug: getir-chain-menus-api
- baseURL: https://food-external-api-gateway.getirapi.com
  baseurl_source: declared
  conformant_ops: 0
  description: The changelog API from Getir — 1 operation(s) for changelog.
  name: Getir Changelog API
  slug: getir-changelog-api
- baseURL: https://food-external-api-gateway.getirapi.com
  baseurl_source: declared
  description: Endpoints about food orders
  name: Getir Food Orders API
  slug: getir-food-orders-api
- baseURL: https://food-external-api-gateway.getirapi.com
  baseurl_source: declared
  conformant_ops: 0
  description: This endpoint can be used to check the health of the application
  name: Getir Health API
  slug: getir-health-api
- baseURL: https://food-external-api-gateway.getirapi.com
  baseurl_source: declared
  description: The payment-methods API from Getir — 1 operation(s) for payment-methods.
  name: Getir Payment Methods API
  slug: getir-payment-methods-api
- baseURL: https://food-external-api-gateway.getirapi.com
  baseurl_source: declared
  description: Endpoints in the products section can be used with product information obtained from restaurant endpoints.
  name: Getir Products API
  slug: getir-products-api
- baseURL: https://food-external-api-gateway.getirapi.com
  baseurl_source: declared
  description: Endpoints about restaurant and courier opening and closing features can be seen in the restaurants section.
  name: Getir Restaurants API
  slug: getir-restaurants-api
artifact_total: 20
asyncapis:
- description: ''
  name: Getir Food Webhooks
  slug: getir-food-webhooks
collections:
- collection_type: open
  name: GetirFood API Documentation
  slug: open-getir-food
common:
- group: agent
  href: https://artifacts.apis.io/getir/mcp/getir-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getir-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://getir.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.getir.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.getir.com/food/documentation/giris
- group: docs
  title: ''
  type: APIReference
  url: https://developers.getir.com/food/api-documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.getir.com/food/documentation/giris
- group: operate
  title: ''
  type: Support
  url: mailto:getiryemekapi@getir.com
- group: operate
  title: ''
  type: StatusPage
  url: https://getir-food-integration.instatus.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getir
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getir.com/yardim/gizlilik-politikasi/
- group: auth
  href: https://artifacts.apis.io/getir/authentication/getir-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getir-authentication.yml
- group: operate
  href: https://artifacts.apis.io/getir/rate-limits/getir-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getir-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/getir/errors/getir-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/getir-error-codes.yml
- group: design
  href: https://artifacts.apis.io/getir/asyncapi/getir-food-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/getir-food-webhooks.yml
- group: start
  href: https://artifacts.apis.io/getir/sandbox/getir-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/getir-sandbox.yml
- group: design
  href: https://artifacts.apis.io/getir/conventions/getir-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getir-conventions.yml
- group: design
  href: https://artifacts.apis.io/getir/data-model/getir-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getir-data-model.yml
- group: design
  href: https://artifacts.apis.io/getir/conformance/getir-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getir-conformance.yml
- group: design
  href: https://artifacts.apis.io/getir/lifecycle/getir-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getir-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/getir/changelog/getir-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getir-changelog.yml
- group: agent
  href: https://artifacts.apis.io/getir/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/getir/packages/getir-packages.yml
  title: ''
  type: Packages
  url: packages/getir-packages.yml
- group: agent
  href: https://artifacts.apis.io/getir/llms/getir-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getir-llms.txt
- group: agent
  href: https://artifacts.apis.io/getir/agentic-access/getir-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getir-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/getir/security/getir-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getir-domain-security.yml
- group: other
  href: https://artifacts.apis.io/getir/overlays/getir-food-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getir-food-overlay.yaml
created: '2026-07-31'
description: 'Getir is an Istanbul-based on-demand delivery company, founded in 2015, that pioneered the ultrafast "groceries in minutes" model and grew into a super-app spanning rapid grocery (Getir), large-basket grocery (GetirBüyük), water (GetirSu), restaurant food delivery (GetirYemek / GetirFood) and local-merchant commerce (GetirÇarşı / GetirLocals). Its developer-facing surface is a partner-integration platform rather than a public product API: Getir publishes the GetirFood API — a Swagger 2.0 contract at food-external-api-gateway.getirapi.com covering restaurant onboarding, menu and product status, working hours, delivery zones, payment methods and the full food-order lifecycle (verify, prepare, handover, deliver, cancel, transfer) — for POS and integrator companies that connect restaurant point-of-sale systems to GetirFood. Orders are pushed to partners over webhooks, with a documented rate limiter, a 99-entry service error registry, published test cards and a dedicated test environment.
  In February 2026 Uber agreed to acquire Getir''s Türkiye delivery business, cleared by the Turkish Competition Authority in June 2026.'
image: https://developers.getir.com/assets/getir-developers-logo-BbJf7m5Z.svg
layout: provider
mcp_servers:
- description: Getir publishes NO official MCP server. Searched the developer portal, the docs content API, the GitHub org (0 public repos), npm under @modelcontextprotocol and the MCP registries — no first-party ho
  name: Getir MCP Server
  slug: getir-mcp-yml
modified: '2026-07-31'
name: Getir
nav: Providers
network: true
overview: 'Getir publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Auth API, Chain Menus API, Changelog API, and 5 more. Tagged areas include Company, Food Delivery, Grocery Delivery, On-Demand Delivery, and Logistics.


  The Getir catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Getir''s developer surface includes documentation, API reference, getting-started guide, support, authentication, sandbox, changelog, and 19 more developer resources.'
random_paper: 19
rate_limits:
- limit_count: 3
  name: Getir Rate Limits
  slug: getir-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Getir API Rules
  rule_count: 41
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 4
  slug: getir-rules
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.89
  coverage:
    artifact_dirs: 27
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 43.3
    developer_ergonomics: 25.0
    discoverability: 71.7
    operational_transparency: 59.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - turkey
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 33.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: third-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getir/getir-2026-08-07T165703.png
security:
- kind: authentication
  name: Getir Authentication
  slug: getir-authentication
  summary_line: custom-token · 1 scheme
- kind: domain-security
  name: Getir Domain Security
  slug: getir-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: Authenticate and read a GetirFood restaurant
  slug: getir-authenticate-and-read-restaurant
  url: https://artifacts.apis.io/getir/skills/getir-authenticate-and-read-restaurant.md
- name: Cancel or transfer a GetirFood order
  slug: getir-cancel-or-transfer-order
  url: https://artifacts.apis.io/getir/skills/getir-cancel-or-transfer-order.md
- name: Fulfil a GetirFood order end to end
  slug: getir-fulfil-food-order
  url: https://artifacts.apis.io/getir/skills/getir-fulfil-food-order.md
- name: Manage GetirFood menu and restaurant availability
  slug: getir-manage-menu-availability
  url: https://artifacts.apis.io/getir/skills/getir-manage-menu-availability.md
slug: getir
tags:
- Company
- Food Delivery
- Grocery Delivery
- On-Demand Delivery
- Logistics
- Restaurant
- Point-of-Sale
- Marketplace
- Turkey
- Partner Integration
website: https://getir.com/
---
