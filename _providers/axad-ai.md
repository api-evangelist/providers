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
  - scopes
  - rate-limits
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 2
  name: Axad Agentic Access
  operation_count: 48
  slug: axad-ai-agentic-access
  summary_line: 48 operations · 32 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: 'Axad''s remote MCP server over streamable HTTP, signed in with OAuth 2.1 (PKCE S256) and listed in the official MCP Registry as ai.axad/language-tutor. It gives an agent''s own model what a tutor needs:'
  name: Axad MCP Server
  slug: axad-mcp-server
- baseURL: https://api.axad.ai/v1
  baseurl_source: declared
  description: The account, its plan and credit.
  name: Axad Account and billing API
  slug: axad-ai-account-and-billing-api
- baseURL: https://api.axad.ai/v1
  baseurl_source: declared
  description: Flash cards, their memory per skill, and their exercises.
  name: Axad Cards API
  slug: axad-ai-cards-api
- baseURL: https://api.axad.ai/v1
  baseurl_source: declared
  description: The learner's own lessons, texts and exams.
  name: Axad Lessons and materials API
  slug: axad-ai-lessons-and-materials-api
- baseURL: https://api.axad.ai/v1
  baseurl_source: declared
  description: Axad's library of lessons and practice exams.
  name: Axad Library API
  slug: axad-ai-library-api
- baseURL: https://api.axad.ai/v1
  baseurl_source: declared
  description: 'Sign-in for clients: registration, tokens and revocation.'
  name: Axad OAuth API
  slug: axad-ai-oauth-api
- baseURL: https://api.axad.ai/v1
  baseurl_source: declared
  description: 'Practice runs: exercises over the cards of a filter, graded from the answers.'
  name: Axad Practice API
  slug: axad-ai-practice-api
- baseURL: https://api.axad.ai/v1
  baseurl_source: declared
  description: The learner's languages, levels and settings.
  name: Axad Profile API
  slug: axad-ai-profile-api
- baseURL: https://api.axad.ai/v1
  baseurl_source: declared
  description: Step-by-step courses of action and the learner's place in them.
  name: Axad Runbooks API
  slug: axad-ai-runbooks-api
- baseURL: https://api.axad.ai/v1
  baseurl_source: declared
  description: Speech, and the shared library of pictures.
  name: Axad Speech and pictures API
  slug: axad-ai-speech-and-pictures-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/axad-ai/agentic-access/axad-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/axad-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/axad-ai/rate-limits/axad-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/axad-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/axad-ai/plans/axad-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/axad-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/axad-ai/rules/axad-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/axad-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/axad-ai/json-ld/axad-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/axad-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/axad-ai/vocabulary/axad-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/axad-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/axad-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/axad-ai/data-model/axad-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/axad-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/axad-ai/conventions/axad-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/axad-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/axad-ai/errors/axad-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/axad-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/axad-ai/errors/axad-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/axad-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/axad-ai/conformance/axad-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/axad-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/axad-ai/llms/axad-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/axad-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/axad-ai/mcp/axad-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/axad-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/axad-ai/mcp/axad-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/axad-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/axad-ai/well-known/axad-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/axad-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/axad-ai/hosts/axad-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/axad-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/axad-ai/integrations/axad-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/axad-ai-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/axad-ai/scopes/axad-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/axad-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/axad-ai/authentication/axad-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/axad-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/axad-ai/security/axad-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axad-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://axad.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://axad.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://axad.ai/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://axad.ai/plans
- group: start
  title: ''
  type: Login
  url: https://axad.ai/signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://axad.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://axad.ai/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/axad-ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://axad.ai/privacy
created: '2026-12-24'
description: Axad is an AI language tutor for the Mac and for AI agents, made by Aram Alipoor Birgani, with Dutch inburgering and Staatsexamen NT2 exam practice first. Developers reach the learner's lessons, practice exams, flash cards with spaced review, learning paths (runbooks), speech, pictures and account through a remote MCP server at mcp.axad.ai (OAuth 2.1 with PKCE, listed in the official MCP Registry as ai.axad/language-tutor) and the same data over a REST API at api.axad.ai/v1 described by a published OpenAPI 3.1 document. Plugins for Claude and Codex bundle the server with Axad's teaching skills.
image: https://axad.ai/og/home.png
json_schemas:
- name: AccountUsage
  property_count: 10
  slug: axad-ai-account-usage
- name: Catalog
  property_count: 5
  slug: axad-ai-catalog
- name: MaterialNew
  property_count: 7
  slug: axad-ai-material-new
- name: Material
  property_count: 24
  slug: axad-ai-material
- name: MaterialSummary
  property_count: 19
  slug: axad-ai-material-summary
- name: SpokenAnswer
  property_count: 5
  slug: axad-ai-spoken-answer
jsonld:
- class_count: 120
  name: Axad Ai Context
  property_count: 231
  slug: axad-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.axad.ai over streamable HTTP requiring OAuth; 57 tools listed.
  name: Axad
  slug: axad
modified: '2026-12-24'
name: Axad
nav: Providers
network: true
overview: 'Axad publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account and billing API, Cards API, Lessons and materials API, and 7 more. Tagged areas include Company, Language Learning, Education, AI Tutor, and MCP.


  The Axad catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Axad''s developer surface includes authentication, documentation, pricing, and 27 more developer resources.'
plans:
- name: Axad Plans Pricing
  plan_count: 5
  slug: axad-ai-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 6
  name: Axad Rate Limits
  slug: axad-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Axad API Rules
  rule_count: 72
  severity_counts:
    error: 61
    hint: 0
    info: 3
    warn: 8
  slug: axad-ai-rules
scopes:
- name: Axad Scopes
  scope_count: 3
  slug: axad-ai-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.16
      facet: regulatory
      mean: 18.4
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.54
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
    contract_quality: 71.5
    developer_ergonomics: 32.0
    discoverability: 75.0
    operational_transparency: 33.3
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Axad Authentication
  slug: axad-ai-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Axad Domain Security
  slug: axad-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: axad-ai-follow-a-learning-path
  slug: axad-ai-follow-a-learning-path
  url: https://artifacts.apis.io/axad-ai/skills/axad-ai-follow-a-learning-path.md
- name: axad-ai-review-flash-cards
  slug: axad-ai-review-flash-cards
  url: https://artifacts.apis.io/axad-ai/skills/axad-ai-review-flash-cards.md
- name: axad-ai-work-a-lesson
  slug: axad-ai-work-a-lesson
  url: https://artifacts.apis.io/axad-ai/skills/axad-ai-work-a-lesson.md
slug: axad-ai
tags:
- Company
- Language Learning
- Education
- AI Tutor
- MCP
- Flashcards
- Dutch
- Exam Preparation
- OAuth 2.1
website: https://axad.ai/
---
