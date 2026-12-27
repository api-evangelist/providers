---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Quiz.video Agentic Access
  operation_count: 40
  slug: quiz-video-agentic-access
  summary_line: 40 operations · 23 acting
api_count: 1
apis:
- baseURL: https://www.quiz.video
  baseurl_source: declared
  description: The Account API from Quiz.video — 1 operation(s) for account.
  name: Quiz.video Account API
  slug: quiz-video-account-api
- baseURL: https://www.quiz.video
  baseurl_source: declared
  description: The Flashcards API from Quiz.video — 2 operation(s) for flashcards.
  name: Quiz.video Flashcards API
  slug: quiz-video-flashcards-api
- baseURL: https://www.quiz.video
  baseurl_source: declared
  description: The Hooks API from Quiz.video — 1 operation(s) for hooks.
  name: Quiz.video Hooks API
  slug: quiz-video-hooks-api
- baseURL: https://www.quiz.video
  baseurl_source: declared
  description: The Media API from Quiz.video — 8 operation(s) for media.
  name: Quiz.video Media API
  slug: quiz-video-media-api
- baseURL: https://www.quiz.video
  baseurl_source: declared
  description: The Questions API from Quiz.video — 2 operation(s) for questions.
  name: Quiz.video Questions API
  slug: quiz-video-questions-api
- baseURL: https://www.quiz.video
  baseurl_source: declared
  description: The Quizzes API from Quiz.video — 5 operation(s) for quizzes.
  name: Quiz.video Quizzes API
  slug: quiz-video-quizzes-api
- baseURL: https://www.quiz.video
  baseurl_source: declared
  description: The Renders API from Quiz.video — 3 operation(s) for renders.
  name: Quiz.video Renders API
  slug: quiz-video-renders-api
- baseURL: https://www.quiz.video
  baseurl_source: declared
  description: The Status API from Quiz.video — 2 operation(s) for status.
  name: Quiz.video Status API
  slug: quiz-video-status-api
- baseURL: https://www.quiz.video
  baseurl_source: declared
  description: The Templates API from Quiz.video — 3 operation(s) for templates.
  name: Quiz.video Templates API
  slug: quiz-video-templates-api
artifact_total: 27
common:
- group: agent
  href: https://artifacts.apis.io/quiz-video/agentic-access/quiz-video-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quiz-video-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/quiz-video/plans/quiz-video-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quiz-video-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/quiz-video/rules/quiz-video-rules.yml
  title: ''
  type: Spectral
  url: rules/quiz-video-rules.yml
- group: design
  href: https://artifacts.apis.io/quiz-video/json-ld/quiz-video-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/quiz-video-context.jsonld
- group: design
  href: https://artifacts.apis.io/quiz-video/vocabulary/quiz-video-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/quiz-video-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/quiz-video/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/quiz-video/data-model/quiz-video-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quiz-video-data-model.yml
- group: auth
  href: https://artifacts.apis.io/quiz-video/authentication/quiz-video-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quiz-video-authentication.yml
- group: operate
  href: https://artifacts.apis.io/quiz-video/lifecycle/quiz-video-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/quiz-video-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/quiz-video/lifecycle/quiz-video-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/quiz-video-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/quiz-video/errors/quiz-video-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quiz-video-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quiz-video/conformance/quiz-video-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quiz-video-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quiz-video/llms/quiz-video-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quiz-video-llms.txt
- group: agent
  href: https://artifacts.apis.io/quiz-video/mcp/quiz-video-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/quiz-video-mcp.yml
- group: agent
  href: https://artifacts.apis.io/quiz-video/well-known/quiz-video-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quiz-video-well-known.yml
- group: other
  href: https://artifacts.apis.io/quiz-video/hosts/quiz-video-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quiz-video-hosts.yml
- group: other
  href: https://artifacts.apis.io/quiz-video/vendors/quiz-video-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quiz-video-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quiz.video/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quiz.video/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.quiz.video/pricing/
- group: start
  title: ''
  type: Login
  url: https://www.quiz.video/auth/sign-in/
- group: docs
  title: ''
  type: Documentation
  url: https://www.quiz.video/docs/mcp/
- group: docs
  title: ''
  type: APIReference
  url: https://www.quiz.video/developers/
- group: auth
  href: https://artifacts.apis.io/quiz-video/scopes/quiz-video-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/quiz-video-scopes.yml
- group: auth
  href: https://artifacts.apis.io/quiz-video/security/quiz-video-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quiz-video-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quiz.video/
created: '2026-11-22'
description: Quiz.video provides an AI-powered video quiz maker for TikTok, YouTube Shorts, and Reels. Users can generate editable questions, preview AI‑generated voices, select from customizable templates, and export narrated MP4 videos, enabling fast creation of engaging short‑form content.
image: https://www.quiz.video/opengraph-image
json_schemas:
- name: ApiIndex
  property_count: 11
  slug: quiz-video-api-index
- name: CreateQuizRequest
  property_count: 13
  slug: quiz-video-create-quiz-request
- name: GenerateQuizRequest
  property_count: 15
  slug: quiz-video-generate-quiz-request
- name: HookInput
  property_count: 15
  slug: quiz-video-hook-input
- name: Quiz
  property_count: 20
  slug: quiz-video-quiz
- name: UpdateQuizRequest
  property_count: 15
  slug: quiz-video-update-quiz-request
jsonld:
- class_count: 29
  name: Quiz Video Context
  property_count: 129
  slug: quiz-video-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.quiz.video.
  name: Quiz.video MCP Server
  slug: quiz-video-mcp-yml
modified: '2026-11-22'
name: Quiz.video
nav: Providers
network: true
overview: 'Quiz.video publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Flashcards API, Hooks API, and 6 more. Tagged areas include Artificial Intelligence, Video, Quiz, Short-form, and Social Media.


  The Quiz.video catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Quiz.video''s developer surface includes authentication, pricing, documentation, API reference, and 22 more developer resources.'
plans:
- name: Quiz.video Plans Pricing
  plan_count: 3
  slug: quiz-video-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Quiz.video API Rules
  rule_count: 68
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 8
  slug: quiz-video-rules
scopes:
- name: Quiz.video Scopes
  scope_count: 2
  slug: quiz-video-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 50.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.29
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.4
    developer_ergonomics: 29.7
    discoverability: 85.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Quiz.video Authentication
  slug: quiz-video-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Quiz.video Domain Security
  slug: quiz-video-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: quiz-video-create-and-retrieve-quiz
  slug: quiz-video-create-and-retrieve-quiz
  url: https://artifacts.apis.io/quiz-video/skills/quiz-video-create-and-retrieve-quiz.md
- name: quiz-video-manage-hooks
  slug: quiz-video-manage-hooks
  url: https://artifacts.apis.io/quiz-video/skills/quiz-video-manage-hooks.md
- name: quiz-video-manage-questions
  slug: quiz-video-manage-questions
  url: https://artifacts.apis.io/quiz-video/skills/quiz-video-manage-questions.md
- name: quiz-video-upload-quiz-media
  slug: quiz-video-upload-quiz-media
  url: https://artifacts.apis.io/quiz-video/skills/quiz-video-upload-quiz-media.md
slug: quiz-video
tags:
- Artificial Intelligence
- Video
- Quiz
- Short-form
- Social Media
- Company
website: https://quiz.video/
---
