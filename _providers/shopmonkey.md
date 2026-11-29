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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 50
  human_in_the_loop: 0
  name: Shopmonkey Agentic Access
  operation_count: 101
  slug: shopmonkey-agentic-access
  summary_line: 101 operations · 50 acting
api_count: 1
apis:
- baseURL: https://api.shopmonkey.cloud/v3
  baseurl_source: declared
  description: Schedule, search, confirm, cancel, and update appointments.
  name: Shopmonkey Appointments API
  slug: shopmonkey-appointments-api
- baseURL: https://api.shopmonkey.cloud/v3
  baseurl_source: declared
  description: Create, update, search, and manage customer records, emails, and phone numbers.
  name: Shopmonkey Customers API
  slug: shopmonkey-customers-api
- baseURL: https://api.shopmonkey.cloud/v3
  baseurl_source: declared
  description: Manage Shopmonkey users (employees), roles, and the authenticated user's own profile.
  name: Shopmonkey Employees API
  slug: shopmonkey-employees-api
- baseURL: https://api.shopmonkey.cloud/v3
  baseurl_source: declared
  description: Search the parts catalog, find compatible parts, and manage line-item assignments of parts/tires/labor.
  name: Shopmonkey Inventory & Parts API
  slug: shopmonkey-inventory-parts-api
- baseURL: https://api.shopmonkey.cloud/v3
  baseurl_source: declared
  description: Shared (customer-facing) invoices/PDFs on an order, and manual payment and refund entries.
  name: Shopmonkey Invoices & Payments API
  slug: shopmonkey-invoices-payments-api
- baseURL: https://api.shopmonkey.cloud/v3
  baseurl_source: declared
  description: Manage shop location details for a multi-location company.
  name: Shopmonkey Locations API
  slug: shopmonkey-locations-api
- baseURL: https://api.shopmonkey.cloud/v3
  baseurl_source: declared
  description: Create, update, and look up vehicles, VIN/plate validation, year/make/model data, mileage, and tire-pressure logs.
  name: Shopmonkey Vehicles API
  slug: shopmonkey-vehicles-api
- baseURL: https://api.shopmonkey.cloud/v3
  baseurl_source: declared
  description: Register and manage webhook subscriptions for Shopmonkey events.
  name: Shopmonkey Webhooks API
  slug: shopmonkey-webhooks-api
- baseURL: https://api.shopmonkey.cloud/v3
  baseurl_source: declared
  description: Create and manage repair orders, order line items (services, parts, labor, fees, tires, subcontracts), authorizations, files, and PDFs.
  name: Shopmonkey Work Orders API
  slug: shopmonkey-work-orders-api
artifact_total: 26
collections:
- collection_type: open
  name: Shopmonkey Appointments API
  slug: open-shopmonkey-appointments-api
- collection_type: open
  name: Shopmonkey Appointments Customers API
  slug: open-shopmonkey-customers-api
- collection_type: open
  name: Shopmonkey Appointments Employees API
  slug: open-shopmonkey-employees-api
- collection_type: open
  name: Shopmonkey Appointments Inventory & Parts API
  slug: open-shopmonkey-inventory-parts-api
- collection_type: open
  name: Shopmonkey Appointments Invoices & Payments API
  slug: open-shopmonkey-invoices-payments-api
- collection_type: open
  name: Shopmonkey Appointments Locations API
  slug: open-shopmonkey-locations-api
- collection_type: open
  name: Shopmonkey Appointments Vehicles API
  slug: open-shopmonkey-vehicles-api
- collection_type: open
  name: Shopmonkey Appointments Webhooks API
  slug: open-shopmonkey-webhooks-api
- collection_type: open
  name: Shopmonkey Appointments Work Orders API
  slug: open-shopmonkey-work-orders-api
- collection_type: open
  name: Shopmonkey API
  slug: open-shopmonkey
common:
- group: company
  title: ''
  type: Blog
  url: https://www.shopmonkey.io/blog/
- group: other
  href: https://artifacts.apis.io/shopmonkey/capabilities/shopmonkey-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/shopmonkey-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shopmonkey/agentic-access/shopmonkey-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shopmonkey-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shopmonkey/security/shopmonkey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shopmonkey-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/shopmonkey/authentication/shopmonkey-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shopmonkey-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shopmonkeyus
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shopmonkey
- group: company
  title: ''
  type: Website
  url: https://www.shopmonkey.io/
- group: docs
  title: ''
  type: Documentation
  url: https://shopmonkey.dev/overview
- group: commercial
  href: https://artifacts.apis.io/shopmonkey/plans/shopmonkey-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shopmonkey-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shopmonkey/rate-limits/shopmonkey-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shopmonkey-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shopmonkey/finops/shopmonkey-finops.yml
  title: ''
  type: FinOps
  url: finops/shopmonkey-finops.yml
created: '2026-07-04'
description: Shopmonkey is a cloud-based shop management platform for auto repair, tire, and powersports shops, covering estimates, work orders, customer communication, parts/inventory, scheduling, invoicing, and payments. Shopmonkey publishes a documented public API at developer.shopmonkey.io / shopmonkey.dev (base https://api.shopmonkey.cloud/v3). Despite being commonly assumed to be GraphQL, the confirmed public API is REST/JSON (v3), authenticated with a Bearer API key, covering 50+ resources - Work Orders, Customers, Vehicles, Parts/Inventory, Invoices/Payments, Appointments, Employees (Users), Locations, and Webhooks. No GraphQL endpoint, schema, or query/mutation language is documented anywhere on Shopmonkey's developer site. Enterprise accounts can also run the open-source Enterprise Data Streaming (EDS) server for near-real-time change data capture into a customer-controlled destination.
finops:
- has_sources: true
  method: generated
  name: Shopmonkey Finops
  primary_unit: ''
  service_category: Vertical SaaS - Auto Repair Shop Management
  slug: shopmonkey-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shopmonkey.png
layout: provider
modified: '2026-10-06'
name: Shopmonkey
nav: Providers
network: true
overview: 'Shopmonkey publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Appointments API, Customers API, Employees API, and 6 more. Tagged areas include Auto Repair, Shop Management, Field Service Management, REST, and Not GraphQL.


  The Shopmonkey catalog on APIs.io includes 1 Spectral governance ruleset.


  Shopmonkey''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Shopmonkey Plans Pricing
  plan_count: 4
  slug: shopmonkey-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Shopmonkey Rate Limits
  slug: shopmonkey-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Shopmonkey API Rules
  rule_count: 55
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 4
  slug: shopmonkey-rules
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.18
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 30.4
    developer_ergonomics: 31.0
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 23.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shopmonkey/shopmonkey-2026-09-02T155302.png
security:
- kind: authentication
  name: Shopmonkey Authentication
  slug: shopmonkey-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Shopmonkey Domain Security
  slug: shopmonkey-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shopmonkey
tags:
- Auto Repair
- Shop Management
- Field Service Management
- REST
- Not GraphQL
website: https://www.shopmonkey.io/
---
