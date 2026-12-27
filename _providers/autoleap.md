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
  band: human-only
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: List, create, update, and fetch-by-RO-number repair orders (the estimate/invoice unit of work in a shop). Supports bulk create/update with a partial-success model, date-range filters on invoice/finali
  name: AutoLeap Repair Orders API
  slug: autoleap-repair-orders-api
- description: Create, list, get, update, and archive shop customer records in bulk. Create and update operations are documented as beta and may still change shape.
  name: AutoLeap Customers API
  slug: autoleap-customers-api
- description: Create, list, get, update, and archive customer vehicle records in bulk, including filtering, searching, and sorting on the list endpoint.
  name: AutoLeap Vehicles API
  slug: autoleap-vehicles-api
- description: Create and bulk-update scheduled appointments, plus a separate appointment-requests flow (create requests, list requests, and check available booking slots) used for customer-facing scheduling integra
  name: AutoLeap Appointments API
  slug: autoleap-appointments-api
- description: Create, list, get, update, and archive items (parts, tires, labor), plus read-only inventory-level and item-pricing lookups for parts and inventory system integrations.
  name: AutoLeap Inventory & Items API
  slug: autoleap-inventory-items-api
- description: Read payments taken against repair orders for reconciliation and financial reporting, plus read purchase orders, supplier accounts-payable terms, and the supplier directory used to resolve supplier ID
  name: AutoLeap Payments & Purchasing API
  slug: autoleap-payments-purchasing-api
- description: Supporting read endpoints for an integration's own account and a shop's operational reference data - partner profile (companies/locations the partner can access), staff/user roster, technician timeshe
  name: AutoLeap Shop Operations API
  slug: autoleap-shop-operations-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/autoleap/llms/autoleap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autoleap-llms.txt
- group: auth
  href: https://artifacts.apis.io/autoleap/well-known/autoleap-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/autoleap-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/autoleap/well-known/autoleap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autoleap-well-known.yml
- group: other
  href: https://artifacts.apis.io/autoleap/hosts/autoleap-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autoleap-hosts.yml
- group: other
  href: https://artifacts.apis.io/autoleap/vendors/autoleap-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autoleap-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://autoleap.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://autoleap.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://autoleap.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://autoleap.com/pricing/
- group: auth
  href: https://artifacts.apis.io/autoleap/security/autoleap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autoleap-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://autoleap.com/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/autoleap
- group: company
  title: ''
  type: Website
  url: https://autoleap.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.myautoleap.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.myautoleap.com/
- group: commercial
  href: https://artifacts.apis.io/autoleap/plans/autoleap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autoleap-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/autoleap/rate-limits/autoleap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/autoleap-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/autoleap/finops/autoleap-finops.yml
  title: ''
  type: FinOps
  url: finops/autoleap-finops.yml
coverage:
  checked: '2026-12-07'
  detail: Developer portal lists API reference pages (e.g., https://developers.myautoleap.com/openapi/appointments) but no OpenAPI or other spec is publicly available.
  evidence:
  - status: 200
    url: https://developers.myautoleap.com/openapi/appointments
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-04'
description: AutoLeap is cloud-based shop management software for independent auto repair shops, covering repair orders, digital vehicle inspections, scheduling, parts ordering, invoicing, and reporting. Standard subscription plans (Essentials, Pro, Elite) are software-only and expose no public API. A separate, gated AutoLeap Partner API exists at developers.myautoleap.com - documented, versioned (v2), token-authenticated REST covering repair orders, customers, vehicles, appointments, inventory, items, payments, purchase orders, suppliers, and partner/company settings - but credentials (Partner ID and Auth Key) are only issued to approved integration partners on request, not to individual shop subscribers.
finops:
- has_sources: true
  method: generated
  name: AutoLeap Finops
  primary_unit: ''
  service_category: Vertical SaaS - Auto Repair Shop Management
  slug: autoleap-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/autoleap.png
layout: provider
modified: '2026-07-04'
name: AutoLeap
nav: Providers
network: true
overview: 'AutoLeap is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Auto Repair, Shop Management, Automotive, Partner API, and Vertical SaaS.


  AutoLeap''s developer surface includes support, pricing, engineering blog, documentation, and 14 more developer resources.'
plans:
- name: AutoLeap Plans Pricing
  plan_count: 5
  slug: autoleap-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 4
  name: AutoLeap Rate Limits
  slug: autoleap-rate-limits
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 24.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.85
  coverage:
    artifact_dirs: 15
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 89.3
    operational_transparency: 16.7
  previous_composite: 23.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/autoleap/autoleap-2026-07-25T201827.png
security:
- kind: domain-security
  name: AutoLeap Domain Security
  slug: autoleap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: autoleap
tags:
- Auto Repair
- Shop Management
- Automotive
- Partner API
- Vertical SaaS
website: https://autoleap.com/
---
