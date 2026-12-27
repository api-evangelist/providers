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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Wodify Agentic Access
  operation_count: 30
  slug: wodify-agentic-access
  summary_line: 30 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.wodify.com/v1
  baseurl_source: declared
  description: Scheduled classes, waitlists, reservations, and sign-ins.
  name: Wodify Classes API
  slug: wodify-classes-api
- baseURL: https://api.wodify.com/v1
  baseurl_source: declared
  description: Gym clients (members).
  name: Wodify Clients API
  slug: wodify-clients-api
- baseURL: https://api.wodify.com/v1
  baseurl_source: declared
  description: Email, SMS, in-app chat, and tasks.
  name: Wodify Communications API
  slug: wodify-communications-api
- baseURL: https://api.wodify.com/v1
  baseurl_source: declared
  description: Invoices, transactions, discounts, tax rates, and revenue categories.
  name: Wodify Financials API
  slug: wodify-financials-api
- baseURL: https://api.wodify.com/v1
  baseurl_source: declared
  description: Prospective members and their conversion to clients.
  name: Wodify Leads API
  slug: wodify-leads-api
- baseURL: https://api.wodify.com/v1
  baseurl_source: declared
  description: Membership records, templates, holds, and billing configuration.
  name: Wodify Memberships API
  slug: wodify-memberships-api
- baseURL: https://api.wodify.com/v1
  baseurl_source: declared
  description: Training programs offered by the gym.
  name: Wodify Programs API
  slug: wodify-programs-api
- baseURL: https://api.wodify.com/v1
  baseurl_source: declared
  description: Reference data such as locations, employees, programs, and services.
  name: Wodify Reference API
  slug: wodify-reference-api
- baseURL: https://api.wodify.com/v1
  baseurl_source: declared
  description: Appointment services and bookings.
  name: Wodify Services API
  slug: wodify-services-api
- baseURL: https://api.wodify.com/v1
  baseurl_source: declared
  description: Workouts (WODs) and skill progressions.
  name: Wodify Workouts API
  slug: wodify-workouts-api
artifact_total: 28
collections:
- collection_type: open
  name: Wodify Classes API
  slug: open-wodify-classes-api
- collection_type: open
  name: Wodify Classes Clients API
  slug: open-wodify-clients-api
- collection_type: open
  name: Wodify Classes Communications API
  slug: open-wodify-communications-api
- collection_type: open
  name: Wodify Classes Financials API
  slug: open-wodify-financials-api
- collection_type: open
  name: Wodify Classes Leads API
  slug: open-wodify-leads-api
- collection_type: open
  name: Wodify Classes Memberships API
  slug: open-wodify-memberships-api
- collection_type: open
  name: Wodify Classes Programs API
  slug: open-wodify-programs-api
- collection_type: open
  name: Wodify Classes Reference API
  slug: open-wodify-reference-api
- collection_type: open
  name: Wodify Classes Services API
  slug: open-wodify-services-api
- collection_type: open
  name: Wodify Classes Workouts API
  slug: open-wodify-workouts-api
- collection_type: open
  name: Wodify API
  slug: open-wodify
common:
- group: other
  href: https://artifacts.apis.io/wodify/capabilities/wodify-capability-edges.yml
  title: Wodify Business Capability Map
  type: CapabilityMap
  url: capabilities/wodify-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wodify/agentic-access/wodify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wodify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wodify/security/wodify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wodify-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wodify/authentication/wodify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wodify-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wodify
- group: company
  title: ''
  type: Website
  url: https://www.wodify.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wodify.com
- group: commercial
  href: https://artifacts.apis.io/wodify/plans/wodify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wodify-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wodify/rate-limits/wodify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wodify-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wodify/finops/wodify-finops.yml
  title: ''
  type: FinOps
  url: finops/wodify-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.wodify.com/blog
created: '2026-07-12'
description: Wodify is gym, fitness, and CrossFit box management software covering membership management, billing, class scheduling, lead and client CRM, digital waivers, and workout/performance tracking. The Wodify API is a REST interface at https://api.wodify.com/v1, authenticated with an x-api-key header, that lets partners and gym operators manage leads, clients, memberships, classes, programs, services, appointments, workouts, financials, and communications programmatically.
finops:
- has_sources: true
  method: generated
  name: Wodify Finops
  primary_unit: ''
  service_category: Fitness and Gym Management Software
  slug: wodify-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wodify.png
layout: provider
modified: '2026-07-12'
name: Wodify
nav: Providers
network: true
overview: 'Wodify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Classes API, Clients API, Communications API, and 7 more. Tagged areas include Fitness, Gym Management, Membership Management, Fitness Software, and CrossFit.


  The Wodify catalog on APIs.io includes 1 Spectral governance ruleset.


  Wodify''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Wodify Plans Pricing
  plan_count: 5
  slug: wodify-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 2
  name: Wodify Rate Limits
  slug: wodify-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Wodify API Rules
  rule_count: 58
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 4
  slug: wodify-rules
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.7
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
    contract_quality: 58.4
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 29.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wodify/wodify-2026-09-02T170921.png
security:
- kind: authentication
  name: Wodify Authentication
  slug: wodify-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Wodify Domain Security
  slug: wodify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wodify
tags:
- Fitness
- Gym Management
- Membership Management
- Fitness Software
- CrossFit
- Class Scheduling
- Billing
- Wellness
- Software-as-a-Service
website: https://www.wodify.com
---
