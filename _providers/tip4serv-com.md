---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 42
  human_in_the_loop: 0
  name: Tip4Serv Agentic Access
  operation_count: 74
  slug: tip4serv-com-agentic-access
  summary_line: 74 operations · 42 acting
api_count: 1
apis:
- baseURL: https://api.tip4serv.com/v1
  baseurl_source: declared
  description: Operations related to checkout
  name: Tip4Serv Checkout API
  slug: tip4serv-com-checkout-api
- baseURL: https://api.tip4serv.com/v1
  baseurl_source: declared
  description: Operations related to customers
  name: Tip4Serv Customers API
  slug: tip4serv-com-customers-api
- baseURL: https://api.tip4serv.com/v1
  baseurl_source: declared
  description: Operations related to discounts
  name: Tip4Serv Discounts API
  slug: tip4serv-com-discounts-api
- baseURL: https://api.tip4serv.com/v1
  baseurl_source: declared
  description: Operations related to discounts from a user viewpoint.
  name: Tip4Serv Discounts (User) API
  slug: tip4serv-com-discounts-user-api
- baseURL: https://api.tip4serv.com/v1
  baseurl_source: declared
  description: Server-to-server OAuth onboarding for partner integrations. Use the Partner API key as a Bearer token. Supported permission identifiers are `create-servers`, `create-products`, `webhooks.receive`, `re
  name: Tip4Serv Partner Connect API
  slug: tip4serv-com-partner-connect-api
- baseURL: https://api.tip4serv.com/v1
  baseurl_source: declared
  description: Operations related to payments
  name: Tip4Serv Payments API
  slug: tip4serv-com-payments-api
- baseURL: https://api.tip4serv.com/v1
  baseurl_source: declared
  description: Operations related to payments from a user viewpoint.
  name: Tip4Serv Payments (User) API
  slug: tip4serv-com-payments-user-api
- baseURL: https://api.tip4serv.com/v1
  baseurl_source: declared
  description: Operations related to products
  name: Tip4Serv Products API
  slug: tip4serv-com-products-api
- baseURL: https://api.tip4serv.com/v1
  baseurl_source: declared
  description: Operations related to servers
  name: Tip4Serv Servers API
  slug: tip4serv-com-servers-api
- baseURL: https://api.tip4serv.com/v1
  baseurl_source: declared
  description: General operations related to the store
  name: Tip4Serv Store API
  slug: tip4serv-com-store-api
- baseURL: https://api.tip4serv.com/v1
  baseurl_source: declared
  description: Operations related to subscriptions
  name: Tip4Serv Subscriptions API
  slug: tip4serv-com-subscriptions-api
- baseURL: https://api.tip4serv.com/v1
  baseurl_source: declared
  description: Operations related to subscriptions from a user viewpoint.
  name: Tip4Serv Subscriptions (User) API
  slug: tip4serv-com-subscriptions-user-api
- baseURL: https://api.tip4serv.com/v1
  baseurl_source: declared
  description: Operations related to the user account from a user viewpoint.
  name: Tip4Serv User API
  slug: tip4serv-com-user-api
artifact_total: 30
asyncapis:
- description: ''
  name: Tip4Serv Com Webhooks
  slug: tip4serv-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/tip4serv-com/capabilities/tip4serv-com-capability-edges.yml
  title: Tip4Serv Business Capability Map
  type: CapabilityMap
  url: capabilities/tip4serv-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tip4serv-com/agentic-access/tip4serv-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tip4serv-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tip4serv-com/plans/tip4serv-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tip4serv-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tip4serv-com/rules/tip4serv-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tip4serv-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tip4serv-com/json-ld/tip4serv-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tip4serv-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tip4serv-com/vocabulary/tip4serv-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tip4serv-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tip4serv-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tip4serv-com/asyncapi/tip4serv-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tip4serv-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tip4serv-com/data-model/tip4serv-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tip4serv-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tip4serv-com/errors/tip4serv-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tip4serv-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tip4serv-com/conformance/tip4serv-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tip4serv-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tip4serv-com/llms/tip4serv-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tip4serv-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tip4serv-com/well-known/tip4serv-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tip4serv-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tip4serv-com/hosts/tip4serv-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tip4serv-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tip4serv-com/vendors/tip4serv-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tip4serv-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tip4serv.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://tip4serv.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://tip4serv.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://tip4serv.com/news
- group: start
  title: ''
  type: Login
  url: https://tip4serv.com/login
- group: company
  title: ''
  type: Blog
  url: https://blog.tip4serv.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tip4serv.com/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://dev.tip4serv.com/
- group: docs
  title: ''
  type: APIReference
  url: https://tip4serv.gitbook.io/tip4serv-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tip4Serv
- group: auth
  href: https://artifacts.apis.io/tip4serv-com/authentication/tip4serv-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tip4serv-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tip4serv-com/security/tip4serv-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tip4serv-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tip4serv.com/
created: '2026-11-26'
description: Tip4Serv provides a platform for monetizing game servers, mobile games, and PC games. It enables creators to set up D2C web stores and sell kits, bundles, VIP ranks, in‑game items, and virtual currency. Purchases can be automatically delivered in‑game, on Discord, or on popular platforms such as FiveM, Minecraft, Rust, ARK, DayZ, Gmod, Hytale and more, streamlining the revenue flow for developers and community managers.
image: https://tip4serv.com/pages/images/logo_round_purple.png
json_schemas:
- name: CreateProduct
  property_count: 32
  slug: tip4serv-com-create-product
- name: PaymentGeneral
  property_count: 23
  slug: tip4serv-com-payment-general
- name: Payment
  property_count: 25
  slug: tip4serv-com-payment
- name: ProductGeneral
  property_count: 22
  slug: tip4serv-com-product-general
- name: Product
  property_count: 45
  slug: tip4serv-com-product
- name: UpdateProduct
  property_count: 32
  slug: tip4serv-com-update-product
jsonld:
- class_count: 65
  name: Tip4Serv Com Context
  property_count: 217
  slug: tip4serv-com-context
layout: provider
modified: '2026-11-26'
name: Tip4Serv
nav: Providers
network: true
overview: 'Tip4Serv publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Checkout API, Customers API, Discounts API, and 10 more. Tagged areas include Gaming, Monetization, E-Commerce, and Platform.


  The Tip4Serv catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Tip4Serv''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, API reference, authentication, and 21 more developer resources.'
plans:
- name: Tip4Serv Plans Pricing
  plan_count: 3
  slug: tip4serv-com-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Tip4Serv API Rules
  rule_count: 71
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 11
  slug: tip4serv-com-rules
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.24
  coverage:
    artifact_dirs: 25
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 48.3
    discoverability: 66.1
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tip4Serv Authentication
  slug: tip4serv-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tip4Serv Domain Security
  slug: tip4serv-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: tip4serv-com-checkout-process
  slug: tip4serv-com-checkout-process
  url: https://artifacts.apis.io/tip4serv-com/skills/tip4serv-com-checkout-process.md
- name: tip4serv-com-get-subscription-details
  slug: tip4serv-com-get-subscription-details
  url: https://artifacts.apis.io/tip4serv-com/skills/tip4serv-com-get-subscription-details.md
- name: tip4serv-com-manage-cart-fields
  slug: tip4serv-com-manage-cart-fields
  url: https://artifacts.apis.io/tip4serv-com/skills/tip4serv-com-manage-cart-fields.md
- name: tip4serv-com-partner-connect-authorization-flow
  slug: tip4serv-com-partner-connect-authorization-flow
  url: https://artifacts.apis.io/tip4serv-com/skills/tip4serv-com-partner-connect-authorization-flow.md
slug: tip4serv-com
tags:
- Gaming
- Monetization
- E-Commerce
- Platform
website: https://tip4serv.com/
---
