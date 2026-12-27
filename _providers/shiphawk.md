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
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ShipHawk's public REST API. Key-based authentication (X-Api-Key header or api_key query parameter), JSON request and response bodies, POST used for both create and update (no PUT/PATCH). Resources cov
  name: ShipHawk API v4
  slug: shiphawk-api-v4
artifact_total: 6
asyncapis:
- description: ''
  name: Shiphawk Webhooks
  slug: shiphawk-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.shiphawk.com/rss.xml
- group: company
  title: ''
  type: Website
  url: https://shiphawk.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://shiphawk.com/solutions/shipping-api/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shiphawk.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.shiphawk.com/#overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.shiphawk.com/#api-integration
- group: operate
  title: ''
  type: Support
  url: https://shiphawk.atlassian.net/wiki/spaces/HELP
- group: company
  title: ''
  type: Blog
  url: https://blog.shiphawk.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ShipHawk
- group: start
  title: ''
  type: Login
  url: https://login.myshiphawk.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shiphawk.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shiphawk.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://shiphawk.statuspage.io/
- group: design
  href: https://artifacts.apis.io/shiphawk/lifecycle/shiphawk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shiphawk-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/shiphawk/lifecycle/shiphawk-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/shiphawk-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/shiphawk/packages/shiphawk-packages.yml
  title: ''
  type: Packages
  url: packages/shiphawk-packages.yml
- group: build
  href: https://artifacts.apis.io/shiphawk/packages/shiphawk-packages.yml
  title: ''
  type: SDKs
  url: packages/shiphawk-packages.yml
- group: auth
  href: https://artifacts.apis.io/shiphawk/authentication/shiphawk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shiphawk-authentication.yml
- group: design
  href: https://artifacts.apis.io/shiphawk/conventions/shiphawk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shiphawk-conventions.yml
- group: design
  href: https://artifacts.apis.io/shiphawk/errors/shiphawk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shiphawk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shiphawk/data-model/shiphawk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shiphawk-data-model.yml
- group: start
  href: https://artifacts.apis.io/shiphawk/sandbox/shiphawk-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/shiphawk-sandbox.yml
- group: design
  href: https://artifacts.apis.io/shiphawk/asyncapi/shiphawk-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shiphawk-webhooks.yml
- group: design
  href: https://artifacts.apis.io/shiphawk/conformance/shiphawk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shiphawk-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/shiphawk/plans/shiphawk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shiphawk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shiphawk/rate-limits/shiphawk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shiphawk-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/shiphawk/llms/shiphawk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shiphawk-llms.txt
- group: auth
  href: https://artifacts.apis.io/shiphawk/security/shiphawk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shiphawk-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/shiphawk/terms/shiphawk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shiphawk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shiphawk/privacy/shiphawk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shiphawk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shiphawk/eligibility/shiphawk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shiphawk-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/shiphawk/data-license/shiphawk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shiphawk-data-license.yml
created: '2026-08-27'
description: ShipHawk is a Santa Barbara, California shipping and warehouse automation platform for high-volume eCommerce, wholesale and manufacturing shippers. It combines a multi-carrier transportation management system (TMS), a warehouse management system (WMS), packing and rate optimization, and shipping business rules, and it plugs into ERPs including NetSuite, Acumatica, Infor, Microsoft Dynamics 365, Sage and SAP. ShipHawk publishes a public REST API (v4) covering rating, address validation, orders, proposed shipments, shipments, SKUs, handling units, material containers, warehouses, workstations, documents (labels, BOLs, commercial invoices, packing slips), tracking and webhooks, documented in a single Slate reference at docs.shiphawk.com and served from shiphawk.com/api/v4 with a shared sandbox at sandbox.shiphawk.com.
image: https://shiphawk.com/wp-content/uploads/2022/03/ShipHawk-favicon_2.png
layout: provider
modified: '2026-10-06'
name: ShipHawk
nav: Providers
network: true
overview: 'ShipHawk is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Shipping, Logistics, Transportation Management, and Warehouse Management.


  The ShipHawk catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  ShipHawk''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, sandbox, and 25 more developer resources.'
plans:
- name: ShipHawk Plans Pricing
  plan_count: 0
  slug: shiphawk-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: ShipHawk Rate Limits
  slug: shiphawk-rate-limits
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 20.4
      score: 16.0
      weight: 0.15
    base: 37.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.49
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 41.9
    discoverability: 66.1
    operational_transparency: 33.3
  previous_composite: 36.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shiphawk/shiphawk-2026-09-02T155221.png
security:
- kind: authentication
  name: ShipHawk Authentication
  slug: shiphawk-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ShipHawk Domain Security
  slug: shiphawk-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: shiphawk
tags:
- Company
- Shipping
- Logistics
- Transportation Management
- Warehouse Management
- Freight
- Parcel
- Fulfillment
- E-Commerce
- Supply Chain
- Carrier
- Rate Shopping
- Tracking
- Webhook
website: https://shiphawk.com/
---
