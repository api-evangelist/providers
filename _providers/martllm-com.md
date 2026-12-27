---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 2
  name: MartLLM Agentic Access
  operation_count: 47
  slug: martllm-com-agentic-access
  summary_line: 47 operations · 24 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.martllm.com
  baseurl_source: declared
  description: 'OpenAI- and Anthropic-compatible gateway API that routes chat, responses, messages, image, video, music, speech and transcription requests to third-party model providers, plus models, balance, files, '
  name: MartLLM API
  slug: martllm-api
- description: Remote Streamable HTTP MCP server exposing balance, model lookup, image, video, music and speech generation, jobs, library, connections, Ads Studio and vault tools with the same API key.
  name: MartLLM MCP Server
  slug: martllm-mcp-server
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/martllm-com/agentic-access/martllm-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/martllm-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/martllm-com/rate-limits/martllm-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/martllm-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/martllm-com/plans/martllm-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/martllm-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/martllm-com/rules/martllm-com-rules.yml
  title: ''
  type: Spectral
  url: rules/martllm-com-rules.yml
- group: design
  href: https://artifacts.apis.io/martllm-com/json-ld/martllm-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/martllm-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/martllm-com/vocabulary/martllm-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/martllm-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/martllm-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/martllm-com/data-model/martllm-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/martllm-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/martllm-com/changelog/martllm-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/martllm-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/martllm-com/conventions/martllm-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/martllm-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/martllm-com/conventions/martllm-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/martllm-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/martllm-com/errors/martllm-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/martllm-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/martllm-com/conformance/martllm-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/martllm-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/martllm-com/llms/martllm-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/martllm-com-llms.txt
- group: build
  href: https://artifacts.apis.io/martllm-com/mcp/martllm-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/martllm-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/martllm-com/mcp/martllm-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/martllm-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/martllm-com/well-known/martllm-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/martllm-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/martllm-com/hosts/martllm-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/martllm-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/martllm-com/vendors/martllm-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/martllm-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://martllm.com/status
- group: auth
  title: ''
  type: Security
  url: https://martllm.com/legal/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://martllm.com/docs/changelog
- group: auth
  href: https://artifacts.apis.io/martllm-com/authentication/martllm-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/martllm-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/martllm-com/security/martllm-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/martllm-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/martllm-com/security/martllm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/martllm-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://martllm.com
- group: docs
  title: ''
  type: Documentation
  url: https://martllm.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://martllm.com/docs/quickstart
- group: start
  title: ''
  type: Login
  url: https://martllm.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://martllm.com/docs/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://martllm.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://martllm.com/terms
- group: operate
  title: ''
  type: Support
  url: https://martllm.com/contact
- group: docs
  title: ''
  type: APIReference
  url: https://martllm.com/openapi.json
created: '2026-12-17'
description: 'MartLLM (formerly UberLLM, uberllm.dev now redirects to martllm.com) is a multi-model API gateway to third-party models: one OpenAI- and Anthropic-compatible API key for text, image, video, music, speech and 3D models. Each request is routed to an available third-party provider serving the requested model and billed at that offer''s price from prepaid credit. It also publishes an MCP server, an agent skill and an llms.txt index for agents.'
image: https://martllm.com/og/home.png?v=1s7lw
json_schemas:
- name: ImageRequest
  property_count: 12
  slug: martllm-com-image-request
- name: MediaJob
  property_count: 21
  slug: martllm-com-media-job
- name: Model
  property_count: 22
  slug: martllm-com-model
- name: MusicRequest
  property_count: 12
  slug: martllm-com-music-request
- name: SpeechRequest
  property_count: 12
  slug: martllm-com-speech-request
- name: VideoRequest
  property_count: 21
  slug: martllm-com-video-request
jsonld:
- class_count: 30
  name: Martllm Com Context
  property_count: 146
  slug: martllm-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.martllm.com requiring an API key; 60 tools listed.
  name: MartLLM MCP Server
  slug: martllm-mcp-server
modified: '2026-12-17'
name: MartLLM
nav: Providers
network: true
overview: 'MartLLM publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company, Artificial Intelligence, LLM, API Gateway, and Generative AI.


  The MartLLM catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MartLLM''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, support, API reference, and 27 more developer resources.'
plans:
- name: MartLLM Plans Pricing
  plan_count: 1
  slug: martllm-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 4
  name: MartLLM Rate Limits
  slug: martllm-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: MartLLM API Rules
  rule_count: 70
  severity_counts:
    error: 59
    hint: 0
    info: 3
    warn: 8
  slug: martllm-com-rules
score:
  band: strong
  composite: 61.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.4
      facet: regulatory
      mean: 17.9
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.84
  coverage:
    artifact_dirs: 23
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 80.7
    developer_ergonomics: 51.2
    discoverability: 75.0
    operational_transparency: 66.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: MartLLM Authentication
  slug: martllm-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: MartLLM Domain Security
  slug: martllm-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: MartLLM Trust Center
  slug: martllm-com-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: martllm
  slug: martllm-com-provider-skill
  url: https://artifacts.apis.io/martllm-com/skills/martllm-com-provider-skill.md
slug: martllm-com
tags:
- Company
- Artificial Intelligence
- LLM
- API Gateway
- Generative AI
- Model Routing
- OpenAI-Compatible
- MCP
website: https://martllm.com
---
