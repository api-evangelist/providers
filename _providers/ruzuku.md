---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 2
apis:
- description: Student lifecycle actions exposed through Ruzuku's Zapier integration - enroll a student in a course, unenroll a student, and find a student by email or ID. Authentication uses an API Key, API Secret,
  name: Ruzuku Students and Enrollments API
  provenance: modeled
  slug: ruzuku-students-enrollments-api
- description: Course-activity event triggers surfaced through Ruzuku's Zapier integration - New Student Enrolled (with pricing and coupon data), Lesson Completed, Course Completed, Quiz Submitted (with score), Assi
  name: Ruzuku Activity Events API
  provenance: modeled
  slug: ruzuku-activity-events-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://www.ruzuku.com/learn/articles
- group: auth
  href: https://artifacts.apis.io/ruzuku/security/ruzuku-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ruzuku-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ruzuku/security/ruzuku-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ruzuku-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ruzuku-inc-
- group: company
  title: ''
  type: Website
  url: https://www.ruzuku.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.ruzuku.com/article/796-how-to-set-up-your-zapier-intergration
- group: commercial
  href: https://artifacts.apis.io/ruzuku/plans/ruzuku-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ruzuku-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/ruzuku/compliance/ruzuku-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ruzuku-compliance.yml
created: '2026-07-05'
description: Ruzuku is a hosted online course platform for coaches, authors, and subject matter experts to create, teach, and sell online courses and learning communities. Ruzuku does not publish a documented public REST API or developer program. Its programmatic surface is exposed exclusively through a Zapier integration - authenticated with an API Key, API Secret, and Site URL generated under Account then Integrations then Configure Zapier - that offers event triggers (enrollments, lesson and course completions, quiz and assignment submissions, comments, cancellations) and a small set of student enroll, unenroll, and lookup actions. The APIs modeled below are honest logical groupings of that Zapier-mediated surface, not endpoints from a public Ruzuku API reference.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ruzuku.png
layout: provider
modified: '2026-10-06'
name: Ruzuku
nav: Providers
network: true
overview: 'Ruzuku is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Online Courses, LMS, Education, Course Platform, and Zapier.


  Ruzuku''s developer surface includes engineering blog, documentation, and 6 more developer resources.'
plans:
- name: Ruzuku Plans Pricing
  plan_count: 3
  slug: ruzuku-plans-pricing
random_paper: 14
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.72
      facet: regulatory
      mean: 18.4
      score: 6.9
      weight: 0.15
    base: 12.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.43
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ruzuku/ruzuku-2026-09-02T154217.png
security:
- kind: domain-security
  name: Ruzuku Domain Security
  slug: ruzuku-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ruzuku Trust Center
  slug: ruzuku-trust-center
  summary_line: PCI DSS, GDPR
slug: ruzuku
tags:
- Online Courses
- LMS
- Education
- Course Platform
- Zapier
- Gated
website: https://www.ruzuku.com
---
