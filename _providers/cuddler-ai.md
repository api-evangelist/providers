---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 2
  name: Cuddler Agentic Access
  operation_count: 45
  slug: cuddler-ai-agentic-access
  summary_line: 45 operations · 21 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Consumer Cuddler MCP server connecting Cuddler Video Studio and a user's characters to ChatGPT, Claude, Cursor, Claude Code, Codex and Gemini CLI, spending the same credits as the app. The endpoint an
  name: Cuddler MCP
  slug: cuddler-mcp
- baseURL: https://api.cuddler.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The platform-api API from Cuddler — 36 operation(s) for platform-api.
  name: Cuddler Platform API
  slug: cuddler-ai-platform-api-api
- baseURL: https://api.cuddler.ai
  baseurl_source: declared
  description: The platform-ark API from Cuddler — 2 operation(s) for platform-ark.
  name: Cuddler Platform Ark API
  slug: cuddler-ai-platform-ark-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/cuddler-ai/capabilities/cuddler-ai-capability-edges.yml
  title: Cuddler Business Capability Map
  type: CapabilityMap
  url: capabilities/cuddler-ai-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://api.cuddler.ai/v1/mcp
- group: agent
  href: https://artifacts.apis.io/cuddler-ai/agentic-access/cuddler-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cuddler-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cuddler-ai/rate-limits/cuddler-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cuddler-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cuddler-ai/plans/cuddler-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cuddler-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cuddler-ai/rules/cuddler-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/cuddler-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/cuddler-ai/json-ld/cuddler-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cuddler-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/cuddler-ai/vocabulary/cuddler-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cuddler-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cuddler-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cuddler-ai/data-model/cuddler-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cuddler-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/cuddler-ai/cli/cuddler-ai-cli.yml
  title: ''
  type: CLI
  url: cli/cuddler-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/cuddler-ai/changelog/cuddler-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cuddler-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/cuddler-ai/conventions/cuddler-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cuddler-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/cuddler-ai/conventions/cuddler-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cuddler-ai-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://platform.cuddler.ai/docs/errors
- group: design
  href: https://artifacts.apis.io/cuddler-ai/lifecycle/cuddler-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cuddler-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cuddler-ai/errors/cuddler-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cuddler-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cuddler-ai/conformance/cuddler-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cuddler-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/cuddler-ai/overlays/cuddler-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cuddler-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cuddler-ai/llms/cuddler-ai-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cuddler-ai-site-llms.txt
- group: agent
  href: https://artifacts.apis.io/cuddler-ai/llms/cuddler-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cuddler-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/cuddler-ai/llms/cuddler-ai-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cuddler-ai-api-llms.txt
- group: build
  href: https://artifacts.apis.io/cuddler-ai/mcp/cuddler-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cuddler-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cuddler-ai/well-known/cuddler-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cuddler-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/cuddler-ai/hosts/cuddler-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cuddler-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/cuddler-ai/integrations/cuddler-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cuddler-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cuddler-ai/vendors/cuddler-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cuddler-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/cuddler-ai/packages/cuddler-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/cuddler-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/cuddler-ai/packages/cuddler-ai-packages.yml
  title: ''
  type: Packages
  url: packages/cuddler-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/cuddler-ai/authentication/cuddler-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cuddler-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cuddler-ai/security/cuddler-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cuddler-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cuddler.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.cuddler.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://platform.cuddler.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://cuddler.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://platform.cuddler.ai/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://platform.cuddler.ai/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://platform.cuddler.ai/docs/pricing-and-billing
- group: commercial
  title: ''
  type: Pricing
  url: https://cuddler.ai/membership
- group: operate
  title: ''
  type: ChangeLog
  url: https://platform.cuddler.ai/docs/changelog
- group: operate
  title: ''
  type: ChangeLog
  url: https://cuddler.ai/changelog
- group: start
  title: ''
  type: Console
  url: https://platform.cuddler.ai/console
- group: operate
  title: ''
  type: Support
  url: https://cuddler.ai/support
- group: company
  title: ''
  type: Blog
  url: https://cuddler.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CuddlerAI
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cuddler.ai/terms
- group: commercial
  title: ''
  type: TermsOfService
  url: https://platform.cuddler.ai/legal/api-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cuddler.ai/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://cuddler.ai/llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://platform.cuddler.ai/llms.txt
- group: commercial
  href: https://artifacts.apis.io/cuddler-ai/terms/cuddler-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cuddler-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cuddler-ai/privacy/cuddler-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cuddler-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cuddler-ai/eligibility/cuddler-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cuddler-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cuddler-ai/ai-preferences/cuddler-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cuddler-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cuddler-ai/data-license/cuddler-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cuddler-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cuddlerai/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cuddlerai/cuddler-publish
created: '2026-11-04'
description: 'Cuddler (cuddler.ai, "Living Stories") is an AI interactive storytelling platform: users watch and play AI-made story series and short dramas with branching choices, read serialized webtoons, chat with AI characters, and make their own short films in Cuddler Video Studio, paid for in credits under Cuddler+ membership plans. Cuddler MCP connects Video Studio and a user''s characters to ChatGPT, Claude, Cursor, Claude Code, Codex and Gemini CLI. For developers, the separate Cuddler Platform API (platform.cuddler.ai, base URL https://api.cuddler.ai/v1) puts video, image, speech and music models such as Seedance, Kling, Veo and Seedream behind one organization key, with async jobs, webhooks and per-organization billing in US dollars. Official packages are published on npm and PyPI, plus n8n and ComfyUI integrations.'
image: https://cuddler.ai/icon-512.png
json_schemas:
- name: PlatformArkCreateRequest
  property_count: 14
  slug: cuddler-ai-platform-ark-create-request
- name: PlatformArkCreateResponse
  property_count: 1
  slug: cuddler-ai-platform-ark-create-response
- name: PlatformArkTaskList
  property_count: 2
  slug: cuddler-ai-platform-ark-task-list
- name: PlatformArkTask
  property_count: 12
  slug: cuddler-ai-platform-ark-task
jsonld:
- class_count: 5
  name: Cuddler Ai Context
  property_count: 23
  slug: cuddler-ai-context
layout: provider
mcp_servers:
- description: ''
  name: Cuddler MCP Server
  slug: mcp
- description: ''
  name: Cuddler MCP Server
  slug: mcp-2
modified: '2026-11-04'
name: Cuddler
nav: Providers
network: true
overview: 'Cuddler publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Platform API, Platform Ark API, and 1 more. Tagged areas include Company, Artificial Intelligence, Video Generation, Image Generation, and Interactive Storytelling.


  The Cuddler catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cuddler''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 50 more developer resources.'
plans:
- name: Cuddler Plans Pricing
  plan_count: 2
  slug: cuddler-ai-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 9
  name: Cuddler Rate Limits
  slug: cuddler-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Cuddler API Rules
  rule_count: 50
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 8
  slug: cuddler-ai-rules
score:
  band: strong
  composite: 60.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 17.9
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.72
  coverage:
    artifact_dirs: 38
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 62.7
    developer_ergonomics: 80.8
    discoverability: 75.0
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Cuddler Authentication
  slug: cuddler-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cuddler Domain Security
  slug: cuddler-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 12
skills:
- name: check-balance
  slug: cuddler-ai-check-balance
  url: https://artifacts.apis.io/cuddler-ai/skills/cuddler-ai-check-balance.md
- name: cuddler-ai-check-spend
  slug: cuddler-ai-check-spend
  url: https://artifacts.apis.io/cuddler-ai/skills/cuddler-ai-check-spend.md
- name: cuddler-ai-create-a-video
  slug: cuddler-ai-create-a-video
  url: https://artifacts.apis.io/cuddler-ai/skills/cuddler-ai-create-a-video.md
- name: cuddler-ai-create-an-image
  slug: cuddler-ai-create-an-image
  url: https://artifacts.apis.io/cuddler-ai/skills/cuddler-ai-create-an-image.md
- name: create-image
  slug: cuddler-ai-create-image
  url: https://artifacts.apis.io/cuddler-ai/skills/cuddler-ai-create-image.md
- name: create-music
  slug: cuddler-ai-create-music
  url: https://artifacts.apis.io/cuddler-ai/skills/cuddler-ai-create-music.md
- name: create-speech
  slug: cuddler-ai-create-speech
  url: https://artifacts.apis.io/cuddler-ai/skills/cuddler-ai-create-speech.md
- name: create-video
  slug: cuddler-ai-create-video
  url: https://artifacts.apis.io/cuddler-ai/skills/cuddler-ai-create-video.md
- name: cuddler-ai-generate-music
  slug: cuddler-ai-generate-music
  url: https://artifacts.apis.io/cuddler-ai/skills/cuddler-ai-generate-music.md
- name: cuddler-ai-generate-speech
  slug: cuddler-ai-generate-speech
  url: https://artifacts.apis.io/cuddler-ai/skills/cuddler-ai-generate-speech.md
- name: portrait-authorization
  slug: cuddler-ai-portrait-authorization
  url: https://artifacts.apis.io/cuddler-ai/skills/cuddler-ai-portrait-authorization.md
- name: cuddler-ai-upload-a-reference
  slug: cuddler-ai-upload-a-reference
  url: https://artifacts.apis.io/cuddler-ai/skills/cuddler-ai-upload-a-reference.md
slug: cuddler-ai
tags:
- Company
- Artificial Intelligence
- Video Generation
- Image Generation
- Interactive Storytelling
- Generative Media
- MCP
website: https://cuddler.ai/
---
