---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    pagination_ratio: paginated
    protected_resource_metadata: verified
    rate_limit_signal: verified
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.3
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Keenable Agentic Access
  operation_count: 4
  slug: keenable-agentic-access
  summary_line: 4 operations
api_count: 3
apis:
- baseURL: https://api.keenable.ai
  baseurl_source: declared
  description: The Fetch API from Keenable — 2 operation(s) for fetch.
  name: Keenable Fetch API
  phrasing_intents:
  - id: fetch
    intent: Extract clean content from a web page
    question: How do I get the clean markdown of a web page?
  - id: fetch_public
    intent: Fetch page content without an API key
    question: Can I fetch a page without using my API key?
  phrasing_ops: 2
  slug: keenable-fetch-api
- baseURL: https://api.keenable.ai
  baseurl_source: declared
  description: The Search API from Keenable — 2 operation(s) for search.
  name: Keenable Search API
  phrasing_intents:
  - id: search_post
    intent: Search the web
    question: How do I search the web for a term with Keenable?
  - id: search_post_public
    intent: Search the web without an API key
    question: Can I search the web without an API key?
  phrasing_ops: 2
  slug: keenable-search-api
- baseURL: https://api.keenable.ai
  baseurl_source: declared
  description: The Fetch API from Keenable — 2 operation(s) for fetch.
  name: Keenable Fetch API
  phrasing_intents:
  - id: fetch
    intent: Extract clean content from a web page
    question: How do I get the clean markdown of a web page?
  - id: fetch_public
    intent: Fetch page content without an API key
    question: Can I fetch a page without using my API key?
  phrasing_ops: 2
  slug: keenable-site-api
- baseURL: https://api.keenable.ai
  baseurl_source: declared
  description: The Search API from Keenable — 2 operation(s) for search.
  name: Keenable Search API
  phrasing_intents:
  - id: search_post
    intent: Search the web
    question: How do I search the web for a term with Keenable?
  - id: search_post_public
    intent: Search the web without an API key
    question: Can I search the web without an API key?
  phrasing_ops: 2
  slug: keenable-search-api
- baseURL: https://api.keenable.ai
  baseurl_source: declared
  description: The Auth API from Keenable, for auth.
  name: Keenable Auth API
  slug: keenable-auth-api
- baseURL: https://api.keenable.ai
  baseurl_source: declared
  description: The Billing API from Keenable, for billing.
  name: Keenable Billing API
  slug: keenable-billing-api
- baseURL: https://api.keenable.ai
  baseurl_source: declared
  description: The Feedback API from Keenable, for feedback.
  name: Keenable Feedback API
  slug: keenable-feedback-api
- baseURL: https://api.keenable.ai
  baseurl_source: declared
  description: The mcp API from Keenable, for mcp.
  name: Keenable MCP API
  slug: keenable-mcp-api
- baseURL: https://api.keenable.ai
  baseurl_source: declared
  description: The Monitors API from Keenable, for monitors.
  name: Keenable Monitors API
  slug: keenable-monitors-api
- baseURL: https://api.keenable.ai
  baseurl_source: declared
  description: The Monitors v2 API from Keenable, for monitors v2.
  name: Keenable Monitors v2 API
  slug: keenable-monitors-v2-api
- baseURL: https://api.keenable.ai
  baseurl_source: declared
  description: The SELECT API from Keenable, for select.
  name: Keenable SELECT API
  slug: keenable-select-api
- baseURL: https://api.keenable.ai
  baseurl_source: declared
  description: The Time Machine API from Keenable, for time machine.
  name: Keenable Time Machine API
  slug: keenable-time-machine-api
artifact_total: 34
asyncapis:
- description: ''
  name: Keenable Webhooks
  slug: keenable-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/keenable/finops/keenable-finops.yml
  title: ''
  type: FinOps
  url: finops/keenable-finops.yml
- group: design
  href: https://artifacts.apis.io/keenable/asyncapi/keenable-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/keenable-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/keenable/lifecycle/keenable-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/keenable-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/keenable/lifecycle/keenable-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/keenable-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/keenable/overlays/keenable-fetch-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/keenable-fetch-api-phrasing-overlay.yaml
- group: build
  href: https://artifacts.apis.io/keenable/integrations/keenable-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/keenable-integration-edges.yml
- group: design
  title: ''
  type: Webhooks
  url: https://keenable.ai/glossary/webhook
- group: other
  href: https://artifacts.apis.io/keenable/capabilities/keenable-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/keenable-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/keenable/vendors/keenable-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keenable-vendors.yml
- group: agent
  href: https://artifacts.apis.io/keenable/agentic-access/keenable-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/keenable-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/keenable/rate-limits/keenable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/keenable-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/keenable/plans/keenable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keenable-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/keenable/rules/keenable-rules.yml
  title: ''
  type: Spectral
  url: rules/keenable-rules.yml
- group: design
  href: https://artifacts.apis.io/keenable/json-ld/keenable-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/keenable-context.jsonld
- group: design
  href: https://artifacts.apis.io/keenable/vocabulary/keenable-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/keenable-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/keenable/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/keenable/data-model/keenable-data-model.yml
  title: ''
  type: DataModel
  url: data-model/keenable-data-model.yml
- group: build
  href: https://artifacts.apis.io/keenable/cli/keenable-cli.yml
  title: ''
  type: CLI
  url: cli/keenable-cli.yml
- group: operate
  href: https://artifacts.apis.io/keenable/changelog/keenable-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/keenable-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://app.keenable.ai/security.md
- group: auth
  href: https://artifacts.apis.io/keenable/authentication/keenable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keenable-authentication.yml
- group: design
  href: https://artifacts.apis.io/keenable/errors/keenable-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/keenable-problem-types.yml
- group: design
  href: https://artifacts.apis.io/keenable/conformance/keenable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keenable-conformance.yml
- group: agent
  href: https://artifacts.apis.io/keenable/llms/keenable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keenable-llms.txt
- group: other
  href: https://artifacts.apis.io/keenable/a2a/keenable-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/keenable-a2a.yml
- group: build
  href: https://artifacts.apis.io/keenable/mcp/keenable-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/keenable-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/keenable/mcp/keenable-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/keenable-mcp.yml
- group: auth
  href: https://artifacts.apis.io/keenable/well-known/keenable-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/keenable-security.txt
- group: auth
  href: https://artifacts.apis.io/keenable/well-known/keenable-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/keenable-app-security.txt
- group: agent
  href: https://artifacts.apis.io/keenable/well-known/keenable-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keenable-well-known.yml
- group: other
  href: https://artifacts.apis.io/keenable/hosts/keenable-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keenable-hosts.yml
- group: build
  href: https://artifacts.apis.io/keenable/packages/keenable-packages.yml
  title: ''
  type: SDKs
  url: packages/keenable-packages.yml
- group: build
  href: https://artifacts.apis.io/keenable/packages/keenable-packages.yml
  title: ''
  type: Packages
  url: packages/keenable-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.keenable.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://keenable.ai/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.keenable.ai
- group: start
  title: ''
  type: SignUp
  url: https://keenable.ai/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://keenable.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://keenable.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/keenableai
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.keenable.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://keenable.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.keenable.ai/index
- group: docs
  title: ''
  type: Documentation
  url: https://docs.keenable.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.keenable.ai/api-reference
- group: auth
  href: https://artifacts.apis.io/keenable/security/keenable-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/keenable-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/keenable/security/keenable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keenable-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keenable.ai/
- group: other
  href: https://artifacts.apis.io/keenable/privacy/keenable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/keenable-privacy-policy.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/keenableai/keenable-claude-plugin
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/keenableai/keenable-grok-plugin
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/keenableai/keenable-hermes-plugin
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/keenableai/keenable-cursor-plugin
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/keenableai/keenable-mcp
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/keenableai/keenable-cli
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/keenableai/keenable-antigravity
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/keenableai/keenable-kiro-crew-app
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/keenableai/keenable-select-antigravity
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/keenableai/kstack
- group: agent
  title: ''
  type: AgentSkills
  url: https://keenable.ai/.well-known/agent-skills/index.json
- group: agent
  title: ''
  type: AgentSkills
  url: https://docs.keenable.ai/.well-known/agent-skills/index.json
- group: agent
  title: ''
  type: AgentSkills
  url: https://docs.keenable.ai/.well-known/skills/index.json
created: '2026-10-24'
description: Keenable provides an independent web‑search API that AI agents and AI labs can integrate to retrieve up‑to‑date web content. The service offers a self‑serve storefront where agents can purchase access at $4 / 1 000 requests for enthusiasts or $1 / 1 000 requests at 100 RPS+ for frontier AI labs, with cloud‑only or on‑premises deployment options. It supports point‑in‑time searches across historical snapshots and handles payment without requiring direct API calls.
finops:
- has_sources: true
  method: derived
  name: Keenable Finops
  primary_unit: ''
  service_category: ''
  slug: keenable-finops
  template: true
image: https://framerusercontent.com/images/BzWtoTW95sFebOcWSEVTOtnpm4.png
json_schemas:
- name: ApiKeyIdentityResponseDTO
  property_count: 5
  slug: keenable-api-key-identity-response-dto
- name: FeedbackRequestDTO
  property_count: 2
  slug: keenable-feedback-request-dto
- name: FeedbackResponseDTO
  property_count: 1
  slug: keenable-feedback-response-dto
- name: FetchResponseDTO
  property_count: 6
  slug: keenable-fetch-response-dto
- name: FetchResponse
  property_count: 6
  slug: keenable-fetch-response
- name: SearchRequestDTO
  property_count: 6
  slug: keenable-search-request-dto
- name: SearchRequest
  property_count: 10
  slug: keenable-search-request
- name: SearchResponseDTO
  property_count: 2
  slug: keenable-search-response-dto
- name: SearchResponse
  property_count: 3
  slug: keenable-search-response
jsonld:
- class_count: 6
  name: Keenable Context
  property_count: 22
  slug: keenable-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.keenable.ai.
  name: Keenable MCP Server
  slug: keenable-mcp-yml
modified: '2026-10-24'
name: Keenable
nav: Providers
network: true
overview: 'Keenable publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Fetch API, Search API, and 10 more. Tagged areas include Web Search, AI Agents, AI Labs, Inference Platforms, and Web Search API.


  The Keenable catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Keenable''s developer surface includes CLI, changelog, authentication, signup flow, pricing, engineering blog, getting-started guide, and 55 more developer resources.'
plans:
- name: Keenable Plans Pricing
  plan_count: 4
  slug: keenable-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: Keenable Rate Limits
  slug: keenable-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Keenable API Rules
  rule_count: 66
  severity_counts:
    error: 38
    hint: 0
    info: 6
    warn: 22
  slug: keenable-rules
score:
  band: exemplar
  composite: 67.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.03
      facet: regulatory
      mean: 15.1
      score: 35.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.79
  coverage:
    artifact_dirs: 41
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.7
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 59.9
    discoverability: 90.0
    operational_transparency: 76.2
  previous_composite: 65.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 80.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/keenable/keenable-2026-11-03T134340.png
security:
- kind: authentication
  name: Keenable Authentication
  slug: keenable-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Keenable Domain Security
  slug: keenable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Keenable Vulnerability Disclosure
  slug: keenable-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: keenable-search-web
  slug: keenable-search-web
- name: search
  slug: keenable-search
slug: keenable
tags:
- Web Search
- AI Agents
- AI Labs
- Inference Platforms
- Web Search API
- Pay-as-you-go
website: https://keenable.ai/
---
