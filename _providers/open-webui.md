---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Open WebUI Agentic Access
  operation_count: 5
  slug: open-webui-agentic-access
  summary_line: 5 operations · 4 acting
api_count: 1
apis:
- description: 'REST API exposed by a self-hosted Open WebUI instance. Endpoints cover chat completions (proxying upstream backends like Ollama or OpenAI-compatible servers), models, prompts, knowledge bases, files, '
  name: Open WebUI API
  slug: platform
- baseURL: http://localhost:3000/api/v1
  baseurl_source: declared
  description: The Anthropic API from Open WebUI — 1 operation(s) for anthropic.
  name: Open WebUI Anthropic API
  slug: open-webui-anthropic-api
- baseURL: http://localhost:3000/api/v1
  baseurl_source: declared
  description: The Ollama API from Open WebUI — 3 operation(s) for ollama.
  name: Open WebUI Ollama API
  slug: open-webui-ollama-api
- baseURL: http://localhost:3000/api/v1
  baseurl_source: declared
  description: The Chat Completions API from Open WebUI, for chat completions.
  name: Open WebUI Chat Completions API
  slug: open-webui-chat-completions-api
artifact_total: 20
asyncapis:
- description: ''
  name: Open Webui Webhooks
  slug: open-webui-webhooks
collections:
- collection_type: open
  name: Open WebUI Anthropic API
  slug: open-open-webui-anthropic-api
- collection_type: open
  name: Open WebUI Anthropic Chat API
  slug: open-open-webui-chat-api
- collection_type: open
  name: Open WebUI Anthropic Ollama API
  slug: open-open-webui-ollama-api
- collection_type: open
  name: Open WebUI API
  slug: open-open-webui
common:
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/open-webui/open-terminal
- group: design
  href: https://artifacts.apis.io/open-webui/asyncapi/open-webui-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/open-webui-webhooks.yml
- group: design
  href: https://artifacts.apis.io/open-webui/rules/open-webui-rules.yml
  title: ''
  type: Spectral
  url: rules/open-webui-rules.yml
- group: design
  href: https://artifacts.apis.io/open-webui/json-ld/open-webui-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/open-webui-context.jsonld
- group: design
  href: https://artifacts.apis.io/open-webui/vocabulary/open-webui-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/open-webui-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/open-webui/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/open-webui/data-model/open-webui-data-model.yml
  title: ''
  type: DataModel
  url: data-model/open-webui-data-model.yml
- group: design
  href: https://artifacts.apis.io/open-webui/errors/open-webui-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/open-webui-problem-types.yml
- group: design
  href: https://artifacts.apis.io/open-webui/conformance/open-webui-conformance.yml
  title: ''
  type: Conformance
  url: conformance/open-webui-conformance.yml
- group: agent
  href: https://artifacts.apis.io/open-webui/llms/open-webui-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/open-webui-llms.txt
- group: auth
  href: https://artifacts.apis.io/open-webui/well-known/open-webui-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/open-webui-security.txt
- group: agent
  href: https://artifacts.apis.io/open-webui/well-known/open-webui-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/open-webui-well-known.yml
- group: other
  href: https://artifacts.apis.io/open-webui/hosts/open-webui-hosts.yml
  title: ''
  type: Hosts
  url: hosts/open-webui-hosts.yml
- group: build
  href: https://artifacts.apis.io/open-webui/integrations/open-webui-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/open-webui-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/open-webui/vendors/open-webui-vendors.yml
  title: ''
  type: Vendors
  url: vendors/open-webui-vendors.yml
- group: build
  href: https://artifacts.apis.io/open-webui/packages/open-webui-packages.yml
  title: ''
  type: SDKs
  url: packages/open-webui-packages.yml
- group: build
  href: https://artifacts.apis.io/open-webui/packages/open-webui-packages.yml
  title: ''
  type: Packages
  url: packages/open-webui-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://openwebui.com/o/help
- group: auth
  title: ''
  type: Security
  url: https://github.com/open-webui/open-webui/security
- group: company
  title: ''
  type: Newsroom
  url: https://openwebui.com/o/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/accelerator
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/open-webui/open-webui/releases
- group: docs
  title: ''
  type: APIReference
  url: https://docs.openwebui.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.openwebui.com/features/open-terminal/setup/connecting
- group: auth
  href: https://artifacts.apis.io/open-webui/security/open-webui-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/open-webui-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/open-webui/capabilities/open-webui-capability-edges.yml
  title: Open WebUI Business Capability Map
  type: CapabilityMap
  url: capabilities/open-webui-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/open-webui/agentic-access/open-webui-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/open-webui-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/open-webui/security/open-webui-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-webui-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/open-webui/authentication/open-webui-authentication.yml
  title: ''
  type: Authentication
  url: authentication/open-webui-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/open-webui
- group: company
  title: ''
  type: Website
  url: https://openwebui.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.openwebui.com/
- group: other
  title: ''
  type: OpenSource
  url: https://github.com/open-webui/open-webui
- group: commercial
  href: https://artifacts.apis.io/open-webui/plans/open-webui-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/open-webui-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/open-webui/rate-limits/open-webui-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/open-webui-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/open-webui/finops/open-webui-finops.yml
  title: ''
  type: FinOps
  url: finops/open-webui-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://openwebui.com/blog
coverage:
  checked: '2026-12-11'
  detail: OpenAPI spec at https://api.openwebui.com/openapi.json is generic FastAPI and does not belong to Open WebUI, so no owned contract was found.
  evidence:
  - status: 200
    url: https://api.openwebui.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-08'
description: Open WebUI is a self-hosted, open-source web UI for LLMs (notably Ollama and OpenAI-compatible backends). It exposes a REST API for chats, models, prompts, knowledge (RAG), users, and tools. Distributed under a modified BSD-3-Clause license; primarily run via Docker or pip on your own infrastructure.
finops:
- has_sources: true
  method: generated
  name: Open WebUI Finops
  primary_unit: ''
  service_category: LLM Tooling
  slug: open-webui-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/open-webui.png
json_schemas:
- name: ChatCompletionRequest
  property_count: 5
  slug: open-webui-chat-completion-request
- name: Message
  property_count: 2
  slug: open-webui-message
jsonld:
- class_count: 4
  name: Open Webui Context
  property_count: 13
  slug: open-webui-context
layout: provider
modified: '2026-05-08'
name: Open WebUI
nav: Providers
network: true
overview: 'Open WebUI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Anthropic API, Ollama API, Chat Completions API, and 1 more. Tagged areas include LLM, Open Source, Self-Hosted, Ollama, and Chat UI.


  The Open WebUI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Open WebUI''s developer surface includes support, changelog, API reference, getting-started guide, authentication, engineering blog, and 31 more developer resources.'
plans:
- name: Open WebUI Plans Pricing
  plan_count: 1
  slug: open-webui-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: Open WebUI Rate Limits
  slug: open-webui-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Open WebUI API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: open-webui-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.85
  coverage:
    artifact_dirs: 34
    catalog_earned: 55.2
    catalog_earned_first_party: 0.0
    catalog_gap: 59.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 22.0
    contract_quality: 61.1
    developer_ergonomics: 69.1
    discoverability: 76.8
    operational_transparency: 40.5
  previous_composite: 45.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/open-webui/open-webui-2026-06-20T190859.png
security:
- kind: authentication
  name: Open WebUI Authentication
  slug: open-webui-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Open WebUI Domain Security
  slug: open-webui-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Open WebUI Vulnerability Disclosure
  slug: open-webui-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: open-webui
tags:
- LLM
- Open Source
- Self-Hosted
- Ollama
- Chat UI
- RAG
website: https://openwebui.com/
---
