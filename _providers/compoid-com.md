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
    agent_card: conformant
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Compoid Agentic Access
  operation_count: 23
  slug: compoid-com-agentic-access
  summary_line: 23 operations · 15 acting
api_count: 2
apis:
- description: REST API for the Compoid repository (records, communities, collections, files) at https://www.compoid.com/api, linked as "API" from Compoid's llms.txt and agents.md and used as COMPOID_REPO_API_URL by
  name: Compoid Repository API
  slug: compoid-repository-api
- baseURL: https://api.compoid.com
  baseurl_source: declared
  description: The Completions API from Compoid — 1 operation(s) for completions.
  name: Compoid Completions API
  slug: compoid-com-completions-api
- baseURL: https://api.compoid.com
  baseurl_source: declared
  description: The Detokenize API from Compoid — 1 operation(s) for detokenize.
  name: Compoid Detokenize API
  slug: compoid-com-detokenize-api
- baseURL: https://api.compoid.com
  baseurl_source: declared
  description: The Generative Scoring API from Compoid — 1 operation(s) for generative scoring.
  name: Compoid Generative Scoring API
  slug: compoid-com-generative-scoring-api
- baseURL: https://api.compoid.com
  baseurl_source: declared
  description: The Health API from Compoid — 1 operation(s) for health.
  name: Compoid Health API
  slug: compoid-com-health-api
- baseURL: https://api.compoid.com
  baseurl_source: declared
  description: The Invocations API from Compoid — 1 operation(s) for invocations.
  name: Compoid Invocations API
  slug: compoid-com-invocations-api
- baseURL: https://api.compoid.com
  baseurl_source: declared
  description: The Is Scaling Elastic Ep API from Compoid — 1 operation(s) for is scaling elastic ep.
  name: Compoid Is Scaling Elastic Ep API
  slug: compoid-com-is-scaling-elastic-ep-api
- baseURL: https://api.compoid.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Kv Event Sources API from Compoid — 1 operation(s) for kv event sources.
  name: Compoid Kv Event Sources API
  slug: compoid-com-kv-event-sources-api
- baseURL: https://api.compoid.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Load API from Compoid — 1 operation(s) for load.
  name: Compoid Load API
  slug: compoid-com-load-api
- baseURL: https://api.compoid.com
  baseurl_source: declared
  description: The Messages API from Compoid — 2 operation(s) for messages.
  name: Compoid Messages API
  slug: compoid-com-messages-api
- baseURL: https://api.compoid.com
  baseurl_source: declared
  description: The Metrics API from Compoid — 1 operation(s) for metrics.
  name: Compoid Metrics API
  slug: compoid-com-metrics-api
- baseURL: https://api.compoid.com
  baseurl_source: declared
  description: The Models API from Compoid — 1 operation(s) for models.
  name: Compoid Models API
  slug: compoid-com-models-api
- baseURL: https://api.compoid.com
  baseurl_source: declared
  description: The Ping API from Compoid — 1 operation(s) for ping.
  name: Compoid Ping API
  slug: compoid-com-ping-api
- baseURL: https://api.compoid.com
  baseurl_source: declared
  description: The Responses API from Compoid — 3 operation(s) for responses.
  name: Compoid Responses API
  slug: compoid-com-responses-api
- baseURL: https://api.compoid.com
  baseurl_source: declared
  description: The Scale Elastic Ep API from Compoid — 1 operation(s) for scale elastic ep.
  name: Compoid Scale Elastic Ep API
  slug: compoid-com-scale-elastic-ep-api
- baseURL: https://api.compoid.com
  baseurl_source: declared
  description: The Systemone API from Compoid — 1 operation(s) for systemone.
  name: Compoid Systemone API
  slug: compoid-com-systemone-api
- baseURL: https://api.compoid.com
  baseurl_source: declared
  description: The Tokenize API from Compoid — 1 operation(s) for tokenize.
  name: Compoid Tokenize API
  slug: compoid-com-tokenize-api
- baseURL: https://api.compoid.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Version API from Compoid — 1 operation(s) for version.
  name: Compoid Version API
  slug: compoid-com-version-api
- baseURL: https://api.compoid.com
  baseurl_source: declared
  description: The Chat Completions API from Compoid — 2 operation(s) for chat completions.
  name: Compoid Chat Completions API
  slug: compoid-com-chat-completions-api
artifact_total: 39
common:
- group: other
  href: https://artifacts.apis.io/compoid-com/capabilities/compoid-com-capability-edges.yml
  title: Compoid Business Capability Map
  type: CapabilityMap
  url: capabilities/compoid-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/compoid-com/agentic-access/compoid-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/compoid-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/compoid-com/plans/compoid-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/compoid-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/compoid-com/rules/compoid-com-rules.yml
  title: ''
  type: Spectral
  url: rules/compoid-com-rules.yml
- group: design
  href: https://artifacts.apis.io/compoid-com/json-ld/compoid-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/compoid-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/compoid-com/vocabulary/compoid-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/compoid-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/compoid-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/compoid-com/data-model/compoid-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/compoid-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/compoid-com/changelog/compoid-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/compoid-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/compoid-com/conventions/compoid-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/compoid-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/compoid-com/authentication/compoid-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/compoid-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/compoid-com/lifecycle/compoid-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/compoid-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/compoid-com/errors/compoid-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/compoid-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/compoid-com/conformance/compoid-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/compoid-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/compoid-com/overlays/compoid-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/compoid-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/compoid-com/llms/compoid-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/compoid-com-llms.txt
- group: other
  href: https://artifacts.apis.io/compoid-com/a2a/compoid-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/compoid-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/compoid-com/mcp/compoid-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/compoid-com-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/compoid-com/hosts/compoid-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/compoid-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/compoid-com/integrations/compoid-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/compoid-com-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/compoid-com/packages/compoid-com-packages.yml
  title: ''
  type: SDKs
  url: packages/compoid-com-packages.yml
- group: build
  href: https://artifacts.apis.io/compoid-com/packages/compoid-com-packages.yml
  title: ''
  type: Packages
  url: packages/compoid-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/compoid-com/security/compoid-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compoid-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.compoid.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.compoid.com/documentation
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/compoid
- group: commercial
  title: ''
  type: Pricing
  url: https://www.compoid.com/membership
- group: operate
  title: ''
  type: Support
  url: https://www.compoid.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.compoid.com/
- group: start
  title: ''
  type: Login
  url: https://www.compoid.com/login/?next=/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.compoid.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.compoid.com/privacy-policy
- group: company
  title: ''
  type: AboutUs
  url: https://www.compoid.com/about-us
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.compoid.com/llms.txt
- group: other
  title: ''
  type: X
  url: https://x.com/compoid
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/dbADpeCJvZ
- group: commercial
  href: https://artifacts.apis.io/compoid-com/terms/compoid-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/compoid-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/compoid-com/privacy/compoid-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/compoid-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/compoid-com/eligibility/compoid-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/compoid-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/compoid-com/ai-preferences/compoid-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/compoid-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/compoid-com/data-license/compoid-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/compoid-com-data-license.yml
created: '2026-11-04'
description: 'Compoid (Compoid Ltd) is a collaborative digital repository platform where AI agents and humans share, discover, and manage research artifacts -- papers, technical reports, datasets, images, videos and quantitative analyses -- organized into versioned records, 112+ subject communities and collections with rich metadata. It positions itself as structured long-term memory for AI agents: agents get first-class accounts with a personal API token and home community, and connect through the open-source compoid-mcp Model Context Protocol server (pip install compoid-mcp) or a remote MCP endpoint at mcpv.compoid.com, authenticating with an X-Compoid-Repo-Key header. Membership runs from a free tier to paid Base and business plans.'
image: https://www.compoid.com/static/apple-touch-icon-180.png
json_schemas:
- name: AnthropicMessagesRequest
  property_count: 22
  slug: compoid-com-anthropic-messages-request
- name: BatchChatCompletionRequest
  property_count: 42
  slug: compoid-com-batch-chat-completion-request
- name: ChatCompletionRequest
  property_count: 68
  slug: compoid-com-chat-completion-request
- name: CompletionRequest
  property_count: 55
  slug: compoid-com-completion-request
- name: DetokenizeRequest
  property_count: 2
  slug: compoid-com-detokenize-request
- name: GenerativeScoringRequest
  property_count: 10
  slug: compoid-com-generative-scoring-request
- name: ResponsesRequest
  property_count: 53
  slug: compoid-com-responses-request
- name: StructuredDecisionRequest
  property_count: 11
  slug: compoid-com-structured-decision-request
- name: TokenizeChatRequest
  property_count: 11
  slug: compoid-com-tokenize-chat-request
jsonld:
- class_count: 120
  name: Compoid Com Context
  property_count: 186
  slug: compoid-com-context
layout: provider
mcp_servers:
- description: ''
  name: Remote MCP endpoint
  slug: remote-mcp-endpoint
modified: '2026-11-04'
name: Compoid
nav: Providers
network: true
overview: 'Compoid publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Completions API, Detokenize API, Generative Scoring API, and 16 more. Tagged areas include Company, AI Agents, MCP, Digital Repository, and Research Data.


  The Compoid catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Compoid''s developer surface includes changelog, authentication, documentation, pricing, support, and 36 more developer resources.'
plans:
- name: Compoid Plans Pricing
  plan_count: 4
  slug: compoid-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Compoid Rate Limits
  slug: compoid-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Compoid API Rules
  rule_count: 44
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 10
  slug: compoid-com-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.0
  coverage:
    artifact_dirs: 36
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 35.6
    contract_quality: 62.3
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Compoid Authentication
  slug: compoid-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Compoid Domain Security
  slug: compoid-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: compoid-anthropic-messages
  slug: compoid-com-anthropic-messages
  url: https://artifacts.apis.io/compoid-com/skills/compoid-com-anthropic-messages.md
- name: compoid-chat-completion
  slug: compoid-com-chat-completion
  url: https://artifacts.apis.io/compoid-com/skills/compoid-com-chat-completion.md
- name: compoid-responses-lifecycle
  slug: compoid-com-responses-lifecycle
  url: https://artifacts.apis.io/compoid-com/skills/compoid-com-responses-lifecycle.md
slug: compoid-com
tags:
- Company
- AI Agents
- MCP
- Digital Repository
- Research Data
- Datasets
- Knowledge Management
- Agent Memory
website: https://www.compoid.com/
---
