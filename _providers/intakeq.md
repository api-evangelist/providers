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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: IntakeQ Agentic Access
  operation_count: 30
  slug: intakeq-agentic-access
  summary_line: 30 operations · 11 acting
api_count: 1
apis:
- baseURL: https://intakeq.com/api/v1
  baseurl_source: declared
  description: Appointments, booking settings, and cancellation.
  name: IntakeQ Appointments API
  slug: intakeq-appointments-api
- baseURL: https://intakeq.com/api/v1
  baseurl_source: declared
  description: Clients (patients), tags, and diagnoses.
  name: IntakeQ Clients API
  slug: intakeq-clients-api
- baseURL: https://intakeq.com/api/v1
  baseurl_source: declared
  description: Client file attachments and folders.
  name: IntakeQ Files API
  slug: intakeq-files-api
- baseURL: https://intakeq.com/api/v1
  baseurl_source: declared
  description: Intake questionnaires, consent forms, templates, and practitioners.
  name: IntakeQ Intake Forms API
  slug: intakeq-intake-forms-api
- baseURL: https://intakeq.com/api/v1
  baseurl_source: declared
  description: Invoice query and retrieval.
  name: IntakeQ Invoices API
  slug: intakeq-invoices-api
- baseURL: https://intakeq.com/api/v1
  baseurl_source: declared
  description: Treatment / clinical notes and PDF export.
  name: IntakeQ Treatment Notes API
  slug: intakeq-treatment-notes-api
artifact_total: 20
collections:
- collection_type: open
  name: IntakeQ Appointments API
  slug: open-intakeq-appointments-api
- collection_type: open
  name: IntakeQ Appointments Clients API
  slug: open-intakeq-clients-api
- collection_type: open
  name: IntakeQ Appointments Files API
  slug: open-intakeq-files-api
- collection_type: open
  name: IntakeQ Appointments Intake Forms API
  slug: open-intakeq-intake-forms-api
- collection_type: open
  name: IntakeQ Appointments Invoices API
  slug: open-intakeq-invoices-api
- collection_type: open
  name: IntakeQ Appointments Treatment Notes API
  slug: open-intakeq-treatment-notes-api
- collection_type: open
  name: IntakeQ API
  slug: open-intakeq
common:
- group: company
  title: ''
  type: Blog
  url: https://forms.intakeq.com/blog
- group: other
  href: https://artifacts.apis.io/intakeq/capabilities/intakeq-capability-edges.yml
  title: IntakeQ Business Capability Map
  type: CapabilityMap
  url: capabilities/intakeq-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/intakeq/agentic-access/intakeq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/intakeq-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/intakeq/security/intakeq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intakeq-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/intakeq/authentication/intakeq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/intakeq-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/intakeq
- group: company
  title: ''
  type: Website
  url: https://intakeq.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.intakeq.com/category/560-api
- group: commercial
  href: https://artifacts.apis.io/intakeq/plans/intakeq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intakeq-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/intakeq/rate-limits/intakeq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/intakeq-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/intakeq/finops/intakeq-finops.yml
  title: ''
  type: FinOps
  url: finops/intakeq-finops.yml
created: '2026-07-05'
description: IntakeQ is a HIPAA-compliant practice management platform for health and wellness practitioners - therapists, chiropractors, counselors, dietitians, and other small practices. It provides secure electronic intake forms, e-signatures, and document sharing, and through its PracticeQ tier adds appointment scheduling, a booking widget, a secure client portal, payments and invoicing, treatment notes, telehealth, and insurance billing. IntakeQ publishes a documented REST API under https://intakeq.com/api/v1 authenticated with an X-Auth-Key header, covering clients, appointments, intake questionnaires, treatment notes, invoices, and file attachments, plus webhooks for intake completion, note locking, and invoice events.
finops:
- has_sources: true
  method: generated
  name: IntakeQ Finops
  primary_unit: ''
  service_category: Practice Management Software
  slug: intakeq-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/intakeq.png
layout: provider
modified: '2026-10-06'
name: IntakeQ
nav: Providers
network: true
overview: 'IntakeQ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Appointments API, Clients API, Files API, and 3 more. Tagged areas include Practice Management, Intake Forms, Scheduling, Health and Wellness, and Electronic Health Records.


  The IntakeQ catalog on APIs.io includes 1 Spectral governance ruleset.


  IntakeQ''s developer surface includes engineering blog, authentication, documentation, and 8 more developer resources.'
plans:
- name: IntakeQ Plans Pricing
  plan_count: 4
  slug: intakeq-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 4
  name: IntakeQ Rate Limits
  slug: intakeq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: IntakeQ API Rules
  rule_count: 60
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 2
  slug: intakeq-rules
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 12.1
      score: 6.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.82
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 50.7
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 27.8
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
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/intakeq/intakeq-2026-07-25T222634.png
security:
- kind: authentication
  name: IntakeQ Authentication
  slug: intakeq-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: IntakeQ Domain Security
  slug: intakeq-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: intakeq
tags:
- Practice Management
- Intake Forms
- Scheduling
- Health and Wellness
- Electronic Health Records
- Telehealth
- HIPAA
website: https://intakeq.com
---
