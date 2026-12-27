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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: NodeHelix Agentic Access
  operation_count: 8
  slug: nodehelix-io-agentic-access
  summary_line: 8 operations · 5 acting
api_count: 1
apis:
- description: Hosted Streamable HTTP MCP server for managing Budget and Premium VPS, firewall rules, snapshots, SSH keys, custom images, AI Gateway keys and inference, IDR wallet top-ups and support tickets, author
  name: NodeHelix Cloud & AI MCP Server
  slug: nodehelix-mcp-server
- baseURL: https://nodehelix.io/api/v1
  baseurl_source: declared
  description: Text and multimodal chat completions.
  name: NodeHelix Chat API
  slug: nodehelix-io-chat-api
- baseURL: https://nodehelix.io/api/v1
  baseurl_source: declared
  description: Image generation.
  name: NodeHelix Images API
  slug: nodehelix-io-images-api
- baseURL: https://nodehelix.io/api/v1
  baseurl_source: declared
  description: Model discovery.
  name: NodeHelix Models API
  slug: nodehelix-io-models-api
- baseURL: https://nodehelix.io/api/v1
  baseurl_source: declared
  description: Asynchronous video generation.
  name: NodeHelix Videos API
  slug: nodehelix-io-videos-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/nodehelix-io/agentic-access/nodehelix-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nodehelix-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nodehelix-io/rate-limits/nodehelix-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nodehelix-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nodehelix-io/plans/nodehelix-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nodehelix-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nodehelix-io/rules/nodehelix-io-rules.yml
  title: ''
  type: Spectral
  url: rules/nodehelix-io-rules.yml
- group: design
  href: https://artifacts.apis.io/nodehelix-io/json-ld/nodehelix-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nodehelix-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/nodehelix-io/vocabulary/nodehelix-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nodehelix-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nodehelix-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nodehelix-io/data-model/nodehelix-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nodehelix-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/nodehelix-io/changelog/nodehelix-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nodehelix-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/nodehelix-io/conventions/nodehelix-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nodehelix-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/nodehelix-io/conventions/nodehelix-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nodehelix-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nodehelix-io/scopes/nodehelix-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nodehelix-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/nodehelix-io/lifecycle/nodehelix-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nodehelix-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nodehelix-io/errors/nodehelix-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/nodehelix-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/nodehelix-io/errors/nodehelix-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nodehelix-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nodehelix-io/conformance/nodehelix-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nodehelix-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nodehelix-io/llms/nodehelix-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nodehelix-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/nodehelix-io/well-known/nodehelix-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nodehelix-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/nodehelix-io/hosts/nodehelix-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nodehelix-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/nodehelix-io/integrations/nodehelix-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nodehelix-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/nodehelix-io/packages/nodehelix-io-packages.yml
  title: ''
  type: SDKs
  url: packages/nodehelix-io-packages.yml
- group: build
  href: https://artifacts.apis.io/nodehelix-io/packages/nodehelix-io-packages.yml
  title: ''
  type: Packages
  url: packages/nodehelix-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/nodehelix-io/authentication/nodehelix-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nodehelix-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nodehelix-io/security/nodehelix-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nodehelix-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nodehelix.io/
- group: docs
  title: ''
  type: Documentation
  url: https://nodehelix.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://nodehelix.io/docs/chat
- group: start
  title: ''
  type: GettingStarted
  url: https://nodehelix.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://nodehelix.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://nodehelix.io/changelog
- group: start
  title: ''
  type: SignUp
  url: https://nodehelix.io/register
- group: start
  title: ''
  type: Login
  url: https://nodehelix.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nodehelix.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nodehelix.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://nodehelix.io/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MetatechID
- group: company
  title: ''
  type: About
  url: https://nodehelix.io/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://nodehelix.io/privacy
created: '2026-12-25'
description: NodeHelix is an Indonesian developer cloud and AI inference provider built by Metatech in Jakarta. One prepaid Rupiah wallet, topped up by card, QRIS or Indonesian bank transfer, pays for Budget VPS, Premium VPS and an OpenAI-compatible AI Gateway serving open-weight DeepSeek, GLM and Seed text models, Seedream images and Seedance video under Zero Data Retention. It also runs a hosted Streamable HTTP MCP server with OAuth sign-in and scoped agent tokens with Rupiah spend caps.
image: https://nodehelix.io/og-nodehelix.png
json_schemas:
- name: AnthropicMessagesRequest
  property_count: 13
  slug: nodehelix-io-anthropic-messages-request
- name: AnthropicMessagesResponse
  property_count: 9
  slug: nodehelix-io-anthropic-messages-response
- name: ChatCompletionRequest
  property_count: 28
  slug: nodehelix-io-chat-completion-request
- name: ImageGenerationRequest
  property_count: 9
  slug: nodehelix-io-image-generation-request
- name: VideoGenerationRequest
  property_count: 14
  slug: nodehelix-io-video-generation-request
- name: VideoJob
  property_count: 8
  slug: nodehelix-io-video-job
jsonld:
- class_count: 14
  name: Nodehelix Io Context
  property_count: 75
  slug: nodehelix-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at nodehelix.io over streamable HTTP requiring OAuth; 72 tools listed.
  name: NodeHelix Cloud & AI MCP server
  slug: nodehelix
modified: '2026-12-25'
name: NodeHelix
nav: Providers
network: true
overview: 'NodeHelix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Chat API, Images API, Models API, and 2 more. Tagged areas include Company, Artificial Intelligence, LLM, Inference, and OpenAI-Compatible.


  The NodeHelix catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NodeHelix''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 31 more developer resources.'
plans:
- name: NodeHelix Plans Pricing
  plan_count: 12
  slug: nodehelix-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: NodeHelix Rate Limits
  slug: nodehelix-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: NodeHelix API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 4
    warn: 1
  slug: nodehelix-io-rules
scopes:
- name: NodeHelix Scopes
  scope_count: 8
  slug: nodehelix-io-scopes
  summary_line: 8 scopes
score:
  band: strong
  composite: 59.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.89
      facet: regulatory
      mean: 17.9
      score: 30.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.57
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 81.5
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: NodeHelix Authentication
  slug: nodehelix-io-authentication
  summary_line: http/apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: NodeHelix Domain Security
  slug: nodehelix-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: nodehelix-chat-completion
  slug: nodehelix-io-chat-completion
  url: https://artifacts.apis.io/nodehelix-io/skills/nodehelix-io-chat-completion.md
- name: nodehelix-generate-image
  slug: nodehelix-io-generate-image
  url: https://artifacts.apis.io/nodehelix-io/skills/nodehelix-io-generate-image.md
- name: nodehelix-generate-video
  slug: nodehelix-io-generate-video
  url: https://artifacts.apis.io/nodehelix-io/skills/nodehelix-io-generate-video.md
slug: nodehelix-io
tags:
- Company
- Artificial Intelligence
- LLM
- Inference
- OpenAI-Compatible
- Cloud
- VPS
- MCP
- Image Generation
- Video Generation
- Indonesia
website: https://nodehelix.io/
---
