---
access_model:
  confidence: low
  gated: private
  gated_source:
  - tag:No Public API
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
- description: 'Modeled capability area for managing the client (patient) roster - demographics, contacts, insurance, and portal enrollment. TherapyNotes surfaces this only in its web application; there is no public '
  name: TherapyNotes Clients API (Modeled)
  provenance: unpublished
  slug: therapynotes-clients-api
- description: Modeled capability area for appointments, recurring schedules, and reminders. TherapyNotes offers native one-way calendar sync to Google Calendar, Microsoft Outlook, and iCloud from within the applica
  name: TherapyNotes Scheduling API (Modeled)
  provenance: unpublished
  slug: therapynotes-scheduling-api
- description: Modeled capability area for interactive clinical note templates - intake, progress notes, treatment plans, and psychiatry documentation. This is PHI-bearing behavioral-health data and is available onl
  name: TherapyNotes Clinical Documentation API (Modeled)
  provenance: unpublished
  slug: therapynotes-clinical-documentation-api
- description: Modeled capability area for medical billing - electronic insurance claims, ERA (electronic remittance advice), superbills, and integrated credit card processing. TherapyNotes runs claims through an in
  name: TherapyNotes Billing and Claims API (Modeled)
  provenance: unpublished
  slug: therapynotes-billing-claims-api
artifact_total: 7
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.therapynotes.com/rss.xml
- group: auth
  href: https://artifacts.apis.io/therapynotes/security/therapynotes-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/therapynotes-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/therapynotes/security/therapynotes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/therapynotes-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/therapynotes-llc
- group: company
  title: ''
  type: Website
  url: https://www.therapynotes.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.therapynotes.com/hc/en-us
- group: commercial
  href: https://artifacts.apis.io/therapynotes/plans/therapynotes-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/therapynotes-plans-pricing.yml
created: '2026-07-10'
description: TherapyNotes is a HIPAA-compliant practice management and electronic health record (EHR) platform built specifically for behavioral health - therapists, psychologists, psychiatrists, social workers, and group practices. It provides interactive note templates and clinical documentation, scheduling with appointment reminders, a client portal, telehealth, electronic insurance claims and ERA, credit card processing, and TherapyFuel AI tooling. As of this writing TherapyNotes does NOT expose a public or partner developer API, webhooks, or documented programmatic interface; access to client, appointment, clinical-note, and billing data is through the browser application and manual exports only. This entry documents TherapyNotes as an API-relevant provider and honestly models the capability areas a behavioral-health EHR API would cover; the API surfaces below are modeled, not published, and no endpoints are fabricated.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/therapynotes.png
layout: provider
modified: '2026-10-06'
name: TherapyNotes
nav: Providers
network: true
overview: 'TherapyNotes publishes no API. The 4 entries listed on the [APIs.io](https://apis.io/) network are product areas recorded for completeness, each marked as not an API. Tagged areas include Behavioral Health, Electronic Health Records, Practice Management, Mental Health, and Medical Billing.


  TherapyNotes'' developer surface includes documentation and 6 more developer resources.'
plans:
- name: TherapyNotes Plans Pricing
  plan_count: 3
  slug: therapynotes-plans-pricing
random_paper: 38
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 12.1
      score: 12.5
      weight: 0.15
    base: 10.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.69
  coverage:
    artifact_dirs: 6
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 9.5
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/therapynotes/therapynotes-2026-09-02T163516.png
security:
- kind: domain-security
  name: TherapyNotes Domain Security
  slug: therapynotes-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: TherapyNotes Vulnerability Disclosure
  slug: therapynotes-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: therapynotes
tags:
- Behavioral Health
- Electronic Health Records
- Practice Management
- Mental Health
- Medical Billing
- HIPAA
website: https://www.therapynotes.com
---
