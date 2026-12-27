---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: tunova-ai Agentic Access
  operation_count: 10
  slug: tunova-ai-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.tunova.ai
  baseurl_source: declared
  description: Create songs (async)
  name: tunova-ai Generation API
  phrasing_intents:
  - id: generateSong
    intent: Generate a song from a prompt
    question: How do I generate a song from a text prompt?
  - id: customGenerate
    intent: Generate a song from lyrics and style tags
    question: Can I generate a song from my own lyrics and genre tags?
  phrasing_ops: 2
  slug: tunova-ai-generation-api
- baseURL: https://api.tunova.ai
  baseurl_source: declared
  description: Poll async jobs
  name: tunova-ai Jobs API
  phrasing_intents:
  - id: getJob
    intent: Check a generation job's status
    question: Has my music generation finished?
  - id: listJobs
    intent: List my recent generations
    question: What generations have I submitted recently?
  phrasing_ops: 2
  slug: tunova-ai-jobs-api
- baseURL: https://api.tunova.ai
  baseurl_source: declared
  description: Lyrics, clips, limits
  name: tunova-ai Utility API
  phrasing_intents:
  - id: generateLyrics
    intent: Generate song lyrics from a prompt
    question: How do I get lyrics written for a song theme?
  - id: listClips
    intent: List my audio clips
    question: Which audio clips have I uploaded?
  - id: getLimits
    intent: Check my account credit and limit
    question: What is my account's credit limit?
  - id: getMe
    intent: Get my token balance (legacy)
    question: Is there a legacy endpoint for my token balance?
  - id: getBalance
    intent: Get my current token balance
    question: How many Tunova tokens do I have left?
  - id: listModels
    intent: List selectable models and costs
    question: Which models can I pass to lyrics generation?
  phrasing_ops: 6
  slug: tunova-ai-utility-api
artifact_total: 19
asyncapis:
- description: ''
  name: Tunova Ai Webhooks
  slug: tunova-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/tunova-ai/capabilities/tunova-ai-capability-edges.yml
  title: tunova-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/tunova-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tunova-ai/agentic-access/tunova-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tunova-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tunova-ai/rate-limits/tunova-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tunova-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/tunova-ai/rules/tunova-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/tunova-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/tunova-ai/json-ld/tunova-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tunova-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/tunova-ai/vocabulary/tunova-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tunova-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tunova-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tunova-ai/asyncapi/tunova-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tunova-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tunova-ai/data-model/tunova-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tunova-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tunova-ai/changelog/tunova-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tunova-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/tunova-ai/conventions/tunova-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tunova-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/tunova-ai/conventions/tunova-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tunova-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://tunova.ai/security
- group: auth
  href: https://artifacts.apis.io/tunova-ai/authentication/tunova-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tunova-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/tunova-ai/lifecycle/tunova-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tunova-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tunova-ai/errors/tunova-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tunova-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tunova-ai/conformance/tunova-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tunova-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tunova-ai/llms/tunova-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tunova-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/tunova-ai/mcp/tunova-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tunova-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tunova-ai/mcp/tunova-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tunova-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tunova-ai/well-known/tunova-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tunova-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/tunova-ai/hosts/tunova-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tunova-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/tunova-ai/vendors/tunova-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tunova-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/tunova-ai/packages/tunova-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/tunova-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/tunova-ai/packages/tunova-ai-packages.yml
  title: ''
  type: Packages
  url: packages/tunova-ai-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://tunova.ai/status
- group: auth
  title: ''
  type: Security
  url: https://tunova.ai/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://tunova.ai/changelog
- group: auth
  href: https://artifacts.apis.io/tunova-ai/security/tunova-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tunova-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tunova-ai/security/tunova-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tunova-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tunova.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.tunova.ai
- group: docs
  title: ''
  type: Documentation
  url: https://api.tunova.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.tunova.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://tunova.ai/quickstart
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tunova.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tunova.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/erliona
- group: commercial
  href: https://artifacts.apis.io/tunova-ai/terms/tunova-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tunova-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tunova-ai/privacy/tunova-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tunova-ai-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/tunova-ai/data-license/tunova-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tunova-ai-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://tunova.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://tunova.ai/.well-known/skills/index.json
created: '2026-10-31'
description: Tunova provides a prepaid, token‑based REST and MCP API that enables developers to generate music using Suno's v5.5 models. It offers asynchronous job handling, HMAC‑signed webhooks, token pricing plans, and a quick‑start guide, positioning itself as an independent, fully managed service that abstracts Suno's API complexities.
image: https://tunova.ai/icon.svg
json_schemas:
- name: Balance
  property_count: 13
  slug: tunova-ai-balance
- name: Clip
  property_count: 8
  slug: tunova-ai-clip
- name: CustomGenerateRequest
  property_count: 7
  slug: tunova-ai-custom-generate-request
- name: GenerateRequest
  property_count: 5
  slug: tunova-ai-generate-request
- name: Job
  property_count: 10
  slug: tunova-ai-job
jsonld:
- class_count: 7
  name: Tunova Ai Context
  property_count: 39
  slug: tunova-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.tunova.ai requiring an API key.
  name: tunova-ai MCP Server
  slug: tunova-ai-mcp-yml
modified: '2026-10-31'
name: tunova-ai
nav: Providers
network: true
overview: 'tunova-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Generation API, Jobs API, and Utility API. Tagged areas include Artificial Intelligence, Music, Audio, Suno, and TokenizedAPI.


  The tunova-ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  tunova-ai''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, and 38 more developer resources.'
plans:
- name: tunova-ai Plans Pricing
  plan_count: 0
  slug: tunova-ai-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: tunova-ai Rate Limits
  slug: tunova-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: tunova-ai API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: tunova-ai-rules
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.12
  coverage:
    artifact_dirs: 37
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 35.6
    contract_quality: 74.4
    developer_ergonomics: 57.4
    discoverability: 85.0
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tunova-ai/tunova-ai-2026-11-03T145241.png
security:
- kind: authentication
  name: tunova-ai Authentication
  slug: tunova-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: tunova-ai Domain Security
  slug: tunova-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: tunova-ai Trust Center
  slug: tunova-ai-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: tunova-ai-generation-skill
  slug: tunova-ai-generation-skill
  url: https://artifacts.apis.io/tunova-ai/skills/tunova-ai-generation-skill.md
slug: tunova-ai
tags:
- Artificial Intelligence
- Music
- Audio
- Suno
- TokenizedAPI
- REST
- MCP
website: https://tunova.ai/
---
