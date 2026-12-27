---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Upserve Agentic Access
  operation_count: 33
  slug: upserve-agentic-access
  summary_line: 33 operations · 10 acting
api_count: 3
apis:
- baseURL: https://api.breadcrumb.com/ws/v2
  baseurl_source: declared
  description: The Cashier Payments API from Upserve, for cashier payments.
  name: Upserve Cashier Payments API
  slug: upserve-cashier-payments-api
- baseURL: https://api.breadcrumb.com/ws/v2
  baseurl_source: declared
  description: The Categories API from Upserve, for categories.
  name: Upserve Categories API
  slug: upserve-categories-api
- baseURL: https://hq.breadcrumb.com/ws/v2
  baseurl_source: declared
  description: The Checks API from Upserve, for checks.
  name: Upserve Checks API
  slug: upserve-checks-api
- baseURL: https://api.breadcrumb.com/ws/v2
  baseurl_source: declared
  description: The Day Parts API from Upserve, for day parts.
  name: Upserve Day Parts API
  slug: upserve-day-parts-api
- baseURL: https://api.breadcrumb.com/ws/v2
  baseurl_source: declared
  description: The Employees API from Upserve, for employees.
  name: Upserve Employees API
  slug: upserve-employees-api
- baseURL: https://api.breadcrumb.com/ws/v2
  baseurl_source: declared
  description: The Items API from Upserve, for items.
  name: Upserve Items API
  slug: upserve-items-api
- baseURL: https://hq.breadcrumb.com/ws/v1
  baseurl_source: declared
  description: Partner integrations may request the Upserve Menu associated with their partner integration. Please note that this API currently only supports one menu per partner integration at this time.
  name: Upserve Menu API
  slug: upserve-menu-api
- baseURL: https://api.breadcrumb.com/ws/v2
  baseurl_source: declared
  description: Provides access to Upserve POS Menu Modifiers
  name: Upserve Modifiers API
  slug: upserve-modifiers-api
- baseURL: https://hq.breadcrumb.com/ws/v1
  baseurl_source: declared
  description: Partner integrations may submit an Online Order via the Orders endpoint.
  name: Upserve Orders API
  slug: upserve-orders-api
- baseURL: https://api.breadcrumb.com/ws/v2
  baseurl_source: declared
  description: The Payment Auth API from Upserve, for payment auth.
  name: Upserve Payment Auth API
  slug: upserve-payment-auth-api
- baseURL: https://api.breadcrumb.com/ws/v2
  baseurl_source: declared
  description: The Refunds API from Upserve, for refunds.
  name: Upserve Refunds API
  slug: upserve-refunds-api
- baseURL: https://api.breadcrumb.com/ws/v2
  baseurl_source: declared
  description: The Tables API from Upserve, for tables.
  name: Upserve Tables API
  slug: upserve-tables-api
- baseURL: https://api.breadcrumb.com/ws/v2
  baseurl_source: declared
  description: The Tax API from Upserve, for tax.
  name: Upserve Tax API
  slug: upserve-tax-api
- baseURL: https://api.breadcrumb.com/ws/v2
  baseurl_source: declared
  description: The Timesheets API from Upserve, for timesheets.
  name: Upserve Timesheets API
  slug: upserve-timesheets-api
- baseURL: https://api.breadcrumb.com/ws/v2
  baseurl_source: declared
  description: The Trading Day API from Upserve, for trading day.
  name: Upserve Trading Day API
  slug: upserve-trading-day-api
- baseURL: https://api.breadcrumb.com/ws/v2
  baseurl_source: declared
  description: The Zones API from Upserve, for zones.
  name: Upserve Zones API
  slug: upserve-zones-api
- baseURL: https://hq.breadcrumb.com/ws/v2
  baseurl_source: declared
  description: Webhooks are outgoing https requests that Upserve servers can make to a partner's API endpoint.
  name: Upserve Webhooks API
  slug: upserve-webhooks-api
artifact_total: 37
common:
- group: agent
  href: https://artifacts.apis.io/upserve/agentic-access/upserve-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/upserve-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/upserve/rate-limits/upserve-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/upserve-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/upserve/plans/upserve-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/upserve-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/upserve/rules/upserve-rules.yml
  title: ''
  type: Spectral
  url: rules/upserve-rules.yml
- group: design
  href: https://artifacts.apis.io/upserve/json-ld/upserve-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/upserve-context.jsonld
- group: design
  href: https://artifacts.apis.io/upserve/vocabulary/upserve-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/upserve-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/upserve/data-model/upserve-data-model.yml
  title: ''
  type: DataModel
  url: data-model/upserve-data-model.yml
- group: design
  href: https://artifacts.apis.io/upserve/conventions/upserve-conventions.yml
  title: ''
  type: Conventions
  url: conventions/upserve-conventions.yml
- group: start
  href: https://artifacts.apis.io/upserve/sandbox/upserve-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/upserve-sandbox.yml
- group: design
  href: https://artifacts.apis.io/upserve/lifecycle/upserve-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/upserve-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/upserve/errors/upserve-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/upserve-problem-types.yml
- group: design
  href: https://artifacts.apis.io/upserve/conformance/upserve-conformance.yml
  title: ''
  type: Conformance
  url: conformance/upserve-conformance.yml
- group: other
  href: https://artifacts.apis.io/upserve/overlays/upserve-checks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/upserve-checks-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/upserve/llms/upserve-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upserve-llms.txt
- group: agent
  href: https://artifacts.apis.io/upserve/well-known/upserve-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/upserve-well-known.yml
- group: other
  href: https://artifacts.apis.io/upserve/hosts/upserve-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/upserve-hosts.yml
- group: build
  href: https://artifacts.apis.io/upserve/integrations/upserve-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/upserve-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/upserve/vendors/upserve-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/upserve-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.upserve.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/upserve
- group: auth
  href: https://artifacts.apis.io/upserve/authentication/upserve-authentication.yml
  title: ''
  type: Authentication
  url: authentication/upserve-authentication.yml
- group: auth
  href: https://artifacts.apis.io/upserve/security/upserve-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upserve-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.upserve.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.upserve.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.upserve.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.upserve.com/
- group: company
  title: ''
  type: Blog
  url: https://www.upserve.com/resources
- group: build
  title: ''
  type: Integrations
  url: https://www.upserve.com/integrations
- group: operate
  title: ''
  type: Contact
  url: https://www.upserve.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://hq.upserve.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.upserve.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.upserve.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/upserve
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.upserve.com/
created: '2026-12-24'
description: Upserve is a restaurant management platform for independent, full-service restaurants in the U.S. It combines point of sale, tableside mobile POS, payments processing, online ordering, workforce scheduling, inventory and reporting, guest data (Guest Book), and restaurant analytics in one system. It started as Swipely in 2009, bought Breadcrumb POS in 2016, was acquired by Lightspeed in 2020, and was acquired by Skyview Equity in 2026. Its public site lists third-party integrations, but it publishes API reference documentation (POS, Online Ordering and Checks APIs) at api-docs.upserve.com.
image: https://cdn.prod.website-files.com/6a33ec0bfcfa2e07c62c8cbe/6a734ec79a79ee48bc7853eb_Upserve%20icon.png
json_schemas:
- name: AddCheckLevelDiscountRequest
  property_count: 2
  slug: upserve-add-check-level-discount-request
- name: AddItemLevelDiscountRequest
  property_count: 2
  slug: upserve-add-item-level-discount-request
- name: AddPaymentRequest
  property_count: 4
  slug: upserve-add-payment-request
- name: Check
  property_count: 27
  slug: upserve-check
- name: CreateCheckNoteRequest
  property_count: 0
  slug: upserve-create-check-note-request
- name: CreateCheckRequest
  property_count: 7
  slug: upserve-create-check-request
- name: Employee
  property_count: 8
  slug: upserve-employee
- name: Item
  property_count: 12
  slug: upserve-item
- name: Modifier
  property_count: 6
  slug: upserve-modifier
- name: Order
  property_count: 7
  slug: upserve-order
- name: Timesheet
  property_count: 21
  slug: upserve-timesheet
- name: TradingDay
  property_count: 5
  slug: upserve-trading-day
- name: UpdatePaymentRequest
  property_count: 3
  slug: upserve-update-payment-request
jsonld:
- class_count: 53
  name: Upserve Context
  property_count: 126
  slug: upserve-context
layout: provider
modified: '2026-12-24'
name: Upserve
nav: Providers
network: true
overview: 'Upserve publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Cashier Payments API, Categories API, Checks API, and 14 more. Tagged areas include Company, Restaurant, Point-of-Sale, Payments, and Hospitality.


  The Upserve catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Upserve''s developer surface includes sandbox, authentication, pricing, support, engineering blog, documentation, and 28 more developer resources.'
plans:
- name: Upserve Plans Pricing
  plan_count: 3
  slug: upserve-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Upserve Rate Limits
  slug: upserve-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Upserve API Rules
  rule_count: 55
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 10
  slug: upserve-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.37
  coverage:
    artifact_dirs: 26
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.4
    developer_ergonomics: 34.9
    discoverability: 78.6
    operational_transparency: 38.1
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
      total: 17
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Upserve Authentication
  slug: upserve-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Upserve Domain Security
  slug: upserve-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: upserve
tags:
- Company
- Restaurant
- Point-of-Sale
- Payments
- Hospitality
- Restaurant Analytics
- Online Ordering
website: https://www.upserve.com/
---
