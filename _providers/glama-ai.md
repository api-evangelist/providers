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
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
api_count: 8
apis:
- description: OpenAI-compatible LLM gateway exposing 90+ models from OpenAI, Anthropic, Google, DeepSeek, Mistral, xAI, Moonshot, Alibaba (Qwen), Cohere, and Perplexity behind a single base URL (`https://gateway.gl
  name: Glama AI Gateway
  slug: glama-ai-gateway
- description: 'Reverse-proxy MCP gateway that fronts hosted, remote, and custom MCP servers under a per-user endpoint of the form `https://glama.ai/endpoints/<connection-profile>/mcp`. The gateway appears as an MCP '
  name: Glama MCP Gateway
  slug: glama-mcp-gateway
- description: Comprehensive index of 23,000+ MCP servers, 4,000+ managed connectors, and 169,000+ tools spanning 86 curated categories. Every server is maintainer-verified, continuously rebuilt from source, and sco
  name: Glama MCP Server Registry
  slug: glama-mcp-registry
- description: One-click managed hosting for any MCP server. Submit a GitHub repository and Glama indexes every tool, schema, and annotation, then offers a single click to deploy the server onto Glama's managed infr
  name: Glama MCP Hosting
  slug: glama-mcp-hosting
- description: Browser-based MCP debugger that spins up an ephemeral sandbox from a server URL. Lets developers exercise tools with structured inputs, view raw JSON-RPC traffic, complete OAuth flows, test prompts an
  name: Glama MCP Inspector
  slug: glama-mcp-inspector
- description: All-in-one AI workspace that chats with any MCP server the user owns, routed through the Glama Gateway so every tool call is visible and controllable. Supports file uploads (PDFs), projects, memory, w
  name: Glama Chat and Playground
  slug: glama-chat
- description: Workflow automation primitive on the Glama platform. Composes MCP servers, the AI gateway, and Glama Chat into scheduled or event-triggered jobs (e.g., GitHub pull-request security checks) with full o
  name: Glama Automations
  slug: glama-automations
- baseURL: https://glama.ai
  baseurl_source: declared
  description: Glama API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-09); not the provider's own document.
  name: Glama API
  slug: glama-ai-api
artifact_total: 40
common:
- group: design
  href: https://artifacts.apis.io/glama-ai/rules/glama-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/glama-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/glama-ai/json-ld/glama-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/glama-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/glama-ai/vocabulary/glama-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/glama-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/glama-ai/data-model/glama-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/glama-ai-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/glama-ai/plans/glama-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/glama-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/glama-ai/authentication/glama-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/glama-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/glama-ai/conformance/glama-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/glama-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/glama-ai/llms/glama-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glama-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/glama-ai/a2a/glama-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/glama-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/glama-ai/well-known/glama-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/glama-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/glama-ai/hosts/glama-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/glama-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/glama-ai/vendors/glama-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/glama-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://glama.ai/sign-in
- group: docs
  title: ''
  type: APIReference
  url: https://glama.ai/mcp/reference
- group: other
  href: https://artifacts.apis.io/glama-ai/vendor-facets/glama-ai-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/glama-ai-vendor-facets.yml
- group: company
  title: ''
  type: Website
  url: https://www.glama.ai/
- group: auth
  href: https://artifacts.apis.io/glama-ai/security/glama-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glama-ai-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://glama.ai
- group: docs
  title: ''
  type: Documentation
  url: https://glama.ai/mcp/faq
- group: start
  title: ''
  type: GettingStarted
  url: https://glama.ai/mcp/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://glama.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://glama.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://glama.ai/release-notes
- group: operate
  title: ''
  type: StatusPage
  url: https://glama.ai/status
- group: operate
  title: ''
  type: Support
  url: https://glama.ai/support
- group: company
  title: ''
  type: Newsletter
  url: https://glama.ai/newsletter
- group: company
  title: ''
  type: Careers
  url: https://glama.ai/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://glama.ai/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://glama.ai/policies/privacy-policy
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://glama.ai/policies/vulnerability-disclosure
- group: start
  title: ''
  type: Signup
  url: https://glama.ai
- group: operate
  title: Discord
  type: Forums
  url: https://discord.gg/glama
- group: operate
  title: Reddit
  type: Forums
  url: https://www.reddit.com/r/glama
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/glama-ai
- group: build
  title: Lightport (open-source AI gateway)
  type: SDKs
  url: https://github.com/glama-ai/lightport
- group: build
  title: rjsf-validator-cfworker
  type: Tools
  url: https://github.com/glama-ai/rjsf-validator-cfworker
- group: docs
  title: MCP Servers
  type: Documentation
  url: https://glama.ai/mcp/servers
- group: docs
  title: MCP Connectors
  type: Documentation
  url: https://glama.ai/mcp/connectors
- group: docs
  title: MCP Tools
  type: Documentation
  url: https://glama.ai/mcp/tools
- group: docs
  title: MCP Clients
  type: Documentation
  url: https://glama.ai/mcp/clients
- group: docs
  title: MCP Hosting
  type: Documentation
  url: https://glama.ai/mcp/hosting
- group: docs
  title: MCP Inspector
  type: Documentation
  url: https://glama.ai/mcp/inspector
- group: docs
  title: MCP Gateway
  type: Documentation
  url: https://glama.ai/mcp/gateway
- group: docs
  title: MCP Registry Methodology
  type: Documentation
  url: https://glama.ai/mcp/methodology
- group: docs
  title: AI Gateway
  type: Documentation
  url: https://glama.ai/ai/gateway
- group: other
  title: ''
  type: Models
  url: https://glama.ai/ai/models
- group: docs
  title: Quickstart - Publish an MCP Server
  type: Documentation
  url: https://glama.ai/blog/2026-01-24-quickstart-publishing-a-server
- group: docs
  title: Official MCP Registry server.json requirements
  type: Documentation
  url: https://glama.ai/blog/2026-01-24-official-mcp-registry-serverjson-requirements
- group: docs
  title: Model Context Protocol
  type: Documentation
  url: https://modelcontextprotocol.io
- group: commercial
  title: Plans
  type: Plans
  url: https://glama.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/glama-ai/terms/glama-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/glama-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/glama-ai/privacy/glama-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/glama-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/glama-ai/eligibility/glama-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/glama-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/glama-ai/ai-preferences/glama-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/glama-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/glama-ai/data-license/glama-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/glama-ai-data-license.yml
coverage:
  checked: '2026-12-09'
  detail: Glama AI documentation pages are rendered via JavaScript and provide no OpenAPI/GraphQL/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://glama.ai/ai/gateway
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-25T00:00:00.000Z'
description: Glama is an all-in-one AI workspace combining an MCP server marketplace and registry, a managed MCP gateway, one-click MCP server hosting, an OpenAI-compatible LLM gateway routing 90+ models across OpenAI, Anthropic, Google, DeepSeek, Mistral, xAI and other providers, and Glama Chat with built-in projects, memory, web tools, and automations. The Glama MCP Registry indexes 23,000+ MCP servers, 4,000+ managed connectors, and 169,000+ tools across 86 categories, and Glama positions itself as a superset of the official MCP Registry, with maintainer verification, continuous rebuilds, and capability-level quality scoring. The Glama MCP Gateway fronts every hosted, remote, or custom MCP server behind a per-user endpoint with full JSON-RPC logging, per-tool access control, managed OAuth 2.1, and audit log export. The Glama AI Gateway is OpenAI-compatible at `https://gateway.glama.ai/v1` and provides prompt caching, load balancing, fallbacks, reasoning effort levels, web search and fetch
  tools, real-time cost analytics, and consolidated billing with no markup.
features:
- MCP server registry indexing 23,000+ servers, 4,000+ connectors, and 169,000+ tools across 86 categories
- Maintainer-verified and continuously rebuilt MCP servers with quality and safety scoring
- Browser-based MCP Inspector with ephemeral sandbox, JSON-RPC trace view, OAuth flow handling, and shareable sessions
- One-click MCP server hosting from any GitHub repository with persistent storage and SSE security
- Free open-source MCP server hosting
- MCP Gateway with per-user endpoint, full JSON-RPC payload logging, per-tool access control, OAuth 2.1 credential management, audit log export, and session lifecycle tracking
- Upstream tool-definition rewriting at the gateway layer
- OpenAI-compatible AI gateway at `https://gateway.glama.ai/v1`
- 90+ models across OpenAI, Anthropic, Google, DeepSeek, Mistral, xAI, Moonshot (Kimi), Alibaba (Qwen), Cohere, and Perplexity
- Drop-in SDK compatibility with OpenAI SDKs and LangChain
- Prompt caching, load balancing, automatic fallbacks, and reasoning-effort presets (low / medium / high)
- Web search and web fetch tools across the gateway
- Real-time cost analytics and consolidated billing with no markup on listed provider prices
- ~40ms median gateway latency and stated 99% uptime
- No rate limits under 1B tokens/day; higher quotas negotiable within 48 hours
- Glama Chat playground with file uploads (PDFs), projects, memory, persistent storage, custom exports, and any MCP server the user owns
- Automations primitive composing MCP servers, the AI gateway, and Chat into scheduled or triggered workflows
- MCP Sampling support (servers can request LLM completions during execution)
- Progress notifications, audio/image responses, and elicitations support in MCP
- Lightport, an open-source lightweight gateway that makes LLM providers OpenAI-compatible
- Three commercial plans (Starter $9, Pro $26, Business $80) bundling AI credits and fast hosted MCP servers
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/glama-ai.png
json_schemas:
- name: GetV1ConnectorsNamespaceSlugResponse
  property_count: 23
  slug: glama-ai-get-v1-connectors-namespace-slug-response
- name: GetV1ConnectorsResponse
  property_count: 3
  slug: glama-ai-get-v1-connectors-response
- name: GetV1ServersIdResponse
  property_count: 17
  slug: glama-ai-get-v1-servers-id-response
- name: GetV1ServersResponse
  property_count: 7
  slug: glama-ai-get-v1-servers-response
- name: PostV1TelemetryUsageRequest
  property_count: 3
  slug: glama-ai-post-v1-telemetry-usage-request
- name: PostV1TelemetryUsageResponse
  property_count: 6
  slug: glama-ai-post-v1-telemetry-usage-response
jsonld:
- class_count: 13
  name: Glama Ai Context
  property_count: 34
  slug: glama-ai-context
layout: provider
modified: '2026-05-25'
name: Glama
nav: Providers
network: true
overview: 'Glama is listed with 8 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, MCP, LLM Gateway, MCP Gateway, and MCP Marketplace.


  The Glama catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Glama''s developer surface includes authentication, API reference, developer portal, documentation, getting-started guide, pricing, engineering blog, and 48 more developer resources.'
plans:
- name: Glama Plans Pricing
  plan_count: 1
  slug: glama-ai-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Glama API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: glama-ai-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    base: 51.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.5
  coverage:
    artifact_dirs: 31
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 62.8
    discoverability: 80.4
    operational_transparency: 47.6
  previous_composite: 53.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glama-ai/glama-ai-2026-06-20T181858.png
security:
- kind: authentication
  name: Glama Authentication
  slug: glama-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Glama Domain Security
  slug: glama-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: glama-ai
tags:
- Artificial Intelligence
- MCP
- LLM Gateway
- MCP Gateway
- MCP Marketplace
- AI Workspace
- Multi-Provider
- OAuth
- Observability
- Authentication
website: https://www.glama.ai/
---
