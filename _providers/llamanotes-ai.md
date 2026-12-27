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
api_count: 1
apis:
- description: SkillSend platform API providing access to courses, enrollments, and tutoring services.
  name: SkillSend API
  slug: skillsend-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/llamanotes-ai/llms/llamanotes-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/llamanotes-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/llamanotes-ai/hosts/llamanotes-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/llamanotes-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/llamanotes-ai/vendors/llamanotes-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/llamanotes-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/llamanotes-ai/security/llamanotes-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/llamanotes-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://llamanotes.ai/
- group: start
  title: ''
  type: SignUp
  url: https://llamanotes.ai/sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://llamanotes.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://llamanotes.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://llamanotes.ai/privacy
- group: agent
  title: ''
  type: LLMs
  url: https://llamanotes.ai/llms.txt
coverage:
  checked: '2026-11-17'
  detail: The provider's website offers documentation but no publicly accessible OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://llamanotes.ai
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: CraftCode Inc. operates the SkillSend platform, an online learning service that offers interactive, simulation‑based courses across a wide range of professional and personal development topics. Users can enroll in courses such as Data Analytics, Public Speaking, Leadership Essentials, Microsoft Azure fundamentals, AI Workflows, and language practice. The platform provides micro‑lessons, quizzes, and hands‑on simulations to help learners acquire and demonstrate skills, with support for teams and educators. It emphasizes practical, real‑world application through live simulations and offers a tutoring service for personalized guidance. The service is positioned as a modern e‑learning solution integrating AI‑driven workflows and skill verification.
image: https://app.llamanotes.ai/og-image.png
layout: provider
modified: '2026-11-17'
name: CraftCode Inc.
nav: Providers
network: true
overview: 'CraftCode Inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, E-Learning, Skill Development, Artificial Intelligence, and Online Courses.


  CraftCode Inc.''s developer surface includes signup flow, pricing, and 8 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.61
      facet: regulatory
      mean: 18.4
      score: 1.0
      weight: 0.15
    base: 6.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.82
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 3.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/llamanotes-ai/llamanotes-ai-2026-12-08T225030.png
security:
- kind: domain-security
  name: CraftCode Inc. Domain Security
  slug: llamanotes-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: llamanotes-ai
tags:
- Education
- E-Learning
- Skill Development
- Artificial Intelligence
- Online Courses
website: https://llamanotes.ai/
---
