---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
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
  score: 36.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://mcp.tiny-shops.com
  baseurl_source: declared
  description: Tiny Shops API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: Tiny Shops API
  slug: tiny-shops-com-api
artifact_total: 11
asyncapis:
- description: ''
  name: Tiny Shops Com Webhooks
  slug: tiny-shops-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/tiny-shops-com/plans/tiny-shops-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tiny-shops-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tiny-shops-com/rules/tiny-shops-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tiny-shops-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tiny-shops-com/json-ld/tiny-shops-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tiny-shops-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tiny-shops-com/vocabulary/tiny-shops-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tiny-shops-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tiny-shops-com/asyncapi/tiny-shops-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tiny-shops-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tiny-shops-com/data-model/tiny-shops-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tiny-shops-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tiny-shops-com/conformance/tiny-shops-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tiny-shops-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tiny-shops-com/llms/tiny-shops-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tiny-shops-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tiny-shops-com/well-known/tiny-shops-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tiny-shops-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tiny-shops-com/hosts/tiny-shops-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tiny-shops-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tiny-shops-com/vendors/tiny-shops-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tiny-shops-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tiny-shops.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tiny-shops.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://tiny-shops.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://tiny-shops.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tiny-shops.com/docs/getting-started/introduction
- group: auth
  href: https://artifacts.apis.io/tiny-shops-com/security/tiny-shops-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiny-shops-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tiny-shops.com/en
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tiny-shops.com/docs/developers/orders-api-and-webhooks
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://tiny-shops.com/en
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Tiny Shops provides a no-code Telegram Mini App store builder and in‑chat digital goods platform. It offers an Orders API and Webhooks that let external systems read orders, mark them paid or shipped, and receive signed webhook notifications for every change. The platform also hosts a remote MCP server for tool integration.
image: https://tiny-shops.com/opengraph-image?d5c5fec8ab9912ae
json_schemas:
- name: PostV1GetOrderRequest
  property_count: 1
  slug: tiny-shops-com-post-v1-get-order-request
- name: PostV1SetOrderStatusRequest
  property_count: 2
  slug: tiny-shops-com-post-v1-set-order-status-request
- name: PostV1ShipOrderRequest
  property_count: 5
  slug: tiny-shops-com-post-v1-ship-order-request
- name: PostYourEndpointRequest
  property_count: 4
  slug: tiny-shops-com-post-your-endpoint-request
- name: PostYourEndpointResponse
  property_count: 2
  slug: tiny-shops-com-post-your-endpoint-response
jsonld:
- class_count: 5
  name: Tiny Shops Com Context
  property_count: 11
  slug: tiny-shops-com-context
layout: provider
modified: '2026-12-23'
name: Tiny Shops
nav: Providers
network: true
overview: 'Tiny Shops is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Telegram, Digital Goods, Payments, and Marketplace.


  The Tiny Shops catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Tiny Shops'' developer surface includes pricing, engineering blog, getting-started guide, documentation, and 15 more developer resources.'
plans:
- name: Tiny Shops Plans Pricing
  plan_count: 3
  slug: tiny-shops-com-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Tiny Shops API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: tiny-shops-com-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    base: 34.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.1
  coverage:
    artifact_dirs: 18
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tiny Shops Domain Security
  slug: tiny-shops-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tiny-shops-com
tags:
- E-Commerce
- Telegram
- Digital Goods
- Payments
- Marketplace
website: https://tiny-shops.com/en
---
