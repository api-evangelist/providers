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
    pagination_ratio: paginated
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
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: TutorCruncher Agentic Access
  operation_count: 54
  slug: tutorcruncher-agentic-access
  summary_line: 54 operations · 26 acting
api_count: 1
apis:
- baseURL: https://app.tutorcruncher.com/api
  baseurl_source: declared
  description: Affiliates / agents.
  name: TutorCruncher Agents API
  slug: tutorcruncher-agents-api
- baseURL: https://app.tutorcruncher.com/api
  baseurl_source: declared
  description: Appointments (individual lessons / sessions).
  name: TutorCruncher Appointments API
  slug: tutorcruncher-appointments-api
- baseURL: https://app.tutorcruncher.com/api
  baseurl_source: declared
  description: Paying customers (parents or organizations).
  name: TutorCruncher Clients API
  slug: tutorcruncher-clients-api
- baseURL: https://app.tutorcruncher.com/api
  baseurl_source: declared
  description: Tutors who deliver lessons.
  name: TutorCruncher Contractors API
  slug: tutorcruncher-contractors-api
- baseURL: https://app.tutorcruncher.com/api
  baseurl_source: declared
  description: Client invoices and payment.
  name: TutorCruncher Invoices API
  slug: tutorcruncher-invoices-api
- baseURL: https://app.tutorcruncher.com/api
  baseurl_source: declared
  description: Payment orders, proforma invoices, and ad hoc charges.
  name: TutorCruncher Payments API
  slug: tutorcruncher-payments-api
- baseURL: https://app.tutorcruncher.com/api
  baseurl_source: declared
  description: Students who receive tutoring.
  name: TutorCruncher Recipients API
  slug: tutorcruncher-recipients-api
- baseURL: https://app.tutorcruncher.com/api
  baseurl_source: declared
  description: Reference data - subjects, countries, categories, action types.
  name: TutorCruncher Reference API
  slug: tutorcruncher-reference-api
- baseURL: https://app.tutorcruncher.com/api
  baseurl_source: declared
  description: Services (jobs) tying recipients and contractors together.
  name: TutorCruncher Services API
  slug: tutorcruncher-services-api
- baseURL: https://app.tutorcruncher.com/api
  baseurl_source: declared
  description: Webhook event catalog (action types).
  name: TutorCruncher Webhooks API
  slug: tutorcruncher-webhooks-api
artifact_total: 30
collections:
- collection_type: open
  name: TutorCruncher Agents API
  slug: open-tutorcruncher-agents-api
- collection_type: open
  name: TutorCruncher Agents Appointments API
  slug: open-tutorcruncher-appointments-api
- collection_type: open
  name: TutorCruncher Agents Clients API
  slug: open-tutorcruncher-clients-api
- collection_type: open
  name: TutorCruncher Agents Contractors API
  slug: open-tutorcruncher-contractors-api
- collection_type: open
  name: TutorCruncher Agents Invoices API
  slug: open-tutorcruncher-invoices-api
- collection_type: open
  name: TutorCruncher Agents Payments API
  slug: open-tutorcruncher-payments-api
- collection_type: open
  name: TutorCruncher Agents Recipients API
  slug: open-tutorcruncher-recipients-api
- collection_type: open
  name: TutorCruncher Agents Reference API
  slug: open-tutorcruncher-reference-api
- collection_type: open
  name: TutorCruncher Agents Services API
  slug: open-tutorcruncher-services-api
- collection_type: open
  name: TutorCruncher Agents Webhooks API
  slug: open-tutorcruncher-webhooks-api
- collection_type: open
  name: TutorCruncher API
  slug: open-tutorcruncher
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://tutorcruncher.com/pricing/us
- group: other
  href: https://artifacts.apis.io/tutorcruncher/capabilities/tutorcruncher-capability-edges.yml
  title: TutorCruncher Business Capability Map
  type: CapabilityMap
  url: capabilities/tutorcruncher-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tutorcruncher/agentic-access/tutorcruncher-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tutorcruncher-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tutorcruncher/security/tutorcruncher-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tutorcruncher-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tutorcruncher/security/tutorcruncher-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tutorcruncher-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tutorcruncher/authentication/tutorcruncher-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tutorcruncher-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tutorcruncher
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tutorcruncher
- group: company
  title: ''
  type: Website
  url: https://tutorcruncher.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.tutorcruncher.com/
- group: commercial
  href: https://artifacts.apis.io/tutorcruncher/plans/tutorcruncher-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tutorcruncher-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tutorcruncher/rate-limits/tutorcruncher-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tutorcruncher-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tutorcruncher/finops/tutorcruncher-finops.yml
  title: ''
  type: FinOps
  url: finops/tutorcruncher-finops.yml
created: '2026-07-03'
description: TutorCruncher is tutoring business management software for agencies, companies, and independent tutors - handling clients, students, tutors, lesson scheduling, invoicing, and payments. Its documented REST API (base https://app.tutorcruncher.com/api/, token-authenticated) exposes clients, recipients (students), contractors (tutors), agents, services (jobs), appointments (lessons), invoices, payment orders, proforma invoices, ad hoc charges, and reference data, with HTTP webhooks for event notifications. Its "Socket" product is a JavaScript embed for publishing public tutor and lesson listings on a provider's own website - not a WebSocket API.
finops:
- has_sources: true
  method: generated
  name: TutorCruncher Finops
  primary_unit: ''
  service_category: Business Management Software
  slug: tutorcruncher-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tutorcruncher.png
layout: provider
modified: '2026-07-03'
name: TutorCruncher
nav: Providers
network: true
overview: 'TutorCruncher publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Agents API, Appointments API, Clients API, and 7 more. Tagged areas include Tutoring, Education, Business Management, Scheduling, and Invoicing.


  The TutorCruncher catalog on APIs.io includes 1 Spectral governance ruleset.


  TutorCruncher''s developer surface includes pricing, authentication, documentation, and 10 more developer resources.'
plans:
- name: TutorCruncher Plans Pricing
  plan_count: 8
  slug: tutorcruncher-plans-pricing
- name: TutorCruncher Price Estimates
  plan_count: 0
  slug: tutorcruncher-price-estimates
random_paper: 32
rate_limits:
- limit_count: 3
  name: TutorCruncher Rate Limits
  slug: tutorcruncher-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: TutorCruncher API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: tutorcruncher-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 18.4
      score: 20.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.73
  coverage:
    artifact_dirs: 17
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 52.4
    developer_ergonomics: 12.8
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tutorcruncher/tutorcruncher-2026-09-02T164557.png
security:
- kind: authentication
  name: TutorCruncher Authentication
  slug: tutorcruncher-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: TutorCruncher Domain Security
  slug: tutorcruncher-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: TutorCruncher Vulnerability Disclosure
  slug: tutorcruncher-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tutorcruncher
tags:
- Tutoring
- Education
- Business Management
- Scheduling
- Invoicing
- Payments
- EdTech
website: https://tutorcruncher.com
---
