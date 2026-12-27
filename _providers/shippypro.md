---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Shippypro Agentic Access
  operation_count: 55
  slug: shippypro-agentic-access
  summary_line: 55 operations · 33 acting
api_count: 1
apis:
- baseURL: https://api.shippypro.com
  baseurl_source: declared
  description: The Addresses API from Shippypro, for addresses.
  name: Shippypro Addresses API
  slug: shippypro-addresses-api
- baseURL: https://api.shippypro.com
  baseurl_source: declared
  description: The Carriers API from Shippypro, for carriers.
  name: Shippypro Carriers API
  slug: shippypro-carriers-api
- baseURL: https://api.shippypro.com
  baseurl_source: declared
  description: The Dropoff Points API from Shippypro, for dropoff points.
  name: Shippypro Dropoff Points API
  slug: shippypro-dropoff-points-api
- baseURL: https://api.shippypro.com
  baseurl_source: declared
  description: The Manifest API from Shippypro, for manifest.
  name: Shippypro Manifest API
  slug: shippypro-manifest-api
- baseURL: https://api.shippypro.com
  baseurl_source: declared
  description: The Marketplaces API from Shippypro, for marketplaces.
  name: Shippypro Marketplaces API
  slug: shippypro-marketplaces-api
- baseURL: https://api.shippypro.com
  baseurl_source: declared
  description: The Monitoring API from Shippypro, for monitoring.
  name: Shippypro Monitoring API
  slug: shippypro-monitoring-api
- baseURL: https://api.shippypro.com
  baseurl_source: declared
  description: The Orders API from Shippypro, for orders.
  name: Shippypro Orders API
  slug: shippypro-orders-api
- baseURL: https://api.shippypro.com
  baseurl_source: declared
  description: The Paperless API from Shippypro, for paperless.
  name: Shippypro Paperless API
  slug: shippypro-paperless-api
- baseURL: https://api.shippypro.com
  baseurl_source: declared
  description: The Pickup API from Shippypro, for pickup.
  name: Shippypro Pickup API
  slug: shippypro-pickup-api
- baseURL: https://api.shippypro.com
  baseurl_source: declared
  description: The Printing API from Shippypro, for printing.
  name: Shippypro Printing API
  slug: shippypro-printing-api
- baseURL: https://api.shippypro.com
  baseurl_source: declared
  description: The Shipments API from Shippypro, for shipments.
  name: Shippypro Shipments API
  slug: shippypro-shipments-api
- baseURL: https://api.shippypro.com
  baseurl_source: declared
  description: ShippyPro uses webhooks to notify your application when an event happens in your account. Webhooks are particularly useful for asynchronous events like when a carrier confirms a label creation, a ship
  name: Shippypro Webhooks API
  slug: shippypro-webhooks-api
- baseURL: https://api.shippypro.com
  baseurl_source: declared
  description: The White Labels API from Shippypro, for white labels.
  name: Shippypro White Labels API
  slug: shippypro-white-labels-api
artifact_total: 29
asyncapis:
- description: ''
  name: Shippypro Webhooks
  slug: shippypro-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/shippypro/agentic-access/shippypro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shippypro-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/shippypro/plans/shippypro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shippypro-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shippypro/rules/shippypro-rules.yml
  title: ''
  type: Spectral
  url: rules/shippypro-rules.yml
- group: design
  href: https://artifacts.apis.io/shippypro/json-ld/shippypro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shippypro-context.jsonld
- group: design
  href: https://artifacts.apis.io/shippypro/vocabulary/shippypro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shippypro-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/shippypro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shippypro/asyncapi/shippypro-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shippypro-webhooks.yml
- group: design
  href: https://artifacts.apis.io/shippypro/data-model/shippypro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shippypro-data-model.yml
- group: design
  href: https://artifacts.apis.io/shippypro/errors/shippypro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shippypro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shippypro/conformance/shippypro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shippypro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shippypro/llms/shippypro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shippypro-llms.txt
- group: other
  href: https://artifacts.apis.io/shippypro/hosts/shippypro-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shippypro-hosts.yml
- group: other
  href: https://artifacts.apis.io/shippypro/vendors/shippypro-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shippypro-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shippypro.com/en/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://help.shippypro.com/en/knowledge
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shippypro.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.shippypro.com/register.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shippypro.com/en/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shippypro.com/en/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.shippypro.com/en/newsroom
- group: docs
  title: ''
  type: Documentation
  url: https://help.shippypro.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.shippypro.com/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ShippyPro
- group: auth
  href: https://artifacts.apis.io/shippypro/authentication/shippypro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shippypro-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shippypro/security/shippypro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shippypro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shippypro.com/en/
created: '2026-12-21'
description: Shippypro provides a shipping management platform that integrates with major eCommerce marketplaces and carriers, offering automated label generation, tracking, and multi‑carrier rate shopping. The service helps online retailers streamline order fulfillment, reduce shipping costs, and improve customer experience through real‑time shipment visibility and customizable workflows. ShippyPro supports integrations with Shopify, WooCommerce, Magento, and many others, delivering a comprehensive solution for global eCommerce logistics.
image: https://public-website-hb.shippypro.com/hubfs/ShippyPro%20-%20Web%20cover%20image.png
json_schemas:
- name: CreateCrossBorderInvoiceParams
  property_count: 24
  slug: shippypro-create-cross-border-invoice-params
- name: EditParams
  property_count: 26
  slug: shippypro-edit-params
- name: PutOrderParams
  property_count: 18
  slug: shippypro-put-order-params
- name: PutShippedOrderParams
  property_count: 27
  slug: shippypro-put-shipped-order-params
- name: RegisterNewUserParams
  property_count: 35
  slug: shippypro-register-new-user-params
- name: ShipParams
  property_count: 52
  slug: shippypro-ship-params
jsonld:
- class_count: 115
  name: Shippypro Context
  property_count: 291
  slug: shippypro-context
layout: provider
modified: '2026-12-21'
name: Shippypro
nav: Providers
network: true
overview: 'Shippypro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Addresses API, Carriers API, Dropoff Points API, and 10 more. Tagged areas include Shipping, E-Commerce, Logistics, Integration, and Company.


  The Shippypro catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Shippypro''s developer surface includes support, signup flow, pricing, documentation, API reference, authentication, and 20 more developer resources.'
plans:
- name: Shippypro Plans Pricing
  plan_count: 5
  slug: shippypro-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Shippypro API Rules
  rule_count: 54
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 4
  slug: shippypro-rules
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.55
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.9
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Shippypro Authentication
  slug: shippypro-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Shippypro Domain Security
  slug: shippypro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: shippypro-create-shipment
  slug: shippypro-create-shipment
  url: https://artifacts.apis.io/shippypro/skills/shippypro-create-shipment.md
- name: shippypro-manifest-workflow
  slug: shippypro-manifest-workflow
  url: https://artifacts.apis.io/shippypro/skills/shippypro-manifest-workflow.md
- name: shippypro-pickup-booking
  slug: shippypro-pickup-booking
  url: https://artifacts.apis.io/shippypro/skills/shippypro-pickup-booking.md
slug: shippypro
tags:
- Shipping
- E-Commerce
- Logistics
- Integration
- Company
website: https://www.shippypro.com/en/
---
