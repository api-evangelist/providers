---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: true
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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Munito AI Agentic Access
  operation_count: 23
  slug: munito-ai-agentic-access
  summary_line: 23 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.munito.ai/inference/v1
  baseurl_source: declared
  description: The Audio API from Munito AI, for audio.
  name: Munito AI Audio API
  slug: munito-ai-audio-api
- baseURL: https://api.munito.ai/inference/v1
  baseurl_source: declared
  description: The Completions API from Munito AI, for completions.
  name: Munito AI Completions API
  slug: munito-ai-completions-api
- baseURL: https://api.munito.ai/inference/v1
  baseurl_source: declared
  description: The Decisions API from Munito AI, for decisions.
  name: Munito AI Decisions API
  slug: munito-ai-decisions-api
- baseURL: https://api.munito.ai/inference/v1
  baseurl_source: declared
  description: The Embeddings API from Munito AI, for embeddings.
  name: Munito AI Embeddings API
  slug: munito-ai-embeddings-api
- baseURL: https://api.munito.ai/inference/v1
  baseurl_source: declared
  description: The Messages API from Munito AI, for messages.
  name: Munito AI Messages API
  slug: munito-ai-messages-api
- baseURL: https://api.munito.ai/inference/v1
  baseurl_source: declared
  description: The Models API from Munito AI, for models.
  name: Munito AI Models API
  slug: munito-ai-models-api
- baseURL: https://api.munito.ai/inference/v1
  baseurl_source: declared
  description: The OCR API from Munito AI, for ocr.
  name: Munito AI OCR API
  slug: munito-ai-ocr-api
- baseURL: https://api.munito.ai/inference/v1
  baseurl_source: declared
  description: The Responses API from Munito AI, for responses.
  name: Munito AI Responses API
  slug: munito-ai-responses-api
artifact_total: 25
common:
- group: build
  href: https://artifacts.apis.io/munito-ai/integrations/munito-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/munito-ai-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/munito-ai/agentic-access/munito-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/munito-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/munito-ai/rate-limits/munito-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/munito-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/munito-ai/plans/munito-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/munito-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/munito-ai/rules/munito-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/munito-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/munito-ai/vocabulary/munito-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/munito-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/munito-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/munito-ai/cli/munito-ai-cli.yml
  title: ''
  type: CLI
  url: cli/munito-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/munito-ai/changelog/munito-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/munito-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/munito-ai/conventions/munito-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/munito-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/munito-ai/conventions/munito-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/munito-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/munito-ai/sandbox/munito-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/munito-ai-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.munito.ai/
- group: auth
  href: https://artifacts.apis.io/munito-ai/security/munito-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/munito-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/munito-ai/authentication/munito-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/munito-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/munito-ai/scopes/munito-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/munito-ai-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.munito.ai/deprecations
- group: design
  href: https://artifacts.apis.io/munito-ai/lifecycle/munito-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/munito-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/munito-ai/errors/munito-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/munito-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/munito-ai/conformance/munito-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/munito-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/munito-ai/overlays/munito-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/munito-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/munito-ai/llms/munito-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/munito-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/munito-ai/mcp/munito-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/munito-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/munito-ai/mcp/munito-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/munito-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/munito-ai/well-known/munito-ai-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/munito-ai-trust-security.txt
- group: auth
  href: https://artifacts.apis.io/munito-ai/well-known/munito-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/munito-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/munito-ai/well-known/munito-ai-legal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/munito-ai-legal-security.txt
- group: auth
  href: https://artifacts.apis.io/munito-ai/well-known/munito-ai-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/munito-ai-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/munito-ai/well-known/munito-ai-console-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/munito-ai-console-security.txt
- group: agent
  href: https://artifacts.apis.io/munito-ai/well-known/munito-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/munito-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/munito-ai/hosts/munito-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/munito-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/munito-ai/packages/munito-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/munito-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/munito-ai/packages/munito-ai-packages.yml
  title: ''
  type: Packages
  url: packages/munito-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/munito-ai/security/munito-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/munito-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/munito-ai/security/munito-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/munito-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/munito-ai/security/munito-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/munito-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://munito.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.munito.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.munito.ai/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.munito.ai/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.munito.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://munito.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://munito.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.munito.ai/registration
- group: start
  title: ''
  type: Login
  url: https://console.munito.ai/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.munito.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.munito.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.munito.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/munitoai
created: '2026-12-22'
description: Munito AI is an open-model AI cloud for Europe, running inference, sandboxes, cloud agents and GitHub Actions CI runners on GPUs it operates itself. The platform keeps data inside the EU by default, retains no prompts or outputs for inference, does not train on customer data, and exposes OpenAI- and Anthropic-compatible APIs so existing SDKs work unchanged. It serves open models such as DeepSeek, GLM and Qwen, with options for a US region, global routing, a private cloud, or on-premises deployment, and is targeted at AI-native startups, critical industries (financial services, legal, healthcare, manufacturing, public sector and defence) and industrial leaders that need GDPR-aligned infrastructure. Headquartered in France and backed by Y Combinator.
image: https://munito.ai/brand/munito-og-20261006.png
layout: provider
mcp_servers:
- description: Remote MCP server that lets an MCP-compatible assistant (Claude, ChatGPT, Cursor, Claude Code, VS Code) read a Munito AI account - organization, members, usage analytics, API keys, spend limits and mo
  name: Munito AI MCP Server
  slug: munito-ai-mcp-server
modified: '2026-12-24'
name: Munito AI
nav: Providers
network: true
overview: 'Munito AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Audio API, Completions API, Decisions API, and 5 more. Tagged areas include Company, Artificial Intelligence, Inference, Open Source, and GDPR.


  The Munito AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Munito AI''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 42 more developer resources.'
plans:
- name: Munito AI Plans Pricing
  plan_count: 5
  slug: munito-ai-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 4
  name: Munito AI Rate Limits
  slug: munito-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Munito AI API Rules
  rule_count: 54
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 9
  slug: munito-ai-rules
scopes:
- name: Munito AI Scopes
  scope_count: 6
  slug: munito-ai-scopes
  summary_line: 6 scopes
score:
  band: exemplar
  composite: 70.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.42
  coverage:
    artifact_dirs: 27
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 61.6
    developer_ergonomics: 66.9
    discoverability: 85.0
    operational_transparency: 78.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Munito AI Authentication
  slug: munito-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Munito AI Domain Security
  slug: munito-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Munito AI Vulnerability Disclosure
  slug: munito-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Munito AI Trust Center
  slug: munito-ai-trust-center
  summary_line: GDPR
skill_count: 7
skills:
- name: munito-ai-chat-completions
  slug: munito-ai-chat-completions
  url: https://artifacts.apis.io/munito-ai/skills/munito-ai-chat-completions.md
- name: munito-ai-decisions
  slug: munito-ai-decisions
  url: https://artifacts.apis.io/munito-ai/skills/munito-ai-decisions.md
- name: munito-ai-embeddings
  slug: munito-ai-embeddings
  url: https://artifacts.apis.io/munito-ai/skills/munito-ai-embeddings.md
- name: munito-ai-messages
  slug: munito-ai-messages
  url: https://artifacts.apis.io/munito-ai/skills/munito-ai-messages.md
- name: munito-ai-ocr
  slug: munito-ai-ocr
  url: https://artifacts.apis.io/munito-ai/skills/munito-ai-ocr.md
- name: munito-ai-responses
  slug: munito-ai-responses
  url: https://artifacts.apis.io/munito-ai/skills/munito-ai-responses.md
- name: munito-ai-transcription
  slug: munito-ai-transcription
  url: https://artifacts.apis.io/munito-ai/skills/munito-ai-transcription.md
slug: munito-ai
tags:
- Company
- Artificial Intelligence
- Inference
- Open Source
- GDPR
- LLM
- Sandbox
- Europe
- GPU
- Y Combinator
website: https://munito.ai
---
