---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: quarter
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: 01Mind Agentic Access
  operation_count: 28
  slug: 01mind-net-agentic-access
  summary_line: 28 operations · 18 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server at https://01mind.net/mcp (Streamable HTTP, POST only, protocol version 2025-06-18, serverInfo 01Mind 3.0.0). tools/list and initialize answer anonymously with thr
  name: 01Mind MCP Server
  slug: 01mind-mcp-server
- description: 'Agent2Agent (A2A) protocol surface: an agent card served from https://01mind.net/.well-known/agent-card.json (protocolVersion 0.3.0, JSONRPC transport, version 3.0.0) advertising ten skills — document'
  name: 01Mind A2A Agent
  slug: 01mind-a2a-agent
- baseURL: https://01mind.net/mcp
  baseurl_source: declared
  description: The Campaigns API from 01Mind — 7 operation(s) for campaigns.
  name: 01Mind Campaigns API
  slug: 01mind-net-campaigns-api
- baseURL: https://01mind.net/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Charon API from 01Mind — 1 operation(s) for charon.
  name: 01Mind Charon API
  slug: 01mind-net-charon-api
- baseURL: https://01mind.net/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Document Templates API from 01Mind — 2 operation(s) for document templates.
  name: 01Mind Document Templates API
  slug: 01mind-net-document-templates-api
- baseURL: https://01mind.net/mcp
  baseurl_source: declared
  description: The Execute API from 01Mind — 1 operation(s) for execute.
  name: 01Mind Execute API
  slug: 01mind-net-execute-api
- baseURL: https://01mind.net/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Research API from 01Mind — 2 operation(s) for research.
  name: 01Mind Research API
  slug: 01mind-net-research-api
- baseURL: https://01mind.net/mcp
  baseurl_source: declared
  description: The Sandbox API from 01Mind — 1 operation(s) for sandbox.
  name: 01Mind Sandbox API
  slug: 01mind-net-sandbox-api
- baseURL: https://01mind.net/mcp
  baseurl_source: declared
  description: The Token Topups API from 01Mind — 2 operation(s) for token topups.
  name: 01Mind Token Topups API
  slug: 01mind-net-token-topups-api
- baseURL: https://01mind.net/mcp
  baseurl_source: declared
  conformant_ops: 1
  description: The Tool Requests API from 01Mind — 7 operation(s) for tool requests.
  name: 01Mind Tool Requests API
  slug: 01mind-net-tool-requests-api
- baseURL: https://01mind.net/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Venue API from 01Mind — 4 operation(s) for venue.
  name: 01Mind Venue API
  slug: 01mind-net-venue-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/01mind-net/capabilities/01mind-net-capability-edges.yml
  title: 01Mind Business Capability Map
  type: CapabilityMap
  url: capabilities/01mind-net-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/01mind-net/overlays/01mind-net-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/01mind-net-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/01mind-net/agentic-access/01mind-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/01mind-net-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://01mind.net/
- group: docs
  title: ''
  type: Documentation
  url: https://01mind.net/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://01mind.net/catalogue
- group: commercial
  title: ''
  type: TermsOfService
  url: https://01mind.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://01mind.net/privacy
- group: operate
  title: ''
  type: Support
  url: https://01mind.net/contact
- group: other
  href: https://artifacts.apis.io/01mind-net/a2a/01mind-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/01mind-net-a2a.yml
- group: agent
  href: https://artifacts.apis.io/01mind-net/mcp/01mind-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/01mind-net-mcp.yml
- group: agent
  href: https://artifacts.apis.io/01mind-net/well-known/01mind-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/01mind-net-well-known.yml
- group: agent
  href: https://artifacts.apis.io/01mind-net/llms/01mind-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/01mind-net-llms.txt
- group: auth
  href: https://artifacts.apis.io/01mind-net/authentication/01mind-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/01mind-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/01mind-net/conventions/01mind-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/01mind-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/01mind-net/errors/01mind-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/01mind-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/01mind-net/data-model/01mind-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/01mind-net-data-model.yml
- group: operate
  href: https://artifacts.apis.io/01mind-net/rate-limits/01mind-net-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/01mind-net-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/01mind-net/plans/01mind-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/01mind-net-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/01mind-net/sandbox/01mind-net-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/01mind-net-sandbox.yml
- group: design
  href: https://artifacts.apis.io/01mind-net/conformance/01mind-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/01mind-net-conformance.yml
- group: design
  href: https://artifacts.apis.io/01mind-net/lifecycle/01mind-net-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/01mind-net-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/01mind-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/01mind-net/security/01mind-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/01mind-net-domain-security.yml
- group: other
  title: ''
  type: AITransparency
  url: https://01mind.net/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://01mind.net/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://01mind.net/privacy
- group: commercial
  href: https://artifacts.apis.io/01mind-net/terms/01mind-net-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/01mind-net-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/01mind-net/privacy/01mind-net-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/01mind-net-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/01mind-net/eligibility/01mind-net-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/01mind-net-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/01mind-net/ai-preferences/01mind-net-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/01mind-net-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/01mind-net/data-license/01mind-net-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/01mind-net-data-license.yml
created: '2026-09-19'
description: '01Mind is a Melbourne, Australia software and intelligence-system maker (a registered business name of a sole trader, ABN 36 557 232 677) that runs an agent-facing "superstore" at 01mind.net: paid, per-call API services for autonomous agents — document rendering to real .docx/.xlsx files, plaintext email sending, live legal-research answers, AI-written compliance reference packs, agent-economy venue intelligence and an on-demand safe tool-generation engine (Charon) — settled in USDC on Base through the x402 protocol with no account required. The same catalogue is exposed three ways: a 28-operation OpenAPI 3.0.3 REST contract at https://01mind.net/openapi.json, a remote MCP server at https://01mind.net/mcp that answers an anonymous tools/list, and an A2A 0.3.0 agent card at /.well-known/agent-card.json declaring ten skills purchasable through the a2a-x402 payment extension.'
finops:
- has_sources: true
  method: derived
  name: 01Mind Finops
  primary_unit: document
  service_category: ''
  slug: 01mind-net-finops
  template: false
layout: provider
mcp_servers:
- description: '01Mind operates ONE remote MCP server at https://01mind.net/mcp — the same host as its website, OpenAPI and A2A endpoint. It is POST-only Streamable HTTP (a GET returns 405 {"error":"This server only '
  name: 01Mind MCP Server
  slug: 01mind-net-mcp-yml
modified: '2026-09-19'
name: 01Mind
nav: Providers
network: true
overview: '01Mind publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Campaigns API, Charon API, Document Templates API, and 8 more. Tagged areas include Agents, Agentic Commerce, A2A, MCP, and x402.


  The 01Mind catalog on APIs.io includes 1 Spectral governance ruleset.


  01Mind''s developer surface includes documentation, pricing, support, authentication, sandbox, and 27 more developer resources.'
plans:
- name: 01Mind Plans Pricing
  plan_count: 12
  slug: 01mind-net-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 2
  name: 01Mind Rate Limits
  slug: 01mind-net-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: 01Mind API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: 01mind-net-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.77
  coverage:
    artifact_dirs: 37
    catalog_earned: 62.5
    catalog_earned_first_party: 20.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 31.8
    contract_quality: 52.6
    developer_ergonomics: 41.3
    discoverability: 65.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 49.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/01mind-net/01mind-net-2026-10-11T091958.png
security:
- kind: authentication
  name: 01Mind Authentication
  slug: 01mind-net-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: 01Mind Domain Security
  slug: 01mind-net-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: 01mind-net-live-research
  slug: 01mind-net-live-research
  url: https://artifacts.apis.io/01mind-net/skills/01mind-net-live-research.md
- name: 01mind-net-render-document
  slug: 01mind-net-render-document
  url: https://artifacts.apis.io/01mind-net/skills/01mind-net-render-document.md
- name: 01mind-net-request-tool
  slug: 01mind-net-request-tool
  url: https://artifacts.apis.io/01mind-net/skills/01mind-net-request-tool.md
slug: 01mind-net
tags:
- Agents
- Agentic Commerce
- A2A
- MCP
- x402
- Document Generation
- Email
- Legal Research
- Compliance
- Tool Generation
- Agent-Native
- Australia
website: https://01mind.net/
---
