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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Panora Agentic Access
  operation_count: 45
  slug: getpanora-com-agentic-access
  summary_line: 45 operations · 13 acting
api_count: 2
apis:
- baseURL: https://api.getpanora.com
  baseurl_source: declared
  description: The addresses API from Panora, for addresses.
  name: Panora Addresses API
  slug: getpanora-com-addresses-api
- baseURL: https://api.getpanora.com
  baseurl_source: declared
  description: Operations with API keys
  name: Panora API Keys API
  slug: getpanora-com-api-keys-api
- baseURL: https://api.getpanora.com
  baseurl_source: declared
  description: Operations with customers
  name: Panora Customers API
  slug: getpanora-com-customers-api
- baseURL: https://api.getpanora.com
  baseurl_source: declared
  description: Operations with emails
  name: Panora Emails API
  slug: getpanora-com-emails-api
- baseURL: https://api.getpanora.com
  baseurl_source: declared
  description: Operations with files and downloads
  name: Panora Files API
  slug: getpanora-com-files-api
- baseURL: https://api.getpanora.com
  baseurl_source: declared
  description: The inventory_items API from Panora, for inventory_items.
  name: Panora Inventory Items API
  slug: getpanora-com-inventory-items-api
- baseURL: https://api.getpanora.com
  baseurl_source: declared
  description: Operations with metrics and analytics
  name: Panora Metrics API
  slug: getpanora-com-metrics-api
- baseURL: https://api.getpanora.com
  baseurl_source: declared
  description: Operations with pricing exceptions
  name: Panora Pricing Exceptions API
  slug: getpanora-com-pricing-exceptions-api
- baseURL: https://api.getpanora.com
  baseurl_source: declared
  description: The purchase_orders API from Panora, for purchase_orders.
  name: Panora Purchase Orders API
  slug: getpanora-com-purchase-orders-api
- baseURL: https://api.getpanora.com
  baseurl_source: declared
  description: Operations with quotes
  name: Panora Quotes API
  slug: getpanora-com-quotes-api
- baseURL: https://api.getpanora.com
  baseurl_source: declared
  description: Operations with signals
  name: Panora Signals API
  slug: getpanora-com-signals-api
- baseURL: https://api.getpanora.com
  baseurl_source: declared
  description: Operations with users
  name: Panora Users API
  slug: getpanora-com-users-api
- baseURL: https://api.getpanora.com
  baseurl_source: declared
  description: Operations with webhooks
  name: Panora Webhooks API
  slug: getpanora-com-webhooks-api
- baseURL: https://api.getpanora.com
  baseurl_source: declared
  description: Healthcheck endpoints
  name: Panora Health Checks API
  slug: getpanora-com-health-checks-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/getpanora-com/agentic-access/getpanora-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getpanora-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/getpanora-com/plans/getpanora-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getpanora-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getpanora-com/rules/getpanora-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getpanora-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getpanora-com/json-ld/getpanora-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getpanora-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getpanora-com/vocabulary/getpanora-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getpanora-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getpanora-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getpanora-com/data-model/getpanora-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getpanora-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/getpanora-com/conventions/getpanora-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getpanora-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/getpanora-com/lifecycle/getpanora-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/getpanora-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getpanora-com/lifecycle/getpanora-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getpanora-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getpanora-com/errors/getpanora-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getpanora-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getpanora-com/conformance/getpanora-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getpanora-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/getpanora-com/overlays/getpanora-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getpanora-com-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getpanora-com/hosts/getpanora-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getpanora-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getpanora-com/vendors/getpanora-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getpanora-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getpanora-com/authentication/getpanora-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getpanora-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://getpanora.com
- group: auth
  href: https://artifacts.apis.io/getpanora-com/security/getpanora-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getpanora-com-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://getpanora.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://getpanora.com/category/news/
- group: start
  title: ''
  type: Login
  url: https://app.getpanora.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getpanora.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/panoratech
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getpanora.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getpanora.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@getpanora.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usepanora/
- group: other
  title: ''
  type: X
  url: https://x.com/getpanora
created: '2026-12-16'
description: Panora is a Y Combinator-backed San Francisco company (founded 2024) that automates purchase order entry for distributors, manufacturers and wholesalers, using AI to turn emailed and inbox-based purchase orders into ERP-ready data, blocking duplicate orders and preventing wrong shipments. The team previously built an open-source unified API for integrations (the panoratech/Panora GitHub repository, now archived); the current product is a hosted web application at app.getpanora.com with a public status page.
image: https://getpanora.com/wp-content/uploads/2025/07/logo-panora-black.svg
json_schemas:
- name: CreatePricingExceptionRequest
  property_count: 12
  slug: getpanora-com-create-pricing-exception-request
- name: EmailResponse
  property_count: 16
  slug: getpanora-com-email-response
- name: PurchaseOrderResponse
  property_count: 16
  slug: getpanora-com-purchase-order-response
- name: SignalWithActionsResponse
  property_count: 14
  slug: getpanora-com-signal-with-actions-response
- name: PricingExceptionResponse
  property_count: 16
  slug: getpanora-com-src-pricing-exceptions-routes-pricing-exception-response
- name: PricingExceptionResponse
  property_count: 14
  slug: getpanora-com-src-pricing-exceptions-tools-chat-schemas-pricing-exception-response
jsonld:
- class_count: 61
  name: Getpanora Com Context
  property_count: 131
  slug: getpanora-com-context
layout: provider
modified: '2026-12-16'
name: Panora
nav: Providers
network: true
overview: 'Panora publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Addresses API, API Keys API, Customers API, and 11 more. Tagged areas include Company, Purchase Orders, Order Automation, Artificial Intelligence, and ERP.


  The Panora catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Panora''s developer surface includes authentication, engineering blog, support, and 25 more developer resources.'
plans:
- name: Panora Plans Pricing
  plan_count: 3
  slug: getpanora-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Panora Rate Limits
  slug: getpanora-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Panora API Rules
  rule_count: 58
  severity_counts:
    error: 48
    hint: 0
    info: 5
    warn: 5
  slug: getpanora-com-rules
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.54
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.7
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 20.3
    discoverability: 67.9
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Panora Authentication
  slug: getpanora-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Panora Domain Security
  slug: getpanora-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: act-on-signals
  slug: getpanora-com-act-on-signals
  url: https://artifacts.apis.io/getpanora-com/skills/getpanora-com-act-on-signals.md
- name: handle-pricing-exceptions
  slug: getpanora-com-handle-pricing-exceptions
  url: https://artifacts.apis.io/getpanora-com/skills/getpanora-com-handle-pricing-exceptions.md
- name: match-inventory-items
  slug: getpanora-com-match-inventory-items
  url: https://artifacts.apis.io/getpanora-com/skills/getpanora-com-match-inventory-items.md
- name: review-purchase-orders
  slug: getpanora-com-review-purchase-orders
  url: https://artifacts.apis.io/getpanora-com/skills/getpanora-com-review-purchase-orders.md
slug: getpanora-com
tags:
- Company
- Purchase Orders
- Order Automation
- Artificial Intelligence
- ERP
- Distribution
- Supply Chain
- Y Combinator
website: https://getpanora.com
---
