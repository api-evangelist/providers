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
  type: Website
  url: https://nearpod.com/
- group: company
  title: ''
  type: Blog
  url: https://nearpod.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://nearpod.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://nearpod.com/signup
- group: operate
  title: ''
  type: Support
  url: https://nearpod.zendesk.com/hc/en-us
- group: start
  title: ''
  type: GettingStarted
  url: https://nearpod.com/how-nearpod-works/
- group: start
  title: ''
  type: Login
  url: https://app.nearpod.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nearpod
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nearpod.com
- group: design
  href: https://artifacts.apis.io/nearpod/lifecycle/nearpod-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nearpod-lifecycle.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.renaissance.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nearpod.com/privacy-notice/
- group: agent
  href: https://artifacts.apis.io/nearpod/llms/nearpod-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nearpod-llms.txt
- group: auth
  href: https://artifacts.apis.io/nearpod/security/nearpod-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nearpod-domain-security.yml
- group: other
  href: https://artifacts.apis.io/nearpod/privacy/nearpod-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nearpod-privacy-policy.yml
created: '2026-07-17'
description: Nearpod is an interactive teaching platform for K-12 and higher-education classrooms, part of Renaissance. Teachers build data-driven lessons that combine real-time formative assessment, interactive activities (quizzes, polls, open-ended questions, collaborate boards, and VR field trips), and 22,000+ curriculum-aligned lessons, delivered live (synchronous) or student-paced (asynchronous) with real-time reporting and insights on student performance. Nearpod connects to major LMS and rostering platforms (Google Classroom, Microsoft Teams, Canvas, Schoology, Clever, ClassLink) via LMS/LTI integrations, but publishes no public developer REST API.
image: https://cdn.nearpod.com/1784225086296/img/global/nearpod_renaissance.svg
layout: provider
modified: '2026-07-20'
name: Nearpod
nav: Providers
network: true
overview: 'Nearpod is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, K-12, and Higher Education.


  Nearpod''s developer surface includes engineering blog, pricing, signup flow, support, getting-started guide, and 10 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.97
      facet: regulatory
      mean: 18.4
      score: 11.9
      weight: 0.15
    base: 17.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.99
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 17.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nearpod/nearpod-2026-08-07T184759.png
security:
- kind: domain-security
  name: Nearpod Domain Security
  slug: nearpod-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nearpod
tags:
- Company
- Education
- EdTech
- K-12
- Higher Education
- Interactive Lessons
- Formative Assessment
- LMS
website: https://nearpod.com/
---
