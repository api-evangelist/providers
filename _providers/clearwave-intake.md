---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 5
apis:
- description: Self-service patient check-in and registration - kiosk, tablet, and mobile intake that captures demographics, consent forms, and identity, then writes the completed registration back to the practice's
  name: Clearwave Check-In API
  provenance: modeled
  slug: clearwave-check-in-api
- description: Multi-factor insurance eligibility and benefits verification run automatically as part of check-in, returning coverage status, plan details, and patient responsibility. Modeled capability area; access
  name: Clearwave Eligibility API
  provenance: modeled
  slug: clearwave-eligibility-api
- description: Online and self-service appointment scheduling where every booking, cancellation, and reschedule syncs automatically to the practice management system and EHR. Modeled capability area; access is partn
  name: Clearwave Scheduling API
  provenance: modeled
  slug: clearwave-scheduling-api
- description: Bidirectional patient demographic and record synchronization between Clearwave and 50+ EHR/PM systems, keeping patient data consistent across the practice's systems in real time. Modeled capability ar
  name: Clearwave Patients API
  provenance: modeled
  slug: clearwave-patients-api
- description: Point-of-service and self-service patient payment capture tied to eligibility-derived patient responsibility, posting balances and payments back to the practice's revenue-cycle systems. Modeled capabi
  name: Clearwave Payments API
  provenance: modeled
  slug: clearwave-payments-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://www.clearwaveinc.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.clearwaveinc.com/feed/
- group: auth
  href: https://artifacts.apis.io/clearwave-intake/security/clearwave-intake-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearwave-intake-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clearwave-corporation
- group: company
  title: ''
  type: Website
  url: https://www.clearwaveinc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.clearwaveinc.com/integrations/
created: '2026-07-05'
description: Clearwave is a patient revenue-cycle and self-service engagement platform for healthcare practices, covering online scheduling, self-service registration and intake, multi-factor insurance eligibility verification, and patient payments. Rather than publishing an open developer API, Clearwave connects to more than 50 electronic health record (EHR) and practice management (PM) systems - including athenahealth, NextGen, eClinicalWorks, Modernizing Medicine, Veradigm, Nextech, Greenway, and Unlimited Systems - through formal, partner-gated API license and integration agreements. Data such as appointments, patient demographics, eligibility results, and payments flows bidirectionally between Clearwave and the practice's EHR/PM in real time. There is no public, self-service developer portal, OpenAPI definition, or documented public WebSocket API; the API surfaces below are logical capability areas modeled from Clearwave's product documentation, not publicly documented endpoints.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clearwave-intake.png
layout: provider
modified: '2026-10-06'
name: Clearwave
nav: Providers
network: true
overview: 'Clearwave is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Patient Access, Revenue Cycle, Patient Check-In, and Insurance Eligibility.


  Clearwave''s developer surface includes engineering blog, documentation, and 4 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 12.1
      score: 3.6
      weight: 0.15
    base: 8.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.3
  coverage:
    artifact_dirs: 5
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clearwave-intake/clearwave-intake-2026-07-25T205556.png
security:
- kind: domain-security
  name: Clearwave Domain Security
  slug: clearwave-intake-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clearwave-intake
tags:
- Healthcare
- Patient Access
- Revenue Cycle
- Patient Check-In
- Insurance Eligibility
- Scheduling
- Patient Payments
- EHR Integration
- Partner API
website: https://www.clearwaveinc.com/
---
