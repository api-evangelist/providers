---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Synchronity Agentic Access
  operation_count: 23
  slug: synchronity-app-agentic-access
  summary_line: 23 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.synchronity.app
  baseurl_source: declared
  description: Agent registration, delegation, and token management
  name: Synchronity Auth API
  slug: synchronity-app-auth-api
- baseURL: https://api.synchronity.app
  baseurl_source: declared
  description: Cart session management
  name: Synchronity Cart API
  slug: synchronity-app-cart-api
- baseURL: https://api.synchronity.app
  baseurl_source: declared
  description: Order execution and tracking
  name: Synchronity Checkout API
  slug: synchronity-app-checkout-api
- baseURL: https://api.synchronity.app
  baseurl_source: declared
  description: Site discovery and capability inspection
  name: Synchronity Discovery API
  slug: synchronity-app-discovery-api
- baseURL: https://api.synchronity.app
  baseurl_source: declared
  description: Cross-site aggregated operations
  name: Synchronity Multi Site API
  slug: synchronity-app-multi-site-api
- baseURL: https://api.synchronity.app
  baseurl_source: declared
  description: The Payments API from Synchronity — 1 operation(s) for payments.
  name: Synchronity Payments API
  slug: synchronity-app-payments-api
- baseURL: https://api.synchronity.app
  baseurl_source: declared
  description: Product search and retrieval
  name: Synchronity Products API
  slug: synchronity-app-products-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/synchronity-app/capabilities/synchronity-app-capability-edges.yml
  title: Synchronity Business Capability Map
  type: CapabilityMap
  url: capabilities/synchronity-app-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/synchronity-app/plans/synchronity-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/synchronity-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/synchronity-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/synchronity-app/data-model/synchronity-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/synchronity-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/synchronity-app/cli/synchronity-app-cli.yml
  title: ''
  type: CLI
  url: cli/synchronity-app-cli.yml
- group: auth
  href: https://artifacts.apis.io/synchronity-app/authentication/synchronity-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/synchronity-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/synchronity-app/errors/synchronity-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/synchronity-app-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/synchronity-app/llms/synchronity-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/synchronity-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/synchronity-app/well-known/synchronity-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/synchronity-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/synchronity-app/hosts/synchronity-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/synchronity-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/synchronity-app/vendors/synchronity-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/synchronity-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://synchronity.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://synchronity.app/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://synchronity.app/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/themewireco/synchronity/releases/latest/download/synchronity.mcpb
- group: docs
  title: ''
  type: APIReference
  url: https://synchronity.app/docs/reference/api
- group: auth
  href: https://artifacts.apis.io/synchronity-app/security/synchronity-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synchronity-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://synchronity.app/
- group: docs
  title: ''
  type: Documentation
  url: https://synchronity.app/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://synchronity.app/docs/quickstart
created: '2026-11-26'
description: Synchronity provides agentic commerce infrastructure that enables AI assistants to shop, manage carts, and checkout across Shopify, WooCommerce, and custom stores, with human approval built in. It offers free shopper tier and paid merchant plans, supporting seamless integration via its Model Context Protocol.
image: https://synchronity.app/opengraph-image?ad72b3b754781c9e
json_schemas:
- name: AgentRegistrationRequest
  property_count: 4
  slug: synchronity-app-agent-registration-request
- name: AMPSCapabilityManifest
  property_count: 8
  slug: synchronity-app-ampscapability-manifest
- name: AMPSCart
  property_count: 10
  slug: synchronity-app-ampscart
- name: AMPSOrder
  property_count: 13
  slug: synchronity-app-ampsorder
- name: AMPSProduct
  property_count: 17
  slug: synchronity-app-ampsproduct
- name: CompareProductsRequest
  property_count: 3
  slug: synchronity-app-compare-products-request
jsonld:
- class_count: 46
  name: Synchronity App Context
  property_count: 114
  slug: synchronity-app-context
layout: provider
modified: '2026-11-26'
name: Synchronity
nav: Providers
network: true
overview: 'Synchronity publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Auth API, Cart API, Checkout API, and 4 more. Tagged areas include Commerce Infrastructure, AI Assistant, Storefront Integration, Identity Tokens, and Human Delegation.


  The Synchronity catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Synchronity''s developer surface includes CLI, authentication, changelog, API reference, documentation, getting-started guide, and 14 more developer resources.'
plans:
- name: Synchronity Plans Pricing
  plan_count: 3
  slug: synchronity-app-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Synchronity API Rules
  rule_count: 69
  severity_counts:
    error: 61
    hint: 0
    info: 2
    warn: 6
  slug: synchronity-app-rules
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 17.9
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.97
  coverage:
    artifact_dirs: 23
    catalog_earned: 64.5
    catalog_earned_first_party: 12.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 70.8
    developer_ergonomics: 55.1
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Synchronity Authentication
  slug: synchronity-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Synchronity Domain Security
  slug: synchronity-app-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: synchronity-app-checkout-order
  slug: synchronity-app-checkout-order
  url: https://artifacts.apis.io/synchronity-app/skills/synchronity-app-checkout-order.md
- name: synchronity-app-create-and-checkout-cart
  slug: synchronity-app-create-and-checkout-cart
  url: https://artifacts.apis.io/synchronity-app/skills/synchronity-app-create-and-checkout-cart.md
slug: synchronity-app
tags:
- Commerce Infrastructure
- AI Assistant
- Storefront Integration
- Identity Tokens
- Human Delegation
- Unified Gateway
website: https://synchronity.app/
---
