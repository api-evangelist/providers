---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://business.teachwithkoala.com
  baseurl_source: declared
  description: The Koala Enterprise API lets a tutoring organization manage its teachers (add, update, enable or disable seats, teaching-time reports and session history), schedule and delete lessons that return tea
  name: Koala Enterprise API
  slug: koala-enterprise-api
artifact_total: 16
asyncapis:
- description: ''
  name: Teachwithkoala Com Webhooks
  slug: teachwithkoala-com-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/teachwithkoala-com/authentication/teachwithkoala-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/teachwithkoala-com-authentication.yml
- group: build
  href: https://artifacts.apis.io/teachwithkoala-com/integrations/teachwithkoala-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/teachwithkoala-com-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/teachwithkoala-com/rate-limits/teachwithkoala-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/teachwithkoala-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/teachwithkoala-com/plans/teachwithkoala-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teachwithkoala-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/teachwithkoala-com/rules/teachwithkoala-com-rules.yml
  title: ''
  type: Spectral
  url: rules/teachwithkoala-com-rules.yml
- group: design
  href: https://artifacts.apis.io/teachwithkoala-com/json-ld/teachwithkoala-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/teachwithkoala-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/teachwithkoala-com/vocabulary/teachwithkoala-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/teachwithkoala-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/teachwithkoala-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/teachwithkoala-com/asyncapi/teachwithkoala-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/teachwithkoala-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/teachwithkoala-com/data-model/teachwithkoala-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/teachwithkoala-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/teachwithkoala-com/conventions/teachwithkoala-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/teachwithkoala-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/teachwithkoala-com/lifecycle/teachwithkoala-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/teachwithkoala-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/teachwithkoala-com/errors/teachwithkoala-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/teachwithkoala-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/teachwithkoala-com/conformance/teachwithkoala-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/teachwithkoala-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/teachwithkoala-com/well-known/teachwithkoala-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/teachwithkoala-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/teachwithkoala-com/hosts/teachwithkoala-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/teachwithkoala-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/teachwithkoala-com/vendors/teachwithkoala-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/teachwithkoala-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/teachwithkoala-com/security/teachwithkoala-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teachwithkoala-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.teachwithkoala.com
- group: docs
  title: ''
  type: APIReference
  url: https://business.teachwithkoala.com/docs/api
- group: docs
  title: ''
  type: Documentation
  url: https://business.teachwithkoala.com/docs/api
- group: company
  title: ''
  type: Blog
  url: https://www.teachwithkoala.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.teachwithkoala.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.teachwithkoala.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.teachwithkoala.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: mailto:support@teachwithkoala.com
- group: operate
  title: ''
  type: Roadmap
  url: https://teachwithkoala.canny.io/feature-request
- group: start
  title: ''
  type: Login
  url: https://classroom.teachwithkoala.com
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/StudiosEinstein
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/18917720/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UChy4_KSf0B83uxMAFtp1T6Q?view_as=subscriber
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.teachwithkoala.com/privacy-policy
created: '2026-12-24'
description: Koala (Teach with Koala, operated by Einstein Studios and backed by Y Combinator) is an online classroom built for tutors and tutoring businesses, offering a live whiteboard classroom, games and playground activities, a marketplace of educational activities made by creators, and a white-label Koala for Business offering. Its Koala Enterprise API lets tutoring companies manage teachers, schedule lessons, distribute classroom join links, and pull attendance, teaching time and lesson recordings from their own systems, with webhooks for recording-ready events.
image: https://www.teachwithkoala.com/img/home/koala_thumb_image.png
json_schemas:
- name: GetV1LessonsResponse
  property_count: 10
  slug: teachwithkoala-com-get-v1-lessons-response
- name: GetV1LessonsSessionsResponse
  property_count: 4
  slug: teachwithkoala-com-get-v1-lessons-sessions-response
- name: GetV1TeachersResponse
  property_count: 12
  slug: teachwithkoala-com-get-v1-teachers-response
- name: PatchV1TeachersTeacheridRequest
  property_count: 4
  slug: teachwithkoala-com-patch-v1-teachers-teacherid-request
- name: PostV1LessonsRequest
  property_count: 4
  slug: teachwithkoala-com-post-v1-lessons-request
- name: PostV1LessonsResponse
  property_count: 5
  slug: teachwithkoala-com-post-v1-lessons-response
jsonld:
- class_count: 15
  name: Teachwithkoala Com Context
  property_count: 34
  slug: teachwithkoala-com-context
layout: provider
modified: '2026-12-24'
name: Koala
nav: Providers
network: true
overview: 'Koala is listed with 1 API on the [APIs.io](https://apis.io/) network: Enterprise API. Tagged areas include Company, Education, Online Tutoring, Virtual Classroom, and Whiteboard.


  The Koala catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Koala''s developer surface includes authentication, API reference, documentation, engineering blog, pricing, support, YouTube channel, and 25 more developer resources.'
plans:
- name: Koala Plans Pricing
  plan_count: 4
  slug: teachwithkoala-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 6
  name: Koala Rate Limits
  slug: teachwithkoala-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Koala API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: teachwithkoala-com-rules
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.77
      facet: regulatory
      mean: 18.4
      score: 23.5
      weight: 0.15
    base: 42.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.49
  coverage:
    artifact_dirs: 24
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 36.6
    discoverability: 66.1
    operational_transparency: 40.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Koala Authentication
  slug: teachwithkoala-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Koala Domain Security
  slug: teachwithkoala-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: teachwithkoala-com-manage-teachers
  slug: teachwithkoala-com-manage-teachers
  url: https://artifacts.apis.io/teachwithkoala-com/skills/teachwithkoala-com-manage-teachers.md
- name: teachwithkoala-com-schedule-and-retrieve-lessons
  slug: teachwithkoala-com-schedule-and-retrieve-lessons
  url: https://artifacts.apis.io/teachwithkoala-com/skills/teachwithkoala-com-schedule-and-retrieve-lessons.md
slug: teachwithkoala-com
tags:
- Company
- Education
- Online Tutoring
- Virtual Classroom
- Whiteboard
- Video Recording
- White Label
- Webhook
website: https://www.teachwithkoala.com
---
