---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: na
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
    mcp_server: templated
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for NanoCart e-commerce platform
  name: NanoCart API
  slug: nanocart-api
- baseURL: https://api.nanocart.io
  baseurl_source: declared
  description: 'NanoCart API as documented publicly: 70 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: NanoCart API
  slug: nanocart-io-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/nanocart-io/capabilities/nanocart-io-capability-edges.yml
  title: NanoCart Business Capability Map
  type: CapabilityMap
  url: capabilities/nanocart-io-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/nanocart-io/rules/nanocart-io-rules.yml
  title: ''
  type: Spectral
  url: rules/nanocart-io-rules.yml
- group: design
  href: https://artifacts.apis.io/nanocart-io/json-ld/nanocart-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nanocart-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/nanocart-io/vocabulary/nanocart-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nanocart-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nanocart-io/data-model/nanocart-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nanocart-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/nanocart-io/conformance/nanocart-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nanocart-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nanocart-io/llms/nanocart-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nanocart-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/nanocart-io/mcp/nanocart-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nanocart-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/nanocart-io/hosts/nanocart-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nanocart-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/nanocart-io/vendors/nanocart-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nanocart-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nanocart.io/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nanocart.io/legal/privacy.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nanocart.io/#payments-stripe
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nanocart.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.nanocart.io</div
- group: auth
  href: https://artifacts.apis.io/nanocart-io/security/nanocart-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nanocart-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nanocart.io/
created: '2026-11-19'
description: NanoCart provides a platform that turns any website, product page, link-in-bio, or hosted storefront into a real selling machine. It supports one-time and monthly donations, integrates Stripe and PayPal, offers zero transaction fees, and includes AI Studio to build storefronts from descriptions. The official NanoCart MCP server enables AI agents to run stores, handling orders, inventory, analytics, and webhooks without platform bloat.
image: https://nanocart.io/media/hosted_screenshot_web.jpg
json_schemas:
- name: GetShopMyStoreAdminProductsResponse
  property_count: 14
  slug: nanocart-io-get-shop-my-store-admin-products-response
- name: GetShopStoreidStorefrontConfigResponse
  property_count: 20
  slug: nanocart-io-get-shop-storeid-storefront-config-response
- name: PostShopStoreidAdminCouponsRequest
  property_count: 7
  slug: nanocart-io-post-shop-storeid-admin-coupons-request
- name: PostShopStoreidAdminDonationsCampaignsRequest
  property_count: 16
  slug: nanocart-io-post-shop-storeid-admin-donations-campaigns-request
- name: PutShopStoreidAdminDonationsCampaignsCampaignidRequest
  property_count: 15
  slug: nanocart-io-put-shop-storeid-admin-donations-campaigns-campaignid-request
- name: PutShopStoreidAdminStorefrontRequest
  property_count: 17
  slug: nanocart-io-put-shop-storeid-admin-storefront-request
jsonld:
- class_count: 71
  name: Nanocart Io Context
  property_count: 159
  slug: nanocart-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.nanocart.io requiring an API key.
  name: NanoCart MCP Server
  slug: nanocart-io-mcp-yml
modified: '2026-11-19'
name: NanoCart
nav: Providers
network: true
overview: 'NanoCart is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Checkout, Artificial Intelligence, Donations, and Storefront.


  The NanoCart catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NanoCart''s developer surface includes getting-started guide, documentation, and 15 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: NanoCart API Rules
  rule_count: 50
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 2
  slug: nanocart-io-rules
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 19.5
      score: 12.2
      weight: 0.15
    base: 23.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.43
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 19.8
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.4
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NanoCart Domain Security
  slug: nanocart-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nanocart-io
tags:
- E-Commerce
- Checkout
- Artificial Intelligence
- Donations
- Storefront
website: https://nanocart.io/
---
