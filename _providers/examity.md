---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
  label: Requires approval
  onboarding: approval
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
- description: Register and manage the exams (assessments) that will be proctored - exam name, proctoring type (automated, live, audit), duration, allowed resources, rules, and the launch URL handed back to the LMS.
  name: Examity Exams API
  provenance: modeled
  slug: examity-exams-api
- description: Create, reschedule, and cancel proctoring appointments for a test-taker against a registered exam, and query available proctor slots for live proctoring. Modeled from Examity's partner integration and
  name: Examity Appointments (Scheduling) API
  provenance: modeled
  slug: examity-appointments-api
- description: Launch and track a proctoring session - authenticate the test-taker, start the monitored exam session, and check live session status. Modeled from the LMS launch and monitoring flow; endpoints are not
  name: Examity Sessions API
  provenance: modeled
  slug: examity-sessions-api
- description: Retrieve session outcomes after a proctored exam - completion status, integrity/violation flags, proctor notes, review verdicts, and links to recorded session evidence, so the calling platform can pos
  name: Examity Results & Flags API
  provenance: modeled
  slug: examity-results-flags-api
- description: 'Provision and manage the people involved in proctoring - test-takers, instructors, and administrators - including profile details used for identity verification. In practice most user context arrives '
  name: Examity Users API
  provenance: modeled
  slug: examity-users-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/examity/security/examity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/examity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.examity.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/examity
- group: commercial
  href: https://artifacts.apis.io/examity/plans/examity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/examity-plans-pricing.yml
- group: other
  title: ''
  type: Email
  url: mailto:developers@examity.com
created: '2026-07-05'
description: Examity is an online exam proctoring and test integrity platform used by universities, certification bodies, and enterprises to authenticate test-takers and monitor online assessments. It offers automated (AI/ML) proctoring, live proctoring, audit-based review, and ID verification, and integrates with learning management systems (Canvas, Blackboard, D2L Brightspace, Moodle, Sakai, Schoology, and others). Examity's programmatic surface is a partner/LMS integration - single sign-on via IMS LTI (consumer key plus shared secret) and a partner integration REST API that platform vendors use to register exams, schedule proctoring appointments, launch sessions, and retrieve completion status and integrity flags. Access is gated - there is no public self-service developer portal, and integration keys plus the integration manual are provided on request via developers@examity.com. Because no endpoints are publicly documented, the APIs below are modeled from the known integration model
  rather than a published reference.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/examity.png
layout: provider
modified: '2026-07-05'
name: Examity
nav: Providers
network: true
overview: Examity is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Proctoring, Exam Integrity, Online Assessment, EdTech, and LMS Integration.
plans:
- name: Examity Plans Pricing
  plan_count: 0
  slug: examity-plans-pricing
random_paper: 9
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.34
      facet: regulatory
      mean: 18.4
      score: 2.8
      weight: 0.15
    base: 6.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.91
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Examity Domain Security
  slug: examity-domain-security
  summary_line: DMARC
slug: examity
tags:
- Proctoring
- Exam Integrity
- Online Assessment
- EdTech
- LMS Integration
- Identity Verification
- Test Security
website: https://www.examity.com
---
