---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Walgreens Agentic Access
  operation_count: 11
  slug: walgreens-agentic-access
  summary_line: 11 operations · 7 acting
api_count: 3
apis:
- description: Enables developers to offer photo printing services at 8,000+ Walgreens and Duane Reade stores for same-day pickup. Supports native JSON API integration with potential revenue share commissions for qu
  name: Walgreens Photo Prints API
  slug: walgreens-photo-prints
- baseURL: https://services.walgreens.com
  baseurl_source: declared
  description: Appointment scheduling and management
  name: Walgreens Appointments API
  slug: walgreens-appointments-api
- baseURL: https://services.walgreens.com
  baseurl_source: declared
  description: Vaccine eligibility checking
  name: Walgreens Eligibility API
  slug: walgreens-eligibility-api
- baseURL: https://services.walgreens.com
  baseurl_source: declared
  description: Patient registration for vaccine appointments
  name: Walgreens Patients API
  slug: walgreens-patients-api
- baseURL: https://services.walgreens.com
  baseurl_source: declared
  description: Prescription refill operations
  name: Walgreens Refills API
  slug: walgreens-refills-api
- baseURL: https://services.walgreens.com
  baseurl_source: declared
  description: Store search and details operations
  name: Walgreens Stores API
  slug: walgreens-stores-api
- baseURL: https://services.walgreens.com
  baseurl_source: declared
  description: Prescription transfer operations
  name: Walgreens Transfers API
  slug: walgreens-transfers-api
artifact_total: 33
collections:
- collection_type: open
  name: Walgreens Prescription Refill Appointments API
  slug: open-walgreens-appointments-api
- collection_type: open
  name: Walgreens Prescription Refill Appointments Eligibility API
  slug: open-walgreens-eligibility-api
- collection_type: open
  name: Walgreens Prescription Refill Appointments Patients API
  slug: open-walgreens-patients-api
- collection_type: open
  name: Walgreens Prescription Refill API
  slug: open-walgreens-prescription-refill
- collection_type: open
  name: Walgreens Prescription Refill Appointments Refills API
  slug: open-walgreens-refills-api
- collection_type: open
  name: Walgreens Store Locator API
  slug: open-walgreens-store-locator
- collection_type: open
  name: Walgreens Prescription Refill Appointments Stores API
  slug: open-walgreens-stores-api
- collection_type: open
  name: Walgreens Prescription Refill Appointments Transfers API
  slug: open-walgreens-transfers-api
- collection_type: open
  name: Walgreens Vaccine Scheduling API
  slug: open-walgreens-vaccine-scheduling
common:
- group: commercial
  href: https://artifacts.apis.io/walgreens/plans/walgreens-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/walgreens-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/walgreens/rate-limits/walgreens-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/walgreens-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/walgreens/finops/walgreens-finops.yml
  title: ''
  type: FinOps
  url: finops/walgreens-finops.yml
- group: other
  href: https://artifacts.apis.io/walgreens/capabilities/walgreens-capability-edges.yml
  title: Walgreens Business Capability Map
  type: CapabilityMap
  url: capabilities/walgreens-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/walgreens/agentic-access/walgreens-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/walgreens-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/walgreens/security/walgreens-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/walgreens-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/walgreens/security/walgreens-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/walgreens-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/walgreens/authentication/walgreens-authentication.yml
  title: ''
  type: Authentication
  url: authentication/walgreens-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Walgreens-LSG
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/walgreens
- group: company
  title: ''
  type: Website
  url: https://www.walgreens.com
- group: start
  title: ''
  type: Portal
  url: https://developer.walgreens.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.walgreens.com/apis
- group: company
  title: ''
  type: Blog
  url: https://developer.walgreens.com/blog
- group: start
  title: ''
  type: Signup
  url: https://developer.walgreens.com/user/register
created: '2025-03-01'
description: Walgreens is one of the largest pharmacy-led health and wellbeing companies in the United States, operating over 8,000 locations nationwide. The Walgreens Developer Program provides APIs enabling third-party applications to integrate pharmacy prescription management, vaccine scheduling, retail shopping, store locations, and product inventory. The APIs support seamless healthcare delivery, prescription refills, immunization appointments, and retail e-commerce integrations for mobile and web applications.
examples:
- key_count: 2
  name: Walgreens Check Vaccine Eligibility Example
  slug: walgreens-check-vaccine-eligibility-example
- key_count: 2
  name: Walgreens Get Vaccine Timeslots Example
  slug: walgreens-get-vaccine-timeslots-example
- key_count: 2
  name: Walgreens Hold Vaccine Appointment Example
  slug: walgreens-hold-vaccine-appointment-example
- key_count: 2
  name: Walgreens Search Stores Example
  slug: walgreens-search-stores-example
finops:
- has_sources: true
  method: generated
  name: Walgreens Finops
  primary_unit: ''
  service_category: Retail / Pharmacy Partner API
  slug: walgreens-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/walgreens.png
json_schemas:
- name: Walgreens Store
  property_count: 17
  slug: walgreens-store
- name: Walgreens Vaccine Appointment
  property_count: 9
  slug: walgreens-vaccine-appointment
json_structures:
- name: Walgreens Store Structure
  property_count: 0
  slug: walgreens-store-structure
jsonld:
- class_count: 40
  name: Walgreens Context
  property_count: 4
  slug: walgreens-context
layout: provider
modified: '2026-05-19'
name: Walgreens
nav: Providers
network: true
overview: 'Walgreens publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Appointments API, Eligibility API, Patients API, and 4 more. Tagged areas include Pharmacy, Healthcare, Retail, Prescriptions, and Vaccines.


  The Walgreens catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Walgreens'' developer surface includes authentication, developer portal, documentation, engineering blog, signup flow, and 10 more developer resources.'
plans:
- name: Walgreens Plans Pricing
  plan_count: 1
  slug: walgreens-plans-pricing
press:
- date: ''
  title: Walgreens Boots Alliance and Microsoft establish strategic ...
  url: https://news.microsoft.com/source/2019/01/15/walgreens-boots-alliance-and-microsoft-establish-strategic-partnership-to-transform-health-care-delivery/
- date: ''
  title: 'Customer Story: Walgreens'
  url: https://www.databricks.com/customers/walgreens
- date: ''
  title: Walgreens, Freenome Team Up, New AI Products from ...
  url: https://www.clinicalresearchnewsonline.com/news/2023/06/29/walgreens-freenome-team-up-new-ai-products-from-objectivehealth-saama-more
- date: ''
  title: Walgreens to use Microsoft's cloud, AI platform
  url: https://www.healthcaredive.com/news/walgreens-to-use-microsofts-cloud-ai-platform/546110/
- date: ''
  title: Walgreens Turns to Digital Transformation | AVI Blog
  url: https://www.avi.com/content-hub/walgreens-turns-to-digital-transformation-to-enhance-the-customer-experience/
random_paper: 8
rate_limits:
- limit_count: 1
  name: Walgreens Rate Limits
  slug: walgreens-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Walgreens — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: walgreens-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Walgreens API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 6
  slug: walgreens-rules
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 12.1
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.3
  coverage:
    artifact_dirs: 22
    catalog_earned: 65.5
    catalog_earned_first_party: 0.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 68.9
    developer_ergonomics: 32.6
    discoverability: 71.4
    operational_transparency: 19.0
  previous_composite: 38.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/walgreens/walgreens-2026-06-20T201206.png
security:
- kind: authentication
  name: Walgreens Authentication
  slug: walgreens-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Walgreens Domain Security
  slug: walgreens-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Walgreens Vulnerability Disclosure
  slug: walgreens-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: walgreens
tags:
- Pharmacy
- Healthcare
- Retail
- Prescriptions
- Vaccines
- Fortune 100
website: https://www.walgreens.com
---
