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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Nookal Agentic Access
  operation_count: 36
  slug: nookal-agentic-access
  summary_line: 36 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.nookal.com/production/v2
  baseurl_source: declared
  conformant_ops: 4
  description: Appointments, class bookings, availabilities, and the waiting list.
  name: Nookal Appointments API
  slug: nookal-appointments-api
- baseURL: https://api.nookal.com/production/v2
  baseurl_source: declared
  conformant_ops: 5
  description: Clinic reference data - locations, practitioners, and item/type lists.
  name: Nookal Clinic API
  slug: nookal-clinic-api
- baseURL: https://api.nookal.com/production/v2
  baseurl_source: declared
  description: Invoices and their items, payments, credits, discounts, and refunds.
  name: Nookal Invoices API
  slug: nookal-invoices-api
- baseURL: https://api.nookal.com/production/v2
  baseurl_source: declared
  conformant_ops: 4
  description: Patient records, cases, treatment notes, and patient files.
  name: Nookal Patients API
  slug: nookal-patients-api
- baseURL: https://api.nookal.com/production/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Verify that an API key is valid and connected to a Nookal account.
  name: Nookal Verification API
  slug: nookal-verification-api
artifact_total: 18
collections:
- collection_type: open
  name: Nookal Appointments API
  slug: open-nookal-appointments-api
- collection_type: open
  name: Nookal Appointments Clinic API
  slug: open-nookal-clinic-api
- collection_type: open
  name: Nookal Appointments Invoices API
  slug: open-nookal-invoices-api
- collection_type: open
  name: Nookal Appointments Patients API
  slug: open-nookal-patients-api
- collection_type: open
  name: Nookal Appointments Verification API
  slug: open-nookal-verification-api
- collection_type: open
  name: Nookal API
  slug: open-nookal
common:
- group: company
  title: ''
  type: Blog
  url: https://www.nookal.com/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.nookal.com/feed
- group: other
  href: https://artifacts.apis.io/nookal/capabilities/nookal-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/nookal-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nookal/agentic-access/nookal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nookal-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nookal/security/nookal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nookal-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nookal/authentication/nookal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nookal-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.nookal.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.nookal.com/developers
- group: start
  title: ''
  type: SignUp
  url: https://www.nookal.com/signup
- group: commercial
  href: https://artifacts.apis.io/nookal/plans/nookal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nookal-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nookal.com/pricing
- group: operate
  href: https://artifacts.apis.io/nookal/rate-limits/nookal-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nookal-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nookal/finops/nookal-finops.yml
  title: ''
  type: FinOps
  url: finops/nookal-finops.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nookal
- group: operate
  title: ''
  type: Support
  url: https://support.nookal.com
created: '2026-07-12'
description: Nookal is Australian-built practice management software for allied health clinics - physiotherapy, chiropractic, podiatry, psychology, and similar disciplines - covering online bookings, multi-practitioner scheduling, patient and case records, treatment notes, invoicing, bulk billing, and clinic reporting. Nookal exposes a documented REST API at https://api.nookal.com/production/v2/ that lets integrators read and write patients, cases, appointments, class bookings, availabilities, practitioners, locations, treatment notes, files, and invoices. The API is authenticated with an account-issued API key and returns JSON. API access is available on the paid Professional and Enterprise plans.
finops:
- has_sources: true
  method: generated
  name: Nookal Finops
  primary_unit: ''
  service_category: Practice Management Software
  slug: nookal-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nookal.png
layout: provider
modified: '2026-10-06'
name: Nookal
nav: Providers
network: true
overview: 'Nookal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Appointments API, Clinic API, Invoices API, and 2 more. Tagged areas include Practice Management, Healthcare, Allied Health, Appointments, and Scheduling.


  The Nookal catalog on APIs.io includes 1 Spectral governance ruleset.


  Nookal''s developer surface includes engineering blog, authentication, documentation, signup flow, pricing, support, and 9 more developer resources.'
plans:
- name: Nookal Plans Pricing
  plan_count: 3
  slug: nookal-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: Nookal Rate Limits
  slug: nookal-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Nookal API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: nookal-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 12.1
      score: 4.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.12
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 46.8
    developer_ergonomics: 36.9
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 30.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nookal/nookal-2026-08-07T185455.png
security:
- kind: authentication
  name: Nookal Authentication
  slug: nookal-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Nookal Domain Security
  slug: nookal-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: nookal
tags:
- Practice Management
- Healthcare
- Allied Health
- Appointments
- Scheduling
- Patients
- Clinics
- Booking
- Physiotherapy
- Software-as-a-Service
website: https://www.nookal.com
---
