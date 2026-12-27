---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    auth_clarity: served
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Tekmetric Agentic Access
  operation_count: 17
  slug: tekmetric-agentic-access
  summary_line: 17 operations · 1 acting
api_count: 1
apis:
- baseURL: https://shop.tekmetric.com/api/v1
  baseurl_source: declared
  description: Scheduled shop appointments.
  name: Tekmetric Appointments API
  slug: tekmetric-appointments-api
- baseURL: https://shop.tekmetric.com/api/v1
  baseurl_source: declared
  description: Pre-built menu services bundling standard labor and parts.
  name: Tekmetric Canned Jobs API
  slug: tekmetric-canned-jobs-api
- baseURL: https://shop.tekmetric.com/api/v1
  baseurl_source: declared
  description: Shop customers and their contact information.
  name: Tekmetric Customers API
  slug: tekmetric-customers-api
- baseURL: https://shop.tekmetric.com/api/v1
  baseurl_source: declared
  description: Shop technicians and staff.
  name: Tekmetric Employees API
  slug: tekmetric-employees-api
- baseURL: https://shop.tekmetric.com/api/v1
  baseurl_source: declared
  description: Parts and tire inventory.
  name: Tekmetric Inventory API
  slug: tekmetric-inventory-api
- baseURL: https://shop.tekmetric.com/api/v1
  baseurl_source: declared
  description: Individual services (labor and parts) within a repair order.
  name: Tekmetric Jobs API
  slug: tekmetric-jobs-api
- baseURL: https://shop.tekmetric.com/api/v1
  baseurl_source: declared
  description: Estimates and invoices tracking a vehicle's work.
  name: Tekmetric Repair Orders API
  slug: tekmetric-repair-orders-api
- baseURL: https://shop.tekmetric.com/api/v1
  baseurl_source: declared
  description: Shop locations, hours, labor rates, and settings.
  name: Tekmetric Shops API
  slug: tekmetric-shops-api
- baseURL: https://shop.tekmetric.com/api/v1
  baseurl_source: declared
  description: Customer vehicles serviced by the shop.
  name: Tekmetric Vehicles API
  slug: tekmetric-vehicles-api
artifact_total: 48
collections:
- collection_type: open
  name: Tekmetric Appointments API
  slug: open-tekmetric-appointments-api
- collection_type: open
  name: Tekmetric Appointments Canned Jobs API
  slug: open-tekmetric-canned-jobs-api
- collection_type: open
  name: Tekmetric Appointments Customers API
  slug: open-tekmetric-customers-api
- collection_type: open
  name: Tekmetric Appointments Employees API
  slug: open-tekmetric-employees-api
- collection_type: open
  name: Tekmetric Appointments Inventory API
  slug: open-tekmetric-inventory-api
- collection_type: open
  name: Tekmetric Appointments Jobs API
  slug: open-tekmetric-jobs-api
- collection_type: open
  name: Tekmetric Appointments Repair Orders API
  slug: open-tekmetric-repair-orders-api
- collection_type: open
  name: Tekmetric Appointments Shops API
  slug: open-tekmetric-shops-api
- collection_type: open
  name: Tekmetric Appointments Vehicles API
  slug: open-tekmetric-vehicles-api
- collection_type: open
  name: Tekmetric API
  slug: open-tekmetric
common:
- group: operate
  href: https://artifacts.apis.io/tekmetric/changelog/tekmetric-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tekmetric-changelog.yml
- group: design
  href: https://artifacts.apis.io/tekmetric/rules/tekmetric-rules.yml
  title: ''
  type: Spectral
  url: rules/tekmetric-rules.yml
- group: design
  href: https://artifacts.apis.io/tekmetric/json-ld/tekmetric-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tekmetric-context.jsonld
- group: design
  href: https://artifacts.apis.io/tekmetric/vocabulary/tekmetric-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tekmetric-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tekmetric/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tekmetric/data-model/tekmetric-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tekmetric-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.tekmetric.com/
- group: design
  href: https://artifacts.apis.io/tekmetric/errors/tekmetric-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tekmetric-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tekmetric/conformance/tekmetric-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tekmetric-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tekmetric/llms/tekmetric-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tekmetric-llms.txt
- group: agent
  href: https://artifacts.apis.io/tekmetric/well-known/tekmetric-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tekmetric-well-known.yml
- group: other
  href: https://artifacts.apis.io/tekmetric/hosts/tekmetric-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tekmetric-hosts.yml
- group: other
  href: https://artifacts.apis.io/tekmetric/vendors/tekmetric-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tekmetric-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tekmetric.com/legal/terms-of-service-website
- group: operate
  title: ''
  type: Support
  url: https://www.tekmetric.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tekmetric.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tekmetric.com/legal/privacy-policy-website
- group: company
  title: ''
  type: Newsroom
  url: https://www.tekmetric.com/press
- group: other
  title: ''
  type: Leadership
  url: https://www.tekmetric.com/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.tekmetric.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tekmetric.com/pricing
- group: other
  href: https://artifacts.apis.io/tekmetric/capabilities/tekmetric-capability-edges.yml
  title: Tekmetric Business Capability Map
  type: CapabilityMap
  url: capabilities/tekmetric-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tekmetric/agentic-access/tekmetric-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tekmetric-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tekmetric/security/tekmetric-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tekmetric-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tekmetric/security/tekmetric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tekmetric-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tekmetric/authentication/tekmetric-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tekmetric-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tekmetric
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tekmetric
- group: company
  title: ''
  type: Website
  url: https://www.tekmetric.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.tekmetric.com
- group: commercial
  href: https://artifacts.apis.io/tekmetric/plans/tekmetric-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tekmetric-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tekmetric/rate-limits/tekmetric-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tekmetric-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tekmetric/finops/tekmetric-finops.yml
  title: ''
  type: FinOps
  url: finops/tekmetric-finops.yml
coverage:
  checked: '2026-12-11'
  detail: No official OpenAPI spec is published; existing specs are unofficial community versions.
  evidence:
  - status: 200
    url: https://shop.tekmetric.com/api/v1
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-04'
description: Tekmetric provides a comprehensive, cloud‑based auto repair shop management platform designed to streamline shop operations of all sizes. The solution includes digital vehicle inspections, detailed estimates, repair order management, parts and tire inventory tracking, job and technician scheduling, and robust customer communication tools. While the core product is delivered as a SaaS offering, access to its data is controlled through a partner‑gated REST API. Prospective partners must request credentials via the Tekmetric portal, after which approved developers receive OAuth 2.0 client‑credentials tokens to securely query shop, customer, vehicle, repair order, job, employee, appointment, canned‑job, and inventory information. This API enables integration with third‑party services and custom workflows while maintaining strict access controls.
finops:
- has_sources: true
  method: generated
  name: Tekmetric Finops
  primary_unit: ''
  service_category: Vertical SaaS - Auto Repair Shop Management
  slug: tekmetric-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tekmetric.png
json_schemas:
- name: AppointmentPage
  property_count: 8
  slug: tekmetric-appointment-page
- name: Appointment
  property_count: 7
  slug: tekmetric-appointment
- name: CannedJobPage
  property_count: 8
  slug: tekmetric-canned-job-page
- name: CustomerPage
  property_count: 8
  slug: tekmetric-customer-page
- name: Customer
  property_count: 9
  slug: tekmetric-customer
- name: EmployeePage
  property_count: 8
  slug: tekmetric-employee-page
- name: Employee
  property_count: 5
  slug: tekmetric-employee
- name: InventoryPartPage
  property_count: 8
  slug: tekmetric-inventory-part-page
- name: JobPage
  property_count: 8
  slug: tekmetric-job-page
- name: Job
  property_count: 9
  slug: tekmetric-job
- name: RepairOrderPage
  property_count: 8
  slug: tekmetric-repair-order-page
- name: RepairOrder
  property_count: 10
  slug: tekmetric-repair-order
- name: Shop
  property_count: 5
  slug: tekmetric-shop
- name: TokenResponse
  property_count: 4
  slug: tekmetric-token-response
- name: VehiclePage
  property_count: 8
  slug: tekmetric-vehicle-page
- name: Vehicle
  property_count: 8
  slug: tekmetric-vehicle
jsonld:
- class_count: 13
  name: Tekmetric Context
  property_count: 60
  slug: tekmetric-context
layout: provider
modified: '2026-10-06'
name: Tekmetric
nav: Providers
network: true
overview: 'Tekmetric publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Appointments API, Canned Jobs API, Customers API, and 6 more. Tagged areas include Automotive, Auto Repair, Shop Management, Fleet Management, and Vertical SaaS.


  The Tekmetric catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tekmetric''s developer surface includes changelog, support, engineering blog, pricing, authentication, documentation, and 27 more developer resources.'
plans:
- name: Tekmetric Plans Pricing
  plan_count: 11
  slug: tekmetric-plans-pricing
- name: Tekmetric Price Estimates
  plan_count: 0
  slug: tekmetric-price-estimates
random_paper: 8
rate_limits:
- limit_count: 2
  name: Tekmetric Rate Limits
  slug: tekmetric-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Tekmetric API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: tekmetric-rules
scopes:
- name: Tekmetric Scopes
  scope_count: 0
  slug: tekmetric-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.38
  coverage:
    artifact_dirs: 32
    catalog_earned: 76.8
    catalog_earned_first_party: 12.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 67.1
    developer_ergonomics: 26.0
    discoverability: 76.8
    operational_transparency: 38.1
  previous_composite: 52.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tekmetric/tekmetric-2026-09-02T162726.png
security:
- kind: authentication
  name: Tekmetric Authentication
  slug: tekmetric-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Tekmetric Domain Security
  slug: tekmetric-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tekmetric Trust Center
  slug: tekmetric-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
skill_count: 2
skills:
- name: tekmetric-fetch-shop-details
  slug: tekmetric-fetch-shop-details
  url: https://artifacts.apis.io/tekmetric/skills/tekmetric-fetch-shop-details.md
- name: list-appointments
  slug: tekmetric-list-appointments
  url: https://artifacts.apis.io/tekmetric/skills/tekmetric-list-appointments.md
slug: tekmetric
tags:
- Automotive
- Auto Repair
- Shop Management
- Fleet Management
- Vertical SaaS
website: https://www.tekmetric.com/
---
