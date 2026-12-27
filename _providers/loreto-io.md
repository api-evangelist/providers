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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
  score: 34.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 42
  human_in_the_loop: 7
  name: Loreto Agentic Access
  operation_count: 93
  slug: loreto-io-agentic-access
  summary_line: 93 operations · 42 acting · 7 human-in-the-loop
api_count: 4
apis:
- baseURL: https://api.loreto.io
  baseurl_source: declared
  description: The admin API from Loreto, for admin.
  name: Loreto Admin API
  slug: loreto-io-admin-api
- baseURL: https://api.loreto.io
  baseurl_source: declared
  description: The developer-portal API from Loreto, for developer-portal.
  name: Loreto Developer Portal API
  slug: loreto-io-developer-portal-api
- baseURL: https://trotro.loreto.io
  baseurl_source: declared
  description: The discovery API from Loreto, for discovery.
  name: Loreto Discovery API
  slug: loreto-io-discovery-api
- baseURL: https://trotro.loreto.io
  baseurl_source: declared
  description: The guide API from Loreto, for guide.
  name: Loreto Guide API
  slug: loreto-io-guide-api
- baseURL: https://api.loreto.io
  baseurl_source: declared
  description: The harness-x402 API from Loreto, for harness-x402.
  name: Loreto Harness X402 API
  slug: loreto-io-harness-x402-api
- baseURL: https://trotro.loreto.io
  baseurl_source: declared
  description: The magazine API from Loreto, for magazine.
  name: Loreto Magazine API
  slug: loreto-io-magazine-api
- baseURL: https://api.loreto.io
  baseurl_source: declared
  description: The manifest API from Loreto, for manifest.
  name: Loreto Manifest API
  slug: loreto-io-manifest-api
- baseURL: https://trotro.loreto.io
  baseurl_source: declared
  description: The restaurants API from Loreto, for restaurants.
  name: Loreto Restaurants API
  slug: loreto-io-restaurants-api
- baseURL: https://api.loreto.io
  baseurl_source: declared
  description: The scripts API from Loreto, for scripts.
  name: Loreto Scripts API
  slug: loreto-io-scripts-api
- baseURL: https://api.loreto.io
  baseurl_source: declared
  description: The skills API from Loreto, for skills.
  name: Loreto Skills API
  slug: loreto-io-skills-api
- baseURL: https://api.loreto.io
  baseurl_source: declared
  description: The tracking API from Loreto, for tracking.
  name: Loreto Tracking API
  slug: loreto-io-tracking-api
- baseURL: https://api.loreto.io
  baseurl_source: declared
  description: The webhooks API from Loreto, for webhooks.
  name: Loreto Webhooks API
  slug: loreto-io-webhooks-api
- baseURL: https://api.loreto.io
  baseurl_source: declared
  description: The x402-demo API from Loreto, for x402-demo.
  name: Loreto X402 Demo API
  slug: loreto-io-x402-demo-api
artifact_total: 30
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://trotro.loreto.io/mcp
- group: build
  href: https://artifacts.apis.io/loreto-io/integrations/loreto-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/loreto-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/loreto-io/agentic-access/loreto-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/loreto-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/loreto-io/rate-limits/loreto-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/loreto-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/loreto-io/plans/loreto-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/loreto-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/loreto-io/rules/loreto-io-rules.yml
  title: ''
  type: Spectral
  url: rules/loreto-io-rules.yml
- group: design
  href: https://artifacts.apis.io/loreto-io/json-ld/loreto-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/loreto-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/loreto-io/vocabulary/loreto-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/loreto-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/loreto-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/loreto-io/data-model/loreto-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/loreto-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/loreto-io/conventions/loreto-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/loreto-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/loreto-io/security/loreto-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/loreto-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/loreto-io/errors/loreto-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/loreto-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/loreto-io/conformance/loreto-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loreto-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/loreto-io/llms/loreto-io-trotro-guide-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loreto-io-trotro-guide-llms.txt
- group: agent
  href: https://artifacts.apis.io/loreto-io/llms/loreto-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loreto-io-llms.txt
- group: build
  href: https://artifacts.apis.io/loreto-io/mcp/loreto-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/loreto-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/loreto-io/hosts/loreto-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/loreto-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/loreto-io/vendors/loreto-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/loreto-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/loreto-io/packages/loreto-io-packages.yml
  title: ''
  type: SDKs
  url: packages/loreto-io-packages.yml
- group: build
  href: https://artifacts.apis.io/loreto-io/packages/loreto-io-packages.yml
  title: ''
  type: Packages
  url: packages/loreto-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/loreto-io/authentication/loreto-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/loreto-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/loreto-io/security/loreto-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/loreto-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/loreto-io/security/loreto-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loreto-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loreto.io/
- group: docs
  title: ''
  type: Documentation
  url: https://loreto.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://loreto.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://loreto.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kopias
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/kopias/loreto-mcp
created: '2026-12-25'
description: Loreto (loreto.io) turns sources such as GitHub repositories, documentation pages, YouTube talks and PDFs into skills packages for coding agents (Claude Code, Codex, OpenCode, Cursor, GitHub Copilot and others), and writes a coding-agent harness from a repository's git history. It runs a skills and harness marketplace, a Skills Generator REST API keyed by X-API-Key, an x402 USDC pay-per-call harness endpoint for agents, a local loreto-mcp server, and WebMCP tools on its site. Loreto also publishes the Trotro Guide (trotro.loreto.io), Africa's fine-dining guide, as a free read-only REST API and a remote MCP server (registry name io.loreto/trotro-guide).
image: https://loreto.io/og-image.png
json_schemas:
- name: Body_generate_from_upload_api_v1_skills_generate_upload_post
  property_count: 6
  slug: loreto-io-body-generate-from-upload-api-v1-skills-generate-upload-post
- name: LlmUsage
  property_count: 7
  slug: loreto-io-llm-usage
- name: MarketingIdea
  property_count: 11
  slug: loreto-io-marketing-idea
- name: PortalKeyRegister
  property_count: 7
  slug: loreto-io-portal-key-register
- name: SkillGenerateRequest
  property_count: 6
  slug: loreto-io-skill-generate-request
- name: SkillGenerateResponse
  property_count: 6
  slug: loreto-io-skill-generate-response
jsonld:
- class_count: 37
  name: Loreto Io Context
  property_count: 92
  slug: loreto-io-context
layout: provider
mcp_servers:
- description: ''
  name: Loreto MCP Server
  slug: mcp
modified: '2026-12-25'
name: Loreto
nav: Providers
network: true
overview: 'Loreto publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Admin API, Developer Portal API, Discovery API, and 10 more. Tagged areas include Agent Skills, AI Coding Agents, Claude Code, MCP, and x402.


  The Loreto catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Loreto''s developer surface includes authentication, documentation, pricing, engineering blog, and 26 more developer resources.'
plans:
- name: Loreto Plans Pricing
  plan_count: 3
  slug: loreto-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: Loreto Rate Limits
  slug: loreto-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Loreto API Rules
  rule_count: 48
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 6
  slug: loreto-io-rules
score:
  band: developing
  composite: 47.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.22
  coverage:
    artifact_dirs: 24
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 69.0
    developer_ergonomics: 32.0
    discoverability: 80.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 69.2
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Loreto Authentication
  slug: loreto-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Loreto Domain Security
  slug: loreto-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Loreto Vulnerability Disclosure
  slug: loreto-io-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: buy-repository-harness
  slug: loreto-io-buy-repository-harness
  url: https://artifacts.apis.io/loreto-io/skills/loreto-io-buy-repository-harness.md
- name: find-african-fine-dining
  slug: loreto-io-find-african-fine-dining
  url: https://artifacts.apis.io/loreto-io/skills/loreto-io-find-african-fine-dining.md
slug: loreto-io
tags:
- Agent Skills
- AI Coding Agents
- Claude Code
- MCP
- x402
- Developer Tools
- Restaurant
- Africa
website: https://loreto.io/
---
