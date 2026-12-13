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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-12'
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
artifact_total: 20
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
- group: company
  title: ''
  type: Blog
  url: https://www.vagaro.com/pro/updates
- group: other
  href: https://artifacts.apis.io/vagaro/capabilities/vagaro-capability-edges.yml
  title: ''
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
- group: docs
  title: ''
  type: Documentation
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
layout: provider
modified: '2026-10-06'
name: Vagaro
nav: Providers
network: true
overview: 'Vagaro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Appointments API, Authentication API, Customers API, and 4 more. Tagged areas include Salon, Spa, Fitness, Wellness, and Scheduling.


  The Vagaro catalog on APIs.io includes 1 Spectral governance ruleset.


  Vagaro''s developer surface includes engineering blog, authentication, documentation, and 8 more developer resources.'
plans:
- name: Vagaro Plans Pricing
  plan_count: 5
  slug: vagaro-plans-pricing
random_paper: 24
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
  band: emerging
  composite: 20.0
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
    base: 22.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.97
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 25.9
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 20.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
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
