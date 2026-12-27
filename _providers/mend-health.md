---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Logical grouping for creating and managing appointments, provider availability, patient self-scheduling, rescheduling, and automated appointment reminders. Mend documents these capabilities in its cus
  name: Mend Appointments and Scheduling API
  provenance: modeled
  slug: mend-health-appointments-api
- description: 'Logical grouping for creating and syncing patient records, demographics, and contact details between Mend and an external EHR or practice-management system. Mend performs this synchronization through '
  name: Mend Patients API
  provenance: modeled
  slug: mend-health-patients-api
- description: Logical grouping for initializing secure video telemedicine sessions and the virtual waiting room. The real-time media itself runs over WebRTC via Vonage TokBox and OpenTok relay servers, while api.me
  name: Mend Video Visits API
  provenance: modeled
  slug: mend-health-video-visits-api
- description: Logical grouping for assigning digital intake forms, consents, and assessments to patients and returning their completed responses to the practice. Mend describes these digital forms as a core patient
  name: Mend Digital Forms and Intake API
  provenance: modeled
  slug: mend-health-forms-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://mend.com/blog
- group: auth
  href: https://artifacts.apis.io/mend-health/security/mend-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mend-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mend.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mendfamily
- group: docs
  title: ''
  type: Documentation
  url: https://bestservice.mendfamily.com/hc/en-us/sections/360007371714-API-Documentation
- group: commercial
  href: https://artifacts.apis.io/mend-health/plans/mend-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mend-health-plans-pricing.yml
created: '2026-07-10'
description: Mend is a HIPAA-compliant telehealth and patient engagement platform for mental and behavioral healthcare organizations, powering appointment scheduling, automated reminders, secure video visits, digital intake forms and consents, patient messaging, payments, and AI no-show prediction. Mend integrates with EHR and practice-management systems through a combination of HL7, SFTP, and an API served from api.mendfamily.com. That API exists and is used by Mend's own portal for session initialization and signaling, but its reference documentation is delivered through a login-gated customer knowledge base rather than a public developer portal, so Mend's programmatic surface is best characterized as partner- and customer-gated rather than openly self-serve.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mend-health.png
layout: provider
modified: '2026-10-06'
name: Mend
nav: Providers
network: true
overview: 'Mend is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Telehealth, Patient Engagement, Behavioral Health, Scheduling, and Video Visits.


  Mend''s developer surface includes engineering blog, documentation, and 4 more developer resources.'
plans:
- name: Mend Plans Pricing
  plan_count: 2
  slug: mend-health-plans-pricing
random_paper: 15
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 11.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.36
  coverage:
    artifact_dirs: 6
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 78.6
    operational_transparency: 0.0
  previous_composite: 9.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mend-health/mend-health-2026-08-07T172512.png
security:
- kind: domain-security
  name: Mend Domain Security
  slug: mend-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mend-health
tags:
- Telehealth
- Patient Engagement
- Behavioral Health
- Scheduling
- Video Visits
- Digital Forms
- HIPAA
- Healthcare
website: https://mend.com
---
