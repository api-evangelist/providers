---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: nwsppr Agentic Access
  operation_count: 5
  slug: nwsppr-ai-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- description: Remote MCP servers over streamable HTTP. https://mcp.nwsppr.ai/mcp reads a company's own ranked paper with read-only tools after a person at the company approves an OAuth 2.1 connection; https://mcp.n
  name: nwsppr MCP Server
  slug: nwsppr-mcp-server
- description: A2A JSON-RPC agent that answers questions about today's top industry stories and explains how a person gets a paper built for their own company.
  name: nwsppr A2A Agent
  slug: nwsppr-a2a-agent
- baseURL: https://www.nwsppr.ai
  baseurl_source: declared
  description: The Agents API from nwsppr, for agents.
  name: nwsppr Agents API
  slug: nwsppr-ai-agents-api
- baseURL: https://www.nwsppr.ai
  baseurl_source: declared
  description: The Nwsppr API For AI Agents API from nwsppr, for nwsppr api for ai agents.
  name: nwsppr Nwsppr API For AI Agents API
  slug: nwsppr-ai-nwsppr-api-for-ai-agents-api
- baseURL: https://www.nwsppr.ai
  baseurl_source: declared
  description: The Pricing.json API from nwsppr, for pricing.json.
  name: nwsppr Pricing.json API
  slug: nwsppr-ai-pricing-json-api
- baseURL: https://www.nwsppr.ai
  baseurl_source: declared
  description: The Stories API from nwsppr, for stories.
  name: nwsppr Stories API
  slug: nwsppr-ai-stories-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/nwsppr-ai/agentic-access/nwsppr-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nwsppr-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nwsppr-ai/plans/nwsppr-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nwsppr-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nwsppr-ai/rules/nwsppr-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/nwsppr-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/nwsppr-ai/json-ld/nwsppr-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nwsppr-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/nwsppr-ai/vocabulary/nwsppr-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nwsppr-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nwsppr-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nwsppr-ai/data-model/nwsppr-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nwsppr-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/nwsppr-ai/conventions/nwsppr-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nwsppr-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nwsppr-ai/authentication/nwsppr-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nwsppr-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nwsppr-ai/scopes/nwsppr-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nwsppr-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/nwsppr-ai/lifecycle/nwsppr-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nwsppr-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nwsppr-ai/errors/nwsppr-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nwsppr-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nwsppr-ai/conformance/nwsppr-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nwsppr-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nwsppr-ai/llms/nwsppr-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nwsppr-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/nwsppr-ai/a2a/nwsppr-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nwsppr-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/nwsppr-ai/mcp/nwsppr-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/nwsppr-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nwsppr-ai/mcp/nwsppr-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nwsppr-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nwsppr-ai/well-known/nwsppr-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nwsppr-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/nwsppr-ai/hosts/nwsppr-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nwsppr-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/nwsppr-ai/vendors/nwsppr-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nwsppr-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nwsppr.ai/
- group: auth
  title: ''
  type: Security
  url: https://www.nwsppr.ai/security
- group: auth
  href: https://artifacts.apis.io/nwsppr-ai/security/nwsppr-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nwsppr-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nwsppr.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.nwsppr.ai/agents
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nwsppr.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nwsppr.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nwsppr.ai/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.nwsppr.ai/signup
- group: company
  title: ''
  type: About
  url: https://www.nwsppr.ai/about
- group: other
  title: ''
  type: APICatalog
  url: https://www.nwsppr.ai/.well-known/api-catalog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.nwsppr.ai/privacy
created: '2026-12-24'
description: 'nwsppr is a daily newspaper written for one company''s marketing team: it reads trade press, company and platform newsrooms, regulators and news and research services, ranks every story for that company''s competitors, products, customers and topics, and explains why each one matters. It is built for AI agents as well as people: a free JSON endpoint and a no-sign-in MCP server return today''s top industry stories and start a signup, a pay-per-call x402 endpoint sells deeper story pulls in USDC, an A2A agent answers industry-news questions, and an OAuth 2.1 MCP server gives an approved assistant read-only access to a company''s own ranked paper.'
image: https://www.nwsppr.ai/opengraph-image.png?opengraph-image.00xepr-_hl4gm.png
json_schemas:
- name: Stories
  property_count: 5
  slug: nwsppr-ai-stories
jsonld:
- class_count: 2
  name: Nwsppr Ai Context
  property_count: 11
  slug: nwsppr-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.nwsppr.ai over streamable HTTP requiring OAuth; 8 tools listed.
  name: nwsppr MCP servers
  slug: nwsppr
modified: '2026-12-24'
name: nwsppr
nav: Providers
network: true
overview: 'nwsppr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Agents API, Nwsppr API For AI Agents API, Pricing.json API, and 3 more. Tagged areas include Company, News, Media Monitoring, Competitive Intelligence, and Marketing.


  The nwsppr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  nwsppr''s developer surface includes authentication, documentation, pricing, signup flow, and 28 more developer resources.'
plans:
- name: nwsppr Plans Pricing
  plan_count: 4
  slug: nwsppr-ai-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: nwsppr Rate Limits
  slug: nwsppr-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: nwsppr API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: nwsppr-ai-rules
scopes:
- name: nwsppr Scopes
  scope_count: 1
  slug: nwsppr-ai-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.48
      facet: regulatory
      mean: 15.1
      score: 38.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.75
  coverage:
    artifact_dirs: 27
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 63.3
    developer_ergonomics: 27.9
    discoverability: 85.0
    operational_transparency: 23.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: nwsppr Authentication
  slug: nwsppr-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: nwsppr Domain Security
  slug: nwsppr-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 4
skills:
- name: buy-stories-x402
  slug: nwsppr-ai-buy-stories-x402
  url: https://artifacts.apis.io/nwsppr-ai/skills/nwsppr-ai-buy-stories-x402.md
- name: read-company-paper
  slug: nwsppr-ai-read-company-paper
  url: https://artifacts.apis.io/nwsppr-ai/skills/nwsppr-ai-read-company-paper.md
- name: start-company-paper
  slug: nwsppr-ai-start-company-paper
  url: https://artifacts.apis.io/nwsppr-ai/skills/nwsppr-ai-start-company-paper.md
- name: todays-industry-news
  slug: nwsppr-ai-todays-industry-news
  url: https://artifacts.apis.io/nwsppr-ai/skills/nwsppr-ai-todays-industry-news.md
slug: nwsppr-ai
tags:
- Company
- News
- Media Monitoring
- Competitive Intelligence
- Marketing
- MCP
- x402
- AI Agents
website: https://nwsppr.ai/
---
