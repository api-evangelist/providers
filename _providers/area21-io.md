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
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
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
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Area21 Agentic Access
  operation_count: 7
  slug: area21-io-agentic-access
  summary_line: 7 operations · 5 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server for Worth, Area21's item-pricing product. Its read-only tools price one item from a photo or a name with a confidence, compare new, used and resale prices, and return
  name: Worth MCP Server
  slug: worth-mcp
- baseURL: https://watt.area21.io
  baseurl_source: declared
  description: The Decisions API from Area21, for decisions.
  name: Area21 Decisions API
  slug: area21-io-decisions-api
- baseURL: https://watt.area21.io
  baseurl_source: declared
  description: The Embeddings API from Area21, for embeddings.
  name: Area21 Embeddings API
  slug: area21-io-embeddings-api
- baseURL: https://watt.area21.io
  baseurl_source: declared
  description: The Models API from Area21, for models.
  name: Area21 Models API
  slug: area21-io-models-api
- baseURL: https://watt.area21.io
  baseurl_source: declared
  description: The Moderations API from Area21, for moderations.
  name: Area21 Moderations API
  slug: area21-io-moderations-api
- baseURL: https://watt.area21.io
  baseurl_source: declared
  description: The Provider API from Area21, for provider.
  name: Area21 Provider API
  slug: area21-io-provider-api
- baseURL: https://watt.area21.io
  baseurl_source: declared
  description: The Systemone API from Area21, for systemone.
  name: Area21 Systemone API
  slug: area21-io-systemone-api
- baseURL: https://watt.area21.io
  baseurl_source: declared
  description: The Chat Completions API from Area21, for chat completions.
  name: Area21 Chat Completions API
  slug: area21-io-chat-completions-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/area21-io/agentic-access/area21-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/area21-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/area21-io/rate-limits/area21-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/area21-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/area21-io/plans/area21-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/area21-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/area21-io/rules/area21-io-rules.yml
  title: ''
  type: Spectral
  url: rules/area21-io-rules.yml
- group: design
  href: https://artifacts.apis.io/area21-io/json-ld/area21-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/area21-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/area21-io/vocabulary/area21-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/area21-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/area21-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/area21-io/data-model/area21-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/area21-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/area21-io/conventions/area21-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/area21-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/area21-io/scopes/area21-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/area21-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/area21-io/lifecycle/area21-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/area21-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/area21-io/errors/area21-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/area21-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/area21-io/conformance/area21-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/area21-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/area21-io/overlays/area21-io-watt-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/area21-io-watt-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/area21-io/llms/area21-io-worth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/area21-io-worth-llms.txt
- group: agent
  href: https://artifacts.apis.io/area21-io/llms/area21-io-watt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/area21-io-watt-llms.txt
- group: agent
  href: https://artifacts.apis.io/area21-io/llms/area21-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/area21-io-llms.txt
- group: other
  href: https://artifacts.apis.io/area21-io/a2a/area21-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/area21-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/area21-io/mcp/area21-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/area21-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/area21-io/mcp/area21-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/area21-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/area21-io/well-known/area21-io-watt-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/area21-io-watt-security.txt
- group: auth
  href: https://artifacts.apis.io/area21-io/well-known/area21-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/area21-io-security.txt
- group: auth
  href: https://artifacts.apis.io/area21-io/well-known/area21-io-area21-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/area21-io-area21-security.txt
- group: agent
  href: https://artifacts.apis.io/area21-io/well-known/area21-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/area21-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/area21-io/hosts/area21-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/area21-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/area21-io/integrations/area21-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/area21-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/area21-io/vendors/area21-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/area21-io-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.area21.io/blog/austin-full-stack-app-development
- group: auth
  href: https://artifacts.apis.io/area21-io/authentication/area21-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/area21-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.area21.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.area21.io/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.area21.io/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/a21ai
- group: docs
  title: ''
  type: Documentation
  url: https://watt.area21.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://watt.area21.io/openapi.json
- group: other
  title: ''
  type: X
  url: https://x.com/xrea21
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.area21.io/privacy
- group: auth
  href: https://artifacts.apis.io/area21-io/security/area21-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/area21-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/area21-io/security/area21-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/area21-io-domain-security.yml
created: '2026-12-24'
description: 'Area21 (Area21 Labs LLC, Austin, Texas) is an independent product design and engineering studio that builds AI systems, digital products and brands for founders, and runs managed AI operating workflows for service businesses. It also operates its own developer-facing products: Watt, an OpenAI-compatible inference API (multimodal embeddings, small chat models, typed decisions and moderations) that can be paid per call with x402 in USDC on Base, and Worth, an item-pricing product with an iPhone app and a public remote MCP server that prices an item from a photo or a name and links to where to buy or sell it.'
image: https://www.area21.io/social/area21-alpine.jpg
json_schemas:
- name: ChatRequest
  property_count: 9
  slug: area21-io-chat-request
- name: ChatResponse
  property_count: 5
  slug: area21-io-chat-response
- name: DecisionsRequest
  property_count: 3
  slug: area21-io-decisions-request
- name: DecisionsResponse
  property_count: 2
  slug: area21-io-decisions-response
- name: EmbeddingsRequest
  property_count: 7
  slug: area21-io-embeddings-request
- name: EmbeddingsResponse
  property_count: 4
  slug: area21-io-embeddings-response
jsonld:
- class_count: 7
  name: Area21 Io Context
  property_count: 23
  slug: area21-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at worth.area21.io over streamable HTTP; 3 tools listed.
  name: Worth MCP Server
  slug: worth
modified: '2026-12-24'
name: Area21
nav: Providers
network: true
overview: 'Area21 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Decisions API, Embeddings API, Models API, and 5 more. Tagged areas include Company, Artificial Intelligence, Inference, Embeddings, and MCP.


  The Area21 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Area21''s developer surface includes engineering blog, authentication, documentation, API reference, and 35 more developer resources.'
plans:
- name: Area21 Plans Pricing
  plan_count: 4
  slug: area21-io-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Area21 Rate Limits
  slug: area21-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Area21 API Rules
  rule_count: 38
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 1
  slug: area21-io-rules
scopes:
- name: Area21 Scopes
  scope_count: 3
  slug: area21-io-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.87
      facet: regulatory
      mean: 15.1
      score: 40.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.86
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 65.4
    developer_ergonomics: 48.3
    discoverability: 85.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Area21 Authentication
  slug: area21-io-authentication
  summary_line: http/payment/none · 3 schemes
- kind: domain-security
  name: Area21 Domain Security
  slug: area21-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Area21 Vulnerability Disclosure
  slug: area21-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: classify-and-moderate-text
  slug: area21-io-classify-and-moderate-text
  url: https://artifacts.apis.io/area21-io/skills/area21-io-classify-and-moderate-text.md
- name: embed-text-and-images
  slug: area21-io-embed-text-and-images
  url: https://artifacts.apis.io/area21-io/skills/area21-io-embed-text-and-images.md
slug: area21-io
tags:
- Company
- Artificial Intelligence
- Inference
- Embeddings
- MCP
- x402
- Pricing
- Product Studio
website: https://www.area21.io/
---
