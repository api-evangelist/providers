---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: mdapi.io Agentic Access
  operation_count: 32
  slug: mdapi-io-agentic-access
  summary_line: 32 operations · 8 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server exposing the convert tool over the same conversion core as the REST API.
  name: mdapi.io MCP Server
  slug: mdapi-io-mcp
- baseURL: https://mdapi.io
  baseurl_source: declared
  description: The A2a API from mdapi.io, for a2a.
  name: mdapi.io A2a API
  slug: mdapi-io-a2a-api
- baseURL: https://mdapi.io
  baseurl_source: declared
  description: The About API from mdapi.io, for about.
  name: mdapi.io About API
  slug: mdapi-io-about-api
- baseURL: https://mdapi.io
  baseurl_source: declared
  description: The Acp API from mdapi.io, for acp.
  name: mdapi.io Acp API
  slug: mdapi-io-acp-api
- baseURL: https://mdapi.io
  baseurl_source: declared
  description: The Health API from mdapi.io, for health.
  name: mdapi.io Health API
  slug: mdapi-io-health-api
- baseURL: https://mdapi.io
  baseurl_source: declared
  description: The Llms Full.txt API from mdapi.io, for llms full.txt.
  name: mdapi.io Llms Full.txt API
  slug: mdapi-io-llms-full-txt-api
- baseURL: https://mdapi.io
  baseurl_source: declared
  description: The Llms.txt API from mdapi.io, for llms.txt.
  name: mdapi.io Llms.txt API
  slug: mdapi-io-llms-txt-api
- baseURL: https://mdapi.io
  baseurl_source: declared
  description: The Mcp API from mdapi.io, for mcp.
  name: mdapi.io MCP API
  slug: mdapi-io-mcp-api
- baseURL: https://mdapi.io
  baseurl_source: declared
  description: 'The Mdapi.io Minimal Data API I/O: A Content Transformation Layer Primitive For AI Systems. API from mdapi.io, for mdapi.io minimal data api i/o: a content transformation layer primitive for ai system'
  name: 'mdapi.io Mdapi.io Minimal Data API I/O: A Content Transformation Layer Primitive For AI Systems. API'
  slug: mdapi-io-mdapi-io-minimal-data-api-i-o-a-content-transformation-layer-primitive-for-ai-systems-api
- baseURL: https://mdapi.io
  baseurl_source: declared
  description: The Models API from mdapi.io, for models.
  name: mdapi.io Models API
  slug: mdapi-io-models-api
- baseURL: https://mdapi.io
  baseurl_source: declared
  description: The Responses API from mdapi.io, for responses.
  name: mdapi.io Responses API
  slug: mdapi-io-responses-api
- baseURL: https://mdapi.io
  baseurl_source: declared
  description: The Result API from mdapi.io, for result.
  name: mdapi.io Result API
  slug: mdapi-io-result-api
- baseURL: https://mdapi.io
  baseurl_source: declared
  description: The Token API from mdapi.io, for token.
  name: mdapi.io Token API
  slug: mdapi-io-token-api
- baseURL: https://mdapi.io
  baseurl_source: declared
  description: The .well Known API from mdapi.io, for .well known.
  name: mdapi.io .well Known API
  slug: mdapi-io-well-known-api
- baseURL: https://mdapi.io
  baseurl_source: declared
  description: The Chat Completions API from mdapi.io, for chat completions.
  name: mdapi.io Chat Completions API
  slug: mdapi-io-chat-completions-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/mdapi-io/agentic-access/mdapi-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mdapi-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mdapi-io/rate-limits/mdapi-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mdapi-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mdapi-io/plans/mdapi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mdapi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mdapi-io/rules/mdapi-io-rules.yml
  title: ''
  type: Spectral
  url: rules/mdapi-io-rules.yml
- group: design
  href: https://artifacts.apis.io/mdapi-io/json-ld/mdapi-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mdapi-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/mdapi-io/vocabulary/mdapi-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mdapi-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mdapi-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mdapi-io/data-model/mdapi-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mdapi-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/mdapi-io/conventions/mdapi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mdapi-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/mdapi-io/sandbox/mdapi-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mdapi-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/mdapi-io/security/mdapi-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mdapi-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/mdapi-io/lifecycle/mdapi-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mdapi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mdapi-io/errors/mdapi-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mdapi-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mdapi-io/conformance/mdapi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mdapi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mdapi-io/llms/mdapi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mdapi-io-llms.txt
- group: other
  href: https://artifacts.apis.io/mdapi-io/a2a/mdapi-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mdapi-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/mdapi-io/mcp/mdapi-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/mdapi-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mdapi-io/mcp/mdapi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mdapi-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mdapi-io/well-known/mdapi-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mdapi-io-security.txt
- group: agent
  href: https://artifacts.apis.io/mdapi-io/well-known/mdapi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mdapi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mdapi-io/hosts/mdapi-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mdapi-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/mdapi-io/vendors/mdapi-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mdapi-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mdapi-io/authentication/mdapi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mdapi-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mdapi-io/security/mdapi-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mdapi-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mdapi-io/security/mdapi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mdapi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mdapi.io/
- group: docs
  title: ''
  type: Documentation
  url: https://mdapi.io/docs
- group: company
  title: ''
  type: Blog
  url: https://mdapi.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mdapiio/mdapi.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mdapi.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mdapi.io/docs/tiers
- group: operate
  title: ''
  type: Support
  url: https://mdapi.io/contact
created: '2026-12-25'
description: 'mdapi.io (Minimal Data API I/O) is a content transformation service for AI systems that converts files and webpages into AI-ready Markdown and structured data, optimized for LLM token efficiency. One conversion core is exposed over REST, a remote MCP server, A2A, ACP and OpenAI-compatible chat/responses endpoints. There are no accounts: a free testing tier runs native conversions within a daily allowance, and paid stages (prompt, schema, OCR, browser render) are paid per conversion in stablecoins via x402 bearer tokens.'
image: https://mdapi.io/favicon.svg
jsonld:
- class_count: 6
  name: Mdapi Io Context
  property_count: 22
  slug: mdapi-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mdapi.io over streamable HTTP; 1 tool listed.
  name: mdapi.io MCP server
  slug: mdapi-io-mcp-server
modified: '2026-12-25'
name: mdapi.io
nav: Providers
network: true
overview: 'mdapi.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including A2a API, About API, Acp API, and 12 more. Tagged areas include Company, Document Conversion, Markdown, Artificial Intelligence, and MCP.


  The mdapi.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  mdapi.io''s developer surface includes sandbox, authentication, documentation, engineering blog, pricing, support, and 26 more developer resources.'
plans:
- name: mdapi.io Plans Pricing
  plan_count: 2
  slug: mdapi-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: mdapi.io Rate Limits
  slug: mdapi-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: mdapi.io API Rules
  rule_count: 47
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 6
  slug: mdapi-io-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.27
  coverage:
    artifact_dirs: 26
    catalog_earned: 69.8
    catalog_earned_first_party: 16.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 69.5
    developer_ergonomics: 36.6
    discoverability: 85.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: mdapi.io Authentication
  slug: mdapi-io-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: mdapi.io Domain Security
  slug: mdapi-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: mdapi.io Vulnerability Disclosure
  slug: mdapi-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: convert-document
  slug: mdapi-io-convert-document
  url: https://artifacts.apis.io/mdapi-io/skills/mdapi-io-convert-document.md
slug: mdapi-io
tags:
- Company
- Document Conversion
- Markdown
- Artificial Intelligence
- MCP
- x402
- Agents
- LLM
website: https://mdapi.io/
---
