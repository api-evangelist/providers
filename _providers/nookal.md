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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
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
artifact_total: 25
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
- group: agent
  href: https://artifacts.apis.io/nookal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://api.nookal.com/developers#
- group: start
  title: ''
  type: Login
  url: https://www.nookal.com/login
- group: design
  href: https://artifacts.apis.io/nookal/rules/nookal-rules.yml
  title: ''
  type: Spectral
  url: rules/nookal-rules.yml
- group: design
  href: https://artifacts.apis.io/nookal/json-ld/nookal-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nookal-context.jsonld
- group: design
  href: https://artifacts.apis.io/nookal/vocabulary/nookal-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nookal-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nookal/data-model/nookal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nookal-data-model.yml
- group: design
  href: https://artifacts.apis.io/nookal/conformance/nookal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nookal-conformance.yml
- group: other
  href: https://artifacts.apis.io/nookal/overlays/nookal-appointments-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nookal-appointments-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nookal/llms/nookal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nookal-llms.txt
- group: agent
  href: https://artifacts.apis.io/nookal/well-known/nookal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nookal-well-known.yml
- group: other
  href: https://artifacts.apis.io/nookal/hosts/nookal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nookal-hosts.yml
- group: build
  href: https://artifacts.apis.io/nookal/integrations/nookal-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/nookal-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nookal/vendors/nookal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nookal-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: http://www.nookal.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nookal.com/
- group: auth
  title: ''
  type: Security
  url: http://www.nookal.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: http://www.nookal.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.nookal.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.nookal.com/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.nookal.com/releases/client-registration-forms
- group: auth
  href: https://artifacts.apis.io/nookal/security/nookal-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nookal-trust-center.yml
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
  title: Nookal Business Capability Map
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
coverage:
  checked: '2026-12-10'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://api.nookal.com/developers
  - status: 200
    url: https://www.nookal.com
  reason: js-rendered-docs
  state: unreadable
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
json_schemas:
- name: AddPatientRequest
  property_count: 7
  slug: nookal-add-patient-request
- name: Envelope
  property_count: 3
  slug: nookal-envelope
jsonld:
- class_count: 3
  name: Nookal Context
  property_count: 18
  slug: nookal-context
layout: provider
modified: '2026-10-06'
name: Nookal
nav: Providers
network: true
overview: 'Nookal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Appointments API, Clinic API, Invoices API, and 2 more. Tagged areas include Practice Management, Healthcare, Allied Health, Appointments, and Scheduling.


  The Nookal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nookal''s developer surface includes getting-started guide, changelog, engineering blog, authentication, documentation, pricing, support, and 29 more developer resources.'
plans:
- name: Nookal Plans Pricing
  plan_count: 3
  slug: nookal-plans-pricing
random_paper: 4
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
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 12.1
      score: 26.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.9
  coverage:
    artifact_dirs: 31
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 35.6
    contract_quality: 12.6
    developer_ergonomics: 49.4
    discoverability: 76.8
    operational_transparency: 45.2
  previous_composite: 39.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Nookal Trust Center
  slug: nookal-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: nookal-add-invoice-with-payment
  slug: nookal-add-invoice-with-payment
  url: https://artifacts.apis.io/nookal/skills/nookal-add-invoice-with-payment.md
- name: nookal-add-patient-and-retrieve
  slug: nookal-add-patient-and-retrieve
  url: https://artifacts.apis.io/nookal/skills/nookal-add-patient-and-retrieve.md
- name: nookal-book-appointment
  slug: nookal-book-appointment
  url: https://artifacts.apis.io/nookal/skills/nookal-book-appointment.md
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
