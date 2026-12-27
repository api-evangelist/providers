---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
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
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
  score: 47.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Order Protection Agentic Access
  operation_count: 20
  slug: orderprotectioncom-agentic-access
  summary_line: 20 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.production.orderprotection.com
  baseurl_source: declared
  description: The Fulfillments API from Order Protection, for fulfillments.
  name: Order Protection Fulfillments API
  slug: orderprotectioncom-fulfillments-api
- baseURL: https://api.production.orderprotection.com
  baseurl_source: declared
  description: The Order Lookup API from Order Protection, for order lookup.
  name: Order Protection Order Lookup API
  slug: orderprotectioncom-order-lookup-api
- baseURL: https://api.production.orderprotection.com
  baseurl_source: declared
  description: The Orders API from Order Protection, for orders.
  name: Order Protection Orders API
  slug: orderprotectioncom-orders-api
artifact_total: 17
asyncapis:
- description: ''
  name: Orderprotectioncom Webhooks
  slug: orderprotectioncom-webhooks
common:
- group: other
  href: https://artifacts.apis.io/orderprotectioncom/vendors/orderprotectioncom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orderprotectioncom-vendors.yml
- group: agent
  href: https://artifacts.apis.io/orderprotectioncom/agentic-access/orderprotectioncom-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orderprotectioncom-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/orderprotectioncom/plans/orderprotectioncom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orderprotectioncom-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/orderprotectioncom/rules/orderprotectioncom-rules.yml
  title: ''
  type: Spectral
  url: rules/orderprotectioncom-rules.yml
- group: design
  href: https://artifacts.apis.io/orderprotectioncom/json-ld/orderprotectioncom-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/orderprotectioncom-context.jsonld
- group: design
  href: https://artifacts.apis.io/orderprotectioncom/vocabulary/orderprotectioncom-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/orderprotectioncom-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/orderprotectioncom/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/orderprotectioncom/asyncapi/orderprotectioncom-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/orderprotectioncom-webhooks.yml
- group: design
  href: https://artifacts.apis.io/orderprotectioncom/data-model/orderprotectioncom-data-model.yml
  title: ''
  type: DataModel
  url: data-model/orderprotectioncom-data-model.yml
- group: auth
  href: https://artifacts.apis.io/orderprotectioncom/authentication/orderprotectioncom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orderprotectioncom-authentication.yml
- group: design
  href: https://artifacts.apis.io/orderprotectioncom/errors/orderprotectioncom-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/orderprotectioncom-problem-types.yml
- group: design
  href: https://artifacts.apis.io/orderprotectioncom/conformance/orderprotectioncom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orderprotectioncom-conformance.yml
- group: agent
  href: https://artifacts.apis.io/orderprotectioncom/llms/orderprotectioncom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orderprotectioncom-llms.txt
- group: other
  href: https://artifacts.apis.io/orderprotectioncom/a2a/orderprotectioncom-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/orderprotectioncom-a2a.yml
- group: agent
  href: https://artifacts.apis.io/orderprotectioncom/well-known/orderprotectioncom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orderprotectioncom-well-known.yml
- group: other
  href: https://artifacts.apis.io/orderprotectioncom/hosts/orderprotectioncom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orderprotectioncom-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orderprotection.com/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://orderprotection.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orderprotection.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://orderprotection.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/orderprotection
- group: operate
  title: ''
  type: ChangeLog
  url: https://orderprotection.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://orderprotection.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.orderprotection.com/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.orderprotection.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.orderprotection.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/orderprotectioncom/security/orderprotectioncom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orderprotectioncom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orderprotection.com
created: '2026-12-17'
description: Order Protection provides AI‑led claims handling for shipping, warranty, and in‑store purchases. Their platform promises a four‑minute median first response and a fifteen‑minute median resolution, all under the brand of the client. The service automates claim intake, verification, and settlement, aiming to reduce friction for both merchants and consumers. It leverages machine learning to triage issues, route them to appropriate teams, and keep customers informed throughout the process. Order Protection positions itself as a turnkey solution for retailers seeking to improve post‑sale support and protect revenue.
image: https://framerusercontent.com/images/Oqf5FSDj1UyKB1jzguqAvfjG4H4.png
json_schemas:
- name: CreateFulfillmentInput
  property_count: 8
  slug: orderprotectioncom-create-fulfillment-input
- name: OrderCreateDto
  property_count: 25
  slug: orderprotectioncom-order-create-dto
- name: Order
  property_count: 28
  slug: orderprotectioncom-order
- name: OrderUpdateDto
  property_count: 18
  slug: orderprotectioncom-order-update-dto
- name: PaginatedDto
  property_count: 3
  slug: orderprotectioncom-paginated-dto
- name: UpdateFulfillmentStatusInput
  property_count: 1
  slug: orderprotectioncom-update-fulfillment-status-input
jsonld:
- class_count: 17
  name: Orderprotectioncom Context
  property_count: 64
  slug: orderprotectioncom-context
layout: provider
modified: '2026-12-17'
name: Order Protection
nav: Providers
network: true
overview: 'Order Protection publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Fulfillments API, Order Lookup API, and Orders API. Tagged areas include Insurance, Artificial Intelligence, Claims, E-Commerce, and Software-as-a-Service.


  The Order Protection catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Order Protection''s developer surface includes authentication, pricing, changelog, engineering blog, getting-started guide, documentation, API reference, and 21 more developer resources.'
plans:
- name: Order Protection Plans Pricing
  plan_count: 3
  slug: orderprotectioncom-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Order Protection API Rules
  rule_count: 54
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 9
  slug: orderprotectioncom-rules
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.85
      facet: regulatory
      mean: 16.6
      score: 22.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.12
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 69.7
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 51.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 22.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Order Protection Authentication
  slug: orderprotectioncom-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Order Protection Domain Security
  slug: orderprotectioncom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: orderprotectioncom-create-and-retrieve-order
  slug: orderprotectioncom-create-and-retrieve-order
  url: https://artifacts.apis.io/orderprotectioncom/skills/orderprotectioncom-create-and-retrieve-order.md
slug: orderprotectioncom
tags:
- Insurance
- Artificial Intelligence
- Claims
- E-Commerce
- Software-as-a-Service
website: https://orderprotection.com
---
