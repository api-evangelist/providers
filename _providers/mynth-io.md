---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Mynth Agentic Access
  operation_count: 31
  slug: mynth-io-agentic-access
  summary_line: 31 operations · 18 acting
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) exposing Mynth generation, task, destination, webhook and API-key tools to MCP clients, with OAuth sign-in or a scoped API key.
  name: Mynth MCP Server
  slug: mynth-mcp
- baseURL: https://api.mynth.io
  baseurl_source: declared
  description: Who the credential belongs to, and what it has left to spend.
  name: Mynth Account API
  slug: mynth-io-account-api
- baseURL: https://api.mynth.io
  baseurl_source: declared
  description: Keys, their scopes and their spending limits.
  name: Mynth API Keys API
  slug: mynth-io-api-keys-api
- baseURL: https://api.mynth.io
  baseurl_source: declared
  description: Your own storage, so finished media is delivered where it is used.
  name: Mynth Destinations API
  slug: mynth-io-destinations-api
- baseURL: https://api.mynth.io
  baseurl_source: declared
  description: Generate, edit and analyse images. Every call returns a task.
  name: Mynth Image API
  slug: mynth-io-image-api
- baseURL: https://api.mynth.io
  baseurl_source: declared
  description: The catalog behind the `model` field.
  name: Mynth Models API
  slug: mynth-io-models-api
- baseURL: https://api.mynth.io
  baseurl_source: declared
  description: Liveness.
  name: Mynth System API
  slug: mynth-io-system-api
- baseURL: https://api.mynth.io
  baseurl_source: declared
  description: One task per generation request. Poll it for status, or read the result once it lands.
  name: Mynth Tasks API
  slug: mynth-io-tasks-api
- baseURL: https://api.mynth.io
  baseurl_source: declared
  description: Generate video. Every call returns a task.
  name: Mynth Video API
  slug: mynth-io-video-api
- baseURL: https://api.mynth.io
  baseurl_source: declared
  description: Delivery endpoints that receive task events instead of being polled.
  name: Mynth Webhooks API
  slug: mynth-io-webhooks-api
artifact_total: 31
asyncapis:
- description: ''
  name: Mynth Io Webhooks
  slug: mynth-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/mynth-io/agentic-access/mynth-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mynth-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mynth-io/rate-limits/mynth-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mynth-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mynth-io/plans/mynth-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mynth-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mynth-io/rules/mynth-io-rules.yml
  title: ''
  type: Spectral
  url: rules/mynth-io-rules.yml
- group: design
  href: https://artifacts.apis.io/mynth-io/json-ld/mynth-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mynth-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/mynth-io/vocabulary/mynth-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mynth-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mynth-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mynth-io/asyncapi/mynth-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mynth-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mynth-io/data-model/mynth-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mynth-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/mynth-io/cli/mynth-io-cli.yml
  title: ''
  type: CLI
  url: cli/mynth-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/mynth-io/changelog/mynth-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mynth-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/mynth-io/conventions/mynth-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mynth-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/mynth-io/conventions/mynth-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mynth-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mynth-io/security/mynth-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mynth-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mynth-io/scopes/mynth-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mynth-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/mynth-io/lifecycle/mynth-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/mynth-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mynth-io/lifecycle/mynth-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mynth-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mynth-io/errors/mynth-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mynth-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mynth-io/conformance/mynth-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mynth-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mynth-io/llms/mynth-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mynth-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/mynth-io/well-known/mynth-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mynth-io-security.txt
- group: auth
  href: https://artifacts.apis.io/mynth-io/well-known/mynth-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mynth-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/mynth-io/well-known/mynth-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mynth-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mynth-io/hosts/mynth-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mynth-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/mynth-io/integrations/mynth-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mynth-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mynth-io/vendors/mynth-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mynth-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/mynth-io/packages/mynth-io-packages.yml
  title: ''
  type: SDKs
  url: packages/mynth-io-packages.yml
- group: build
  href: https://artifacts.apis.io/mynth-io/packages/mynth-io-packages.yml
  title: ''
  type: Packages
  url: packages/mynth-io-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.mynth.io`
- group: auth
  href: https://artifacts.apis.io/mynth-io/authentication/mynth-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mynth-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mynth-io/security/mynth-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mynth-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mynth-io/security/mynth-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mynth-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mynth.io/
- group: docs
  title: ''
  type: Documentation
  url: https://mynth.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mynth.io/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://mynth.io/docs/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://mynth.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://mynth.io/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mynthio
- group: start
  title: ''
  type: Login
  url: https://mynth.io/api/auth/sign-in?returnPathname=%2F
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mynth.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mynth.io/legal/privacy
- group: other
  title: ''
  type: Playground
  url: https://mynth.io/playground
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://mynth.io/legal/privacy
created: '2026-12-25'
description: 'Mynth is a unified AI media generation API: one request payload for every image and video model it routes to (FLUX, Qwen Image, Seedream, Gemini, Ideogram, Kling and others), returning an asynchronous task you poll or receive by signed webhook. It adds image tools (content rating, alt text, quality review, background removal, upscaling), delivery to your own S3, R2 or Bunny storage, prepaid usage-based pricing, a TypeScript SDK, a CLI, and a remote MCP server for agents.'
image: https://mynth.io/og/index.png
json_schemas:
- name: ImageGenerateRequest
  property_count: 13
  slug: mynth-io-image-generate-request
- name: Image Generate - Result
  property_count: 3
  slug: mynth-io-image-generate-result
- name: ImageReviewResult
  property_count: 4
  slug: mynth-io-image-review-result
- name: Task
  property_count: 0
  slug: mynth-io-task
- name: VideoGenerateRequest
  property_count: 10
  slug: mynth-io-video-generate-request
- name: Video Generate - Result
  property_count: 2
  slug: mynth-io-video-generate-result
jsonld:
- class_count: 17
  name: Mynth Io Context
  property_count: 30
  slug: mynth-io-context
layout: provider
mcp_servers:
- description: Mynth runs a remote MCP server at https://api.mynth.io/mcp over Streamable HTTP, stateless, supporting MCP 2026-07-28 and 2025 clients. OAuth sign-in (account owner, every tool) or a mak_ API key in t
  name: Mynth MCP server
  slug: mynth-mcp-server
modified: '2026-12-25'
name: Mynth
nav: Providers
network: true
overview: 'Mynth publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, API Keys API, Destinations API, and 7 more. Tagged areas include Company, Artificial Intelligence, Image Generation, Video Generation, and Generative Media.


  The Mynth catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Mynth''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 37 more developer resources.'
plans:
- name: Mynth Plans Pricing
  plan_count: 8
  slug: mynth-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: Mynth Rate Limits
  slug: mynth-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Mynth API Rules
  rule_count: 58
  severity_counts:
    error: 46
    hint: 0
    info: 4
    warn: 8
  slug: mynth-io-rules
scopes:
- name: Mynth Scopes
  scope_count: 7
  slug: mynth-io-scopes
  summary_line: 7 scopes
score:
  band: exemplar
  composite: 68.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.14
      facet: regulatory
      mean: 17.9
      score: 38.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.28
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.0
    developer_ergonomics: 79.1
    discoverability: 85.0
    operational_transparency: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 38.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Mynth Authentication
  slug: mynth-io-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: Mynth Domain Security
  slug: mynth-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Mynth Vulnerability Disclosure
  slug: mynth-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: mynth-generate-image
  slug: mynth-io-generate-image
  url: https://artifacts.apis.io/mynth-io/skills/mynth-io-generate-image.md
- name: mynth-generate-video
  slug: mynth-io-generate-video
  url: https://artifacts.apis.io/mynth-io/skills/mynth-io-generate-video.md
- name: mynth-image-tools
  slug: mynth-io-image-tools
  url: https://artifacts.apis.io/mynth-io/skills/mynth-io-image-tools.md
- name: mynth-webhooks-and-destinations
  slug: mynth-io-webhooks-and-destinations
  url: https://artifacts.apis.io/mynth-io/skills/mynth-io-webhooks-and-destinations.md
slug: mynth-io
tags:
- Company
- Artificial Intelligence
- Image Generation
- Video Generation
- Generative Media
- MCP
- Webhook
website: https://mynth.io/
---
