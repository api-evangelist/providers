---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 27.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 60
  human_in_the_loop: 0
  name: WareIQ Agentic Access
  operation_count: 89
  slug: wareiq-agentic-access
  summary_line: 89 operations · 60 acting
api_count: 1
apis:
- description: The Core API from WareIQ, for core.
  name: WareIQ Core API
  slug: wareiq-core-api
- description: The Orders API from WareIQ, for orders.
  name: WareIQ Orders API
  slug: wareiq-orders-api
- description: The Products API from WareIQ, for products.
  name: WareIQ Products API
  slug: wareiq-products-api
- description: The Webhooks API from WareIQ, for webhooks.
  name: WareIQ Webhooks API
  slug: wareiq-webhooks-api
artifact_total: 15
asyncapis:
- description: ''
  name: Wareiq Webhooks
  slug: wareiq-webhooks
collections:
- collection_type: postman
  name: WareIQ APIs
  slug: postman-wareiq-apis
common:
- group: design
  href: https://artifacts.apis.io/wareiq/asyncapi/wareiq-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wareiq-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/wareiq/agentic-access/wareiq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wareiq-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/wareiq/rules/wareiq-rules.yml
  title: ''
  type: Spectral
  url: rules/wareiq-rules.yml
- group: design
  href: https://artifacts.apis.io/wareiq/vocabulary/wareiq-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wareiq-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wareiq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wareiq/conventions/wareiq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wareiq-conventions.yml
- group: operate
  href: https://artifacts.apis.io/wareiq/lifecycle/wareiq-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/wareiq-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wareiq/lifecycle/wareiq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wareiq-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wareiq/errors/wareiq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wareiq-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wareiq/conformance/wareiq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wareiq-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wareiq/llms/wareiq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wareiq-llms.txt
- group: other
  href: https://artifacts.apis.io/wareiq/hosts/wareiq-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wareiq-hosts.yml
- group: build
  href: https://artifacts.apis.io/wareiq/integrations/wareiq-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wareiq-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wareiq/vendors/wareiq-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wareiq-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wareiq/authentication/wareiq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wareiq-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wareiq/security/wareiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wareiq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wareiq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://documenter.getpostman.com/view/17076115/U16nM5Tu
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/17076115/U16nM5Tu
- group: company
  title: ''
  type: Blog
  url: https://wareiq.com/resources/blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://wareiq.com/pricing-calculator/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wareiq.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wareiq.com/terms-of-service
- group: build
  title: ''
  type: Integrations
  url: https://wareiq.com/integrations/
- group: company
  title: ''
  type: Careers
  url: https://wareiq.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wareiq/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://wareiq.com/privacy/
created: '2026-12-24'
description: WareIQ is a Y Combinator-backed eCommerce fulfillment and third-party logistics (3PL) company based in Bengaluru, India. It runs a pan-India network of fulfillment centers with same-day and next-day delivery, multi-carrier shipping, and a central fulfillment platform (OMS and WMS) for brands selling through D2C websites, marketplaces, quick commerce and B2B channels. WareIQ publishes a public Postman collection, "WareIQ APIs", documenting its platform API for order lifecycle actions (create, cancel, returns, NDR, pickups and manifests), pincode serviceability and courier estimates, shipment tracking, downloads of labels and invoices, warehouse and seller management, SKU and inventory management, and third-party status-update webhooks, authenticated with an API token in the Authorization header.
image: https://wareiq-prelogin.s3.ap-south-1.amazonaws.com/wp-content/uploads/2024/01/19150418/WareIQ.png
layout: provider
modified: '2026-12-24'
name: WareIQ
nav: Providers
network: true
overview: 'WareIQ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Core API, Orders API, Products API, and 1 more. Tagged areas include Company, E-Commerce, Fulfillment, Logistics, and Shipping.


  The WareIQ catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  WareIQ''s developer surface includes authentication, documentation, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: WareIQ Plans Pricing
  plan_count: 0
  slug: wareiq-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: WareIQ Rate Limits
  slug: wareiq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: WareIQ API Rules
  rule_count: 43
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 4
  slug: wareiq-rules
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.46
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 20.4
    developer_ergonomics: 29.7
    discoverability: 64.3
    operational_transparency: 14.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: WareIQ Authentication
  slug: wareiq-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: WareIQ Domain Security
  slug: wareiq-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: wareiq-add-order-and-get-details
  slug: wareiq-add-order-and-get-details
  url: https://artifacts.apis.io/wareiq/skills/wareiq-add-order-and-get-details.md
- name: wareiq-assign-warehouse-and-create-pickup
  slug: wareiq-assign-warehouse-and-create-pickup
  url: https://artifacts.apis.io/wareiq/skills/wareiq-assign-warehouse-and-create-pickup.md
- name: wareiq-create-and-map-product
  slug: wareiq-create-and-map-product
  url: https://artifacts.apis.io/wareiq/skills/wareiq-create-and-map-product.md
slug: wareiq
tags:
- Company
- E-Commerce
- Fulfillment
- Logistics
- Shipping
- Warehousing
- 3PL
- India
- Order Management
website: https://www.wareiq.com/
---
