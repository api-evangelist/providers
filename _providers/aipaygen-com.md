---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 188
  human_in_the_loop: 1
  name: AIPayGen Agentic Access
  operation_count: 416
  slug: aipaygen-com-agentic-access
  summary_line: 416 operations · 188 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://aipaygen.com
  baseurl_source: declared
  description: HTTP surface for AIPayGen's pay-per-call agent tools, key issuance, balance, plans and the tool catalog, described by a published OpenAPI 3.1 contract.
  name: AIPayGen API
  slug: aipaygen-api
- description: Remote Model Context Protocol server exposing the same AIPayGen tools plus pricing, key-creation and balance helpers to MCP clients.
  name: AIPayGen MCP Server
  slug: aipaygen-mcp
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/aipaygen-com/agentic-access/aipaygen-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aipaygen-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/aipaygen-com/plans/aipaygen-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aipaygen-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aipaygen-com/rules/aipaygen-com-rules.yml
  title: ''
  type: Spectral
  url: rules/aipaygen-com-rules.yml
- group: design
  href: https://artifacts.apis.io/aipaygen-com/vocabulary/aipaygen-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aipaygen-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aipaygen-com/errors/aipaygen-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aipaygen-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aipaygen-com/conformance/aipaygen-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aipaygen-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aipaygen-com/llms/aipaygen-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aipaygen-com-llms.txt
- group: other
  href: https://artifacts.apis.io/aipaygen-com/a2a/aipaygen-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/aipaygen-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/aipaygen-com/mcp/aipaygen-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aipaygen-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/aipaygen-com/well-known/aipaygen-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aipaygen-com-security.txt
- group: auth
  href: https://artifacts.apis.io/aipaygen-com/well-known/aipaygen-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aipaygen-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/aipaygen-com/well-known/aipaygen-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aipaygen-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/aipaygen-com/hosts/aipaygen-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aipaygen-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aipaygen-com/vendors/aipaygen-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aipaygen-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://aipaygen.com/status
- group: auth
  title: ''
  type: Security
  url: https://aipaygen.com/security
- group: auth
  href: https://artifacts.apis.io/aipaygen-com/authentication/aipaygen-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aipaygen-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aipaygen-com/security/aipaygen-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aipaygen-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aipaygen-com/security/aipaygen-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aipaygen-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aipaygen.com
- group: docs
  title: ''
  type: Documentation
  url: https://aipaygen.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://aipaygen.com/ai-crawlers/sites/reference
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aipaygen.com/ai-crawlers/sites/developer
- group: start
  title: ''
  type: GettingStarted
  url: https://aipaygen.com/start
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Damien829/pay-per-crawl
- group: start
  title: ''
  type: Login
  url: https://aipaygen.com/pay-per-crawl/my-sites
- group: company
  title: ''
  type: Newsroom
  url: https://aipaygen.com/press
- group: commercial
  title: ''
  type: Pricing
  url: https://aipaygen.com/billing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aipaygen.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aipaygen.com/terms
- group: operate
  title: ''
  type: ChangeLog
  url: https://aipaygen.com/changelog
created: '2026-12-16'
description: 'AIPayGen sells pay-per-call tools for AI agents, callable over HTTP or the Model Context Protocol: web and company intelligence, AI text and media generation, crypto and reference data, plus a marketplace search across third-party APIs and agent resources. Callers authenticate with a bearer API key (a free trial key needs no card) or pay per call with x402, and can buy monthly plans with hourly, daily and weekly allowances.'
image: https://aipaygen.com/og/home.v1.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at aipaygen.com requiring an API key; 108 tools listed.
  name: AIPayGen MCP Server
  slug: aipaygen-mcp-server
modified: '2026-12-16'
name: AIPayGen
nav: Providers
network: true
overview: 'AIPayGen publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company, AI Agents, MCP, Pay-per-call, and x402.


  The AIPayGen catalog on APIs.io includes 1 Spectral governance ruleset.


  AIPayGen''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, changelog, and 25 more developer resources.'
plans:
- name: AIPayGen Plans Pricing
  plan_count: 3
  slug: aipaygen-com-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: AIPayGen API Rules
  rule_count: 47
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 7
  slug: aipaygen-com-rules
score:
  band: strong
  composite: 55.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 15.1
      score: 31.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.19
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 57.8
    developer_ergonomics: 48.8
    discoverability: 86.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AIPayGen Authentication
  slug: aipaygen-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AIPayGen Domain Security
  slug: aipaygen-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AIPayGen Vulnerability Disclosure
  slug: aipaygen-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: aipaygen-com
tags:
- Company
- AI Agents
- MCP
- Pay-per-call
- x402
- Web Intelligence
- Marketplace
website: https://aipaygen.com
---
