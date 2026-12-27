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
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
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
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Sanctions AI Agentic Access
  operation_count: 6
  slug: sanctionsai-dev-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL: https://sanctionsai.dev
  baseurl_source: declared
  description: The Dashboard API from Sanctions AI — 1 operation(s) for dashboard.
  name: Sanctions AI Dashboard API
  slug: sanctionsai-dev-dashboard-api
- baseURL: https://sanctionsai.dev
  baseurl_source: declared
  description: The Health API from Sanctions AI — 1 operation(s) for health.
  name: Sanctions AI Health API
  slug: sanctionsai-dev-health-api
- baseURL: https://sanctionsai.dev
  baseurl_source: declared
  description: The Kya API from Sanctions AI — 1 operation(s) for kya.
  name: Sanctions AI Kya API
  slug: sanctionsai-dev-kya-api
- baseURL: https://sanctionsai.dev
  baseurl_source: declared
  description: The Risk API from Sanctions AI — 1 operation(s) for risk.
  name: Sanctions AI Risk API
  slug: sanctionsai-dev-risk-api
- baseURL: https://sanctionsai.dev
  baseurl_source: declared
  description: The Sanctions API from Sanctions AI — 2 operation(s) for sanctions.
  name: Sanctions AI Sanctions API
  slug: sanctionsai-dev-sanctions-api
- baseURL: https://sanctionsai.dev
  baseurl_source: declared
  description: The x402 API from Sanctions AI — 1 operation(s) for x402.
  name: Sanctions AI X402 API
  slug: sanctionsai-dev-x402-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/sanctionsai-dev/capabilities/sanctionsai-dev-capability-edges.yml
  title: Sanctions AI Business Capability Map
  type: CapabilityMap
  url: capabilities/sanctionsai-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sanctionsai-dev/agentic-access/sanctionsai-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sanctionsai-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sanctionsai-dev/plans/sanctionsai-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sanctionsai-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sanctionsai-dev/rules/sanctionsai-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/sanctionsai-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/sanctionsai-dev/vocabulary/sanctionsai-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sanctionsai-dev-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/sanctionsai-dev/security/sanctionsai-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sanctionsai-dev-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/sanctionsai-dev/errors/sanctionsai-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sanctionsai-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sanctionsai-dev/conformance/sanctionsai-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sanctionsai-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sanctionsai-dev/llms/sanctionsai-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sanctionsai-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/sanctionsai-dev/a2a/sanctionsai-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sanctionsai-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/sanctionsai-dev/mcp/sanctionsai-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sanctionsai-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sanctionsai-dev/mcp/sanctionsai-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sanctionsai-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sanctionsai-dev/well-known/sanctionsai-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sanctionsai-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/sanctionsai-dev/well-known/sanctionsai-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sanctionsai-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/sanctionsai-dev/hosts/sanctionsai-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sanctionsai-dev-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://sanctionsai.dev/checkout/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sanctionsai.dev/for/developers
- group: auth
  href: https://artifacts.apis.io/sanctionsai-dev/authentication/sanctionsai-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sanctionsai-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sanctionsai-dev/security/sanctionsai-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sanctionsai-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sanctionsai-dev/security/sanctionsai-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sanctionsai-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sanctionsai.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://sanctionsai.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://sanctionsai.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://sanctionsai.dev/docs
- group: operate
  title: ''
  type: Support
  url: https://sanctionsai.dev/faq
- group: company
  title: ''
  type: Blog
  url: https://sanctionsai.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kindrat86/agentmail
- group: commercial
  title: ''
  type: Pricing
  url: https://sanctionsai.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sanctionsai.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sanctionsai.dev/privacy
created: '2026-11-23'
description: Sanctions AI provides an OFAC sanctions screening API tailored for autonomous AI agents handling payments. By making a single HTTP call before each transaction, developers can instantly verify whether a wallet is on the sanctions list, covering 947 crypto wallets, 19,218 SDN names, and 16 jurisdictions. The service offers a free tier with 5 checks per day and paid plans starting at $19/month or $0.05 per check via x402. It is MIT‑licensed, self‑hostable, and integrates with popular agent frameworks like LangChain, Claude Code, and Cursor.
image: https://sanctionsai.dev/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at sanctionsai.dev.
  name: Sanctions AI MCP Server
  slug: sanctionsai-dev-mcp-yml
modified: '2026-11-23'
name: Sanctions AI
nav: Providers
network: true
overview: 'Sanctions AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Dashboard API, Health API, Kya API, and 3 more. Tagged areas include Company, Artificial Intelligence, Payments, Compliance, and OFAC.


  The Sanctions AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Sanctions AI''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: Sanctions AI Plans Pricing
  plan_count: 3
  slug: sanctionsai-dev-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Sanctions AI API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: sanctionsai-dev-rules
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 19.5
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.84
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 51.2
    developer_ergonomics: 55.8
    discoverability: 86.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sanctions AI Authentication
  slug: sanctionsai-dev-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Sanctions AI Domain Security
  slug: sanctionsai-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sanctions AI Vulnerability Disclosure
  slug: sanctionsai-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sanctionsai-dev
tags:
- Company
- Artificial Intelligence
- Payments
- Compliance
- OFAC
- Screening
website: https://sanctionsai.dev/
---
