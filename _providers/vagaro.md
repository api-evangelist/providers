---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Vagaro Agentic Access
  operation_count: 11
  slug: vagaro-agentic-access
  summary_line: 11 operations · 3 acting
api_count: 1
apis:
- description: Outbound event notifications - HTTP POST requests to a merchant- registered HTTPS endpoint, not a WebSocket - fired whenever Appointments, Customers, Employees, Transactions, Form Responses, or Busine
  name: Vagaro Webhooks
  slug: vagaro-webhooks
- baseURL: https://api.vagaro.com
  baseurl_source: declared
  description: Appointment status, timing, and service-provider details. Endpoints modeled.
  name: Vagaro Appointments API
  slug: vagaro-appointments-api
- baseURL: https://api.vagaro.com
  baseurl_source: declared
  description: Access token issuance for the Enterprise Business API.
  name: Vagaro Authentication API
  slug: vagaro-authentication-api
- baseURL: https://api.vagaro.com
  baseurl_source: declared
  description: Customer contact information and tags. Endpoints modeled.
  name: Vagaro Customers API
  slug: vagaro-customers-api
- baseURL: https://api.vagaro.com
  baseurl_source: declared
  description: Assign/unassign staff across locations and provision calendars. Endpoints modeled.
  name: Vagaro Employee Management API
  slug: vagaro-employee-management-api
- baseURL: https://api.vagaro.com
  baseurl_source: declared
  description: Service provider contact information and reporting relationships. Endpoints modeled.
  name: Vagaro Employees API
  slug: vagaro-employees-api
- baseURL: https://api.vagaro.com
  baseurl_source: declared
  description: Single- and multi-location business details. Endpoints modeled.
  name: Vagaro Locations API
  slug: vagaro-locations-api
artifact_total: 27
collections:
- collection_type: open
  name: Vagaro Enterprise Business API (Partial, Community-Modeled) Appointments API
  slug: open-vagaro-appointments-api
- collection_type: open
  name: Vagaro Enterprise Business API (Partial, Community-Modeled) Appointments Authentication API
  slug: open-vagaro-authentication-api
- collection_type: open
  name: Vagaro Enterprise Business API (Partial, Community-Modeled) Appointments Customers API
  slug: open-vagaro-customers-api
- collection_type: open
  name: Vagaro Enterprise Business API (Partial, Community-Modeled) Appointments Employee Management API
  slug: open-vagaro-employee-management-api
- collection_type: open
  name: Vagaro Enterprise Business API (Partial, Community-Modeled) Appointments Employees API
  slug: open-vagaro-employees-api
- collection_type: open
  name: Vagaro Enterprise Business API (Partial, Community-Modeled) Appointments Locations API
  slug: open-vagaro-locations-api
common:
- group: operate
  href: https://artifacts.apis.io/vagaro/changelog/vagaro-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vagaro-changelog.yml
- group: design
  href: https://artifacts.apis.io/vagaro/rules/vagaro-rules.yml
  title: ''
  type: Spectral
  url: rules/vagaro-rules.yml
- group: design
  href: https://artifacts.apis.io/vagaro/json-ld/vagaro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vagaro-context.jsonld
- group: design
  href: https://artifacts.apis.io/vagaro/vocabulary/vagaro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vagaro-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vagaro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vagaro/data-model/vagaro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vagaro-data-model.yml
- group: design
  href: https://artifacts.apis.io/vagaro/errors/vagaro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vagaro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vagaro/conformance/vagaro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vagaro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vagaro/well-known/vagaro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vagaro-well-known.yml
- group: other
  href: https://artifacts.apis.io/vagaro/hosts/vagaro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vagaro-hosts.yml
- group: other
  href: https://artifacts.apis.io/vagaro/vendors/vagaro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vagaro-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.vagaro.com/pro/trust-center
- group: operate
  title: ''
  type: Support
  url: https://support.vagaro.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vagaro.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.vagaro.com/signup-1?licence=1&promocode=30DAYS
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vagaro.com/pro/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vagaro.com/pro/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.vagaro.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vagaro.com/public/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.vagaro.com/pro/updates
- group: other
  href: https://artifacts.apis.io/vagaro/capabilities/vagaro-capability-edges.yml
  title: Vagaro Business Capability Map
  type: CapabilityMap
  url: capabilities/vagaro-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vagaro/agentic-access/vagaro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vagaro-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vagaro/security/vagaro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vagaro-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vagaro/authentication/vagaro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vagaro-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vagaro
- group: company
  title: ''
  type: Website
  url: https://www.vagaro.com/pro
- group: company
  title: ''
  type: Website
  url: https://www.vagaro.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vagaro.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.vagaro.com/
- group: commercial
  href: https://artifacts.apis.io/vagaro/plans/vagaro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vagaro-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vagaro/rate-limits/vagaro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vagaro-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vagaro/finops/vagaro-finops.yml
  title: ''
  type: FinOps
  url: finops/vagaro-finops.yml
created: '2026-07-03'
description: Vagaro is a cloud platform for salon, spa, and fitness/wellness business management - scheduling, point of sale and payments, marketing, and a consumer booking marketplace (Vagaro.com and the Vagaro app). Vagaro publishes a real developer surface at docs.vagaro.com, a readme.io-hosted "PUBLIC - Enterprise Business API V2" site with a documented OAuth-style Access Token endpoint, five REST capability areas (Employee Management, Locations, Appointments, Customers, Employees), and an outbound Webhooks system covering Appointments, Customers, Employees, Transactions, Form Responses, and Business Locations plus booking- widget interaction events, with fully specified event payloads. Access is gated behind Settings, Developers, APIs & Webhooks inside a Vagaro business account. It requires a paid, non-trial subscription with Credit Card Processing enabled on the computer, tablet, Pay Desk, or PayPro version, a submitted request form, and roughly five to seven business days for approval
  before credentials and full endpoint reference detail become visible.
finops:
- has_sources: true
  method: generated
  name: Vagaro Finops
  primary_unit: ''
  service_category: Vertical SaaS - Salon, Spa, and Fitness Business Management
  slug: vagaro-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vagaro.png
json_schemas:
- name: AccessTokenRequest
  property_count: 3
  slug: vagaro-access-token-request
- name: AccessTokenResponse
  property_count: 4
  slug: vagaro-access-token-response
- name: Appointment
  property_count: 13
  slug: vagaro-appointment
- name: Customer
  property_count: 7
  slug: vagaro-customer
- name: Employee
  property_count: 8
  slug: vagaro-employee
- name: Location
  property_count: 8
  slug: vagaro-location
jsonld:
- class_count: 6
  name: Vagaro Context
  property_count: 34
  slug: vagaro-context
layout: provider
modified: '2026-10-06'
name: Vagaro
nav: Providers
network: true
overview: 'Vagaro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Appointments API, Authentication API, Customers API, and 4 more. Tagged areas include Salon, Spa, Fitness, Wellness, and Scheduling.


  The Vagaro catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vagaro''s developer surface includes changelog, support, signup flow, pricing, getting-started guide, engineering blog, authentication, and 25 more developer resources.'
plans:
- name: Vagaro Plans Pricing
  plan_count: 5
  slug: vagaro-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 4
  name: Vagaro Rate Limits
  slug: vagaro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Vagaro API Rules
  rule_count: 68
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 1
  slug: vagaro-rules
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 15.1
      score: 21.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.07
  coverage:
    artifact_dirs: 31
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 40.7
    developer_ergonomics: 62.1
    discoverability: 58.9
    operational_transparency: 35.7
  previous_composite: 44.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vagaro/vagaro-2026-09-02T165304.png
security:
- kind: authentication
  name: Vagaro Authentication
  slug: vagaro-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Vagaro Domain Security
  slug: vagaro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vagaro
tags:
- Salon
- Spa
- Fitness
- Wellness
- Scheduling
- Booking
- Vertical SaaS
website: https://www.vagaro.com/pro
---
