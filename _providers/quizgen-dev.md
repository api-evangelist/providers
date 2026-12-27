---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: QuizGen Agentic Access
  operation_count: 14
  slug: quizgen-dev-agentic-access
  summary_line: 14 operations · 7 acting
api_count: 1
apis:
- baseURL: https://quizgen.dev/api/v1
  baseurl_source: declared
  description: Key check and plan headroom.
  name: QuizGen Account API
  slug: quizgen-dev-account-api
- baseURL: https://quizgen.dev/api/v1
  baseurl_source: declared
  description: Email a quiz and track per-recipient progress.
  name: QuizGen Delivery API
  slug: quizgen-dev-delivery-api
- baseURL: https://quizgen.dev/api/v1
  baseurl_source: declared
  description: Create, read, replace, and manage quizzes.
  name: QuizGen Quizzes API
  slug: quizgen-dev-quizzes-api
- baseURL: https://quizgen.dev/api/v1
  baseurl_source: declared
  description: Read the answers your quizzes collect.
  name: QuizGen Responses API
  slug: quizgen-dev-responses-api
- baseURL: https://quizgen.dev/api/v1
  baseurl_source: declared
  description: Get POSTed on every completed response.
  name: QuizGen Webhooks API
  slug: quizgen-dev-webhooks-api
artifact_total: 21
asyncapis:
- description: ''
  name: Quizgen Dev Webhooks
  slug: quizgen-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/quizgen-dev/capabilities/quizgen-dev-capability-edges.yml
  title: QuizGen Business Capability Map
  type: CapabilityMap
  url: capabilities/quizgen-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/quizgen-dev/agentic-access/quizgen-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quizgen-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/quizgen-dev/plans/quizgen-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quizgen-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/quizgen-dev/rules/quizgen-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/quizgen-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/quizgen-dev/json-ld/quizgen-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/quizgen-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/quizgen-dev/vocabulary/quizgen-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/quizgen-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/quizgen-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/quizgen-dev/asyncapi/quizgen-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/quizgen-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/quizgen-dev/data-model/quizgen-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quizgen-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/quizgen-dev/conventions/quizgen-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/quizgen-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/quizgen-dev/conventions/quizgen-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quizgen-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/quizgen-dev/authentication/quizgen-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quizgen-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/quizgen-dev/errors/quizgen-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quizgen-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quizgen-dev/conformance/quizgen-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quizgen-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quizgen-dev/llms/quizgen-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quizgen-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/quizgen-dev/mcp/quizgen-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/quizgen-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/quizgen-dev/well-known/quizgen-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quizgen-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/quizgen-dev/hosts/quizgen-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quizgen-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/quizgen-dev/vendors/quizgen-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quizgen-dev-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://quizgen.dev/login
- group: start
  title: ''
  type: GettingStarted
  url: https://quizgen.dev/mcp
- group: auth
  href: https://artifacts.apis.io/quizgen-dev/security/quizgen-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quizgen-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quizgen.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://quizgen.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://quizgen.dev/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://quizgen.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quizgen.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quizgen.dev/privacy
- group: company
  title: ''
  type: Blog
  url: https://quizgen.dev/blog
- group: operate
  title: ''
  type: Contact
  url: https://quizgen.dev/contact
created: '2026-11-22'
description: QuizGen is a headless quiz and form platform that lets users describe a quiz or form in natural language, which an AI (ChatGPT or Claude) then builds into a hosted, shareable link. It offers a documented REST API, remote MCP server, webhooks, exports, scoring, outcomes, and payment-enabled questions. The service is free with no answer limits, targeting developers and agents who want AI‑assisted workflow integration.
image: https://quizgen.dev/brand/og-image-1200x630.png
json_schemas:
- name: Account
  property_count: 4
  slug: quizgen-dev-account
- name: CreatedQuiz
  property_count: 9
  slug: quizgen-dev-created-quiz
- name: QuizDefinition
  property_count: 10
  slug: quizgen-dev-quiz-definition
- name: QuizDetail
  property_count: 7
  slug: quizgen-dev-quiz-detail
- name: QuizListItem
  property_count: 9
  slug: quizgen-dev-quiz-list-item
- name: QuizResponse
  property_count: 13
  slug: quizgen-dev-quiz-response
jsonld:
- class_count: 8
  name: Quizgen Dev Context
  property_count: 39
  slug: quizgen-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at quizgen.dev.
  name: QuizGen MCP Server
  slug: quizgen-dev-mcp-yml
modified: '2026-11-22'
name: QuizGen
nav: Providers
network: true
overview: 'QuizGen publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Delivery API, Quizzes API, and 2 more. Tagged areas include AI quiz generator, Form Builder, Lead Qualification, event signups, and Payment Forms.


  The QuizGen catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  QuizGen''s developer surface includes authentication, getting-started guide, documentation, API reference, pricing, engineering blog, and 24 more developer resources.'
plans:
- name: QuizGen Plans Pricing
  plan_count: 3
  slug: quizgen-dev-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: QuizGen API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: quizgen-dev-rules
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.73
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.7
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: QuizGen Authentication
  slug: quizgen-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: QuizGen Domain Security
  slug: quizgen-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: quizgen-dev-deliver-quiz
  slug: quizgen-dev-deliver-quiz
  url: https://artifacts.apis.io/quizgen-dev/skills/quizgen-dev-deliver-quiz.md
- name: quizgen-dev-quiz-lifecycle
  slug: quizgen-dev-quiz-lifecycle
  url: https://artifacts.apis.io/quizgen-dev/skills/quizgen-dev-quiz-lifecycle.md
slug: quizgen-dev
tags:
- AI quiz generator
- Form Builder
- Lead Qualification
- event signups
- Payment Forms
- Customer Feedback
website: https://quizgen.dev/
---
