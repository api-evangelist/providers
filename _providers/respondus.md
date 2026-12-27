---
access_model:
  confidence: low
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
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://web.respondus.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://web.respondus.com/news/feed/
- group: auth
  href: https://artifacts.apis.io/respondus/security/respondus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/respondus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://web.respondus.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/respondus
- group: operate
  title: ''
  type: Support
  url: https://support.respondus.com/hc/en-us
- group: company
  title: ''
  type: Partners
  url: https://web.respondus.com/partners/lms/
- group: build
  title: ''
  type: SDK
  url: https://web.respondus.com/partners/technology/sdk-licensing/
- group: commercial
  title: ''
  type: Plans
  url: https://web.respondus.com/he/lockdownbrowser/pricing/
created: '2026-07-05'
description: Respondus builds assessment-integrity tools for online exams - most notably LockDown Browser, a custom browser that locks down the testing environment, and Respondus Monitor, an automated webcam-based online proctoring service that adds AI-assisted review on top of LockDown Browser. Over 2,000 institutions across 50+ countries use Respondus to deliver hundreds of millions of online exams a year. Respondus does not publish a self-service public developer API. Its products reach learning platforms through LMS integration rather than an open REST surface - native plugins/building blocks plus the IMS Global LTI (Learning Tools Interoperability) standard for Blackboard, Brightspace, Canvas, Moodle, Sakai, and Schoology, and a privately-licensed LockDown Browser SDK for third-party assessment platforms that must be arranged through Respondus sales. No public OpenAPI, developer keys, or documented endpoints are offered.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/respondus.png
layout: provider
modified: '2026-10-06'
name: Respondus
nav: Providers
network: true
overview: 'Respondus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Assessment, Proctoring, Online Exams, LockDown Browser, and Respondus Monitor.


  Respondus'' developer surface includes engineering blog, support, SDKs, and 6 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 18.4
      score: 3.3
      weight: 0.15
    base: 8.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.08
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/respondus/respondus-2026-09-02T153554.png
security:
- kind: domain-security
  name: Respondus Domain Security
  slug: respondus-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: respondus
tags:
- Assessment
- Proctoring
- Online Exams
- LockDown Browser
- Respondus Monitor
- EdTech
- LTI
- LMS Integration
- Exam Integrity
website: https://web.respondus.com
---
