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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-11-28'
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
artifact_total: 29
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
  title: ''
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
- group: auth
  href: https://artifacts.apis.io/tekmetric/scopes/tekmetric-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tekmetric-scopes.yml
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
created: '2026-07-04'
description: Tekmetric is a cloud-based auto repair shop management platform (digital vehicle inspections, estimates, repair orders, inventory, job/technician tracking, and customer communication). Tekmetric operates a partner-gated REST API - access requires requesting credentials at api.tekmetric.com and waiting for Tekmetric's approval (no self-serve signup or public API reference); approved partners authenticate with OAuth 2.0 client credentials against a sandbox or production base URL and read shop, customer, vehicle, repair order, job, employee, appointment, canned job, and inventory data.
finops:
- has_sources: true
  method: generated
  name: Tekmetric Finops
  primary_unit: ''
  service_category: Vertical SaaS - Auto Repair Shop Management
  slug: tekmetric-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tekmetric.png
layout: provider
modified: '2026-10-06'
name: Tekmetric
nav: Providers
network: true
overview: 'Tekmetric publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Appointments API, Canned Jobs API, Customers API, and 6 more. Tagged areas include Automotive, Auto Repair, Shop Management, Fleet Management, and Vertical SaaS.


  The Tekmetric catalog on APIs.io includes 1 Spectral governance ruleset.


  Tekmetric''s developer surface includes engineering blog, pricing, authentication, documentation, and 11 more developer resources.'
plans:
- name: Tekmetric Plans Pricing
  plan_count: 11
  slug: tekmetric-plans-pricing
- name: Tekmetric Price Estimates
  plan_count: 0
  slug: tekmetric-price-estimates
random_paper: 6
rate_limits:
- limit_count: 2
  name: Tekmetric Rate Limits
  slug: tekmetric-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Tekmetric API Rules
  rule_count: 64
  severity_counts:
    error: 62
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
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.56
  coverage:
    artifact_dirs: 18
    catalog_earned: 55.5
    catalog_earned_first_party: 12.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 13.6
    contract_quality: 52.3
    developer_ergonomics: 15.5
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 34.6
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
    score: 20.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
  summary_line: SOC 2, ISO 27001
slug: tekmetric
tags:
- Automotive
- Auto Repair
- Shop Management
- Fleet Management
- Vertical SaaS
website: https://www.tekmetric.com/
---
