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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 67.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 1
  name: Layout Agentic Access
  operation_count: 29
  slug: layout-link-agentic-access
  summary_line: 29 operations · 15 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.layout.link
  baseurl_source: declared
  description: 'Layout API as documented publicly: 27 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: Layout API
  slug: layout-link-api
- baseURL: https://api.layout.link/v1
  baseurl_source: declared
  description: Building a cart for one person, and confirming it.
  name: Layout Carts API
  slug: layout-link-carts-api
- baseURL: https://api.layout.link/v1
  baseurl_source: declared
  description: Poll parity with webhooks.
  name: Layout Events API
  slug: layout-link-events-api
- baseURL: https://api.layout.link/v1
  baseurl_source: declared
  description: Photos restaurants published of their menu items.
  name: Layout Images API
  slug: layout-link-images-api
- baseURL: https://api.layout.link/v1
  baseurl_source: declared
  description: A restaurant's live menu.
  name: Layout Menus API
  slug: layout-link-menus-api
- baseURL: https://api.layout.link/v1
  baseurl_source: declared
  description: Reading outcomes.
  name: Layout Orders API
  slug: layout-link-orders-api
- baseURL: https://api.layout.link/v1
  baseurl_source: declared
  description: Restaurants Layout can find.
  name: Layout Places API
  slug: layout-link-places-api
- baseURL: https://api.layout.link/v1
  baseurl_source: declared
  description: Test restaurants and test events, in sandbox only.
  name: Layout Sandbox API
  slug: layout-link-sandbox-api
- baseURL: https://api.layout.link/v1
  baseurl_source: declared
  description: Your limits and what you have spent against them.
  name: Layout Usage API
  slug: layout-link-usage-api
- baseURL: https://api.layout.link/v1
  baseurl_source: declared
  description: People you can order for.
  name: Layout Users API
  slug: layout-link-users-api
artifact_total: 36
asyncapis:
- description: ''
  name: Layout Link Webhooks
  slug: layout-link-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/layout-link/rate-limits/layout-link-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/layout-link-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/layout-link/plans/layout-link-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/layout-link-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/layout-link/rules/layout-link-rules.yml
  title: ''
  type: Spectral
  url: rules/layout-link-rules.yml
- group: design
  href: https://artifacts.apis.io/layout-link/json-ld/layout-link-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/layout-link-context.jsonld
- group: design
  href: https://artifacts.apis.io/layout-link/vocabulary/layout-link-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/layout-link-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/layout-link/asyncapi/layout-link-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/layout-link-webhooks.yml
- group: design
  href: https://artifacts.apis.io/layout-link/data-model/layout-link-data-model.yml
  title: ''
  type: DataModel
  url: data-model/layout-link-data-model.yml
- group: build
  href: https://artifacts.apis.io/layout-link/cli/layout-link-cli.yml
  title: ''
  type: CLI
  url: cli/layout-link-cli.yml
- group: operate
  href: https://artifacts.apis.io/layout-link/changelog/layout-link-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/layout-link-changelog.yml
- group: design
  href: https://artifacts.apis.io/layout-link/conventions/layout-link-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/layout-link-conventions.yml
- group: design
  href: https://artifacts.apis.io/layout-link/conventions/layout-link-conventions.yml
  title: ''
  type: Conventions
  url: conventions/layout-link-conventions.yml
- group: auth
  href: https://artifacts.apis.io/layout-link/authentication/layout-link-authentication.yml
  title: ''
  type: Authentication
  url: authentication/layout-link-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.layout.link/versioning.md
- group: design
  href: https://artifacts.apis.io/layout-link/lifecycle/layout-link-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/layout-link-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/layout-link/conformance/layout-link-conformance.yml
  title: ''
  type: Conformance
  url: conformance/layout-link-conformance.yml
- group: agent
  href: https://artifacts.apis.io/layout-link/llms/layout-link-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/layout-link-llms.txt
- group: agent
  href: https://artifacts.apis.io/layout-link/mcp/layout-link-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/layout-link-mcp.yml
- group: auth
  href: https://artifacts.apis.io/layout-link/well-known/layout-link-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/layout-link-help-security.txt
- group: agent
  href: https://artifacts.apis.io/layout-link/well-known/layout-link-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/layout-link-well-known.yml
- group: other
  href: https://artifacts.apis.io/layout-link/hosts/layout-link-hosts.yml
  title: ''
  type: Hosts
  url: hosts/layout-link-hosts.yml
- group: other
  href: https://artifacts.apis.io/layout-link/vendors/layout-link-vendors.yml
  title: ''
  type: Vendors
  url: vendors/layout-link-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://layout.link/legal/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://help.layout.link
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://layout.link/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://layout.link/pricing
- group: start
  title: ''
  type: Login
  url: https://console.layout.link/auth/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.layout.link/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.layout.link/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.layout.link/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.layout.link/llms.txt
- group: auth
  href: https://artifacts.apis.io/layout-link/security/layout-link-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/layout-link-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://layout.link/
created: '2026-11-15'
description: Layout provides a food ordering API that enables developers to integrate ordering from major restaurant chains such as Chipotle, Starbucks, Sweetgreen, and others into their apps and AI agents. The platform offers reliable order placement, receipt verification, and supports menu, places, and card‑handoff APIs, aiming to simplify food ordering experiences for end‑users and integrators alike.
image: https://layout.link/_home/assets/og.jpg
json_schemas:
- name: GetV1EventsResponse
  property_count: 2
  slug: layout-link-get-v1-events-response
- name: GetV1ImagesItemsImageidResponse
  property_count: 7
  slug: layout-link-get-v1-images-items-imageid-response
- name: GetV1OrdersOrd7C21E4B9A0D3Response
  property_count: 16
  slug: layout-link-get-v1-orders-ord7-c21-e4-b9-a0-d3-response
- name: GetV1OrdersResponse
  property_count: 16
  slug: layout-link-get-v1-orders-response
- name: GetV1PlacesResponse
  property_count: 3
  slug: layout-link-get-v1-places-response
- name: ItemImageResult
  property_count: 0
  slug: layout-link-item-image-result
- name: MenuResult
  property_count: 0
  slug: layout-link-menu-result
- name: Order
  property_count: 18
  slug: layout-link-order
- name: PlaceList
  property_count: 9
  slug: layout-link-place-list
- name: PostV1MenusResponse
  property_count: 6
  slug: layout-link-post-v1-menus-response
- name: User
  property_count: 7
  slug: layout-link-user
- name: Whoami
  property_count: 0
  slug: layout-link-whoami
jsonld:
- class_count: 37
  name: Layout Link Context
  property_count: 85
  slug: layout-link-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.layout.link requiring OAuth.
  name: Layout MCP Server
  slug: layout-link-mcp-yml
modified: '2026-11-15'
name: Layout
nav: Providers
network: true
overview: 'Layout publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Carts API, Events API, and 8 more. Tagged areas include Food, Ordering, Restaurant, and Developers.


  The Layout catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Layout''s developer surface includes CLI, changelog, authentication, support, pricing, getting-started guide, documentation, and 25 more developer resources.'
plans:
- name: Layout Plans Pricing
  plan_count: 3
  slug: layout-link-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 30
  name: Layout Rate Limits
  slug: layout-link-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Layout API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: layout-link-rules
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.09
  coverage:
    artifact_dirs: 30
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.9
    developer_ergonomics: 53.5
    discoverability: 76.7
    operational_transparency: 66.7
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 10.0
      total: 10
    mcp: first-party
    skills: derived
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/layout-link/layout-link-2026-12-08T224053.png
security:
- kind: authentication
  name: Layout Authentication
  slug: layout-link-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Layout Domain Security
  slug: layout-link-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: layout-link-create-and-confirm-cart
  slug: layout-link-create-and-confirm-cart
  url: https://artifacts.apis.io/layout-link/skills/layout-link-create-and-confirm-cart.md
- name: layout-link-create-user-verify
  slug: layout-link-create-user-verify
  url: https://artifacts.apis.io/layout-link/skills/layout-link-create-user-verify.md
- name: layout-link-images-fetch
  slug: layout-link-images-fetch
  url: https://artifacts.apis.io/layout-link/skills/layout-link-images-fetch.md
- name: layout-link-orders-fetch
  slug: layout-link-orders-fetch
  url: https://artifacts.apis.io/layout-link/skills/layout-link-orders-fetch.md
- name: layout-link-read-menu
  slug: layout-link-read-menu
  url: https://artifacts.apis.io/layout-link/skills/layout-link-read-menu.md
slug: layout-link
tags:
- Food
- Ordering
- Restaurant
- Developers
website: https://layout.link/
---
