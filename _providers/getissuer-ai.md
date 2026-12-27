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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: na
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
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Allooloo Issuer Agentic Access
  operation_count: 7
  slug: getissuer-ai-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 2
apis:
- baseURL: https://agent.getissuer.ai
  baseurl_source: declared
  description: The Events API from Allooloo Issuer, for events.
  name: Allooloo Issuer Events API
  slug: getissuer-ai-events-api
- baseURL: https://agent.getissuer.ai
  baseurl_source: declared
  description: The Facts.json API from Allooloo Issuer, for facts.json.
  name: Allooloo Issuer Facts.json API
  slug: getissuer-ai-facts-json-api
- baseURL: https://agent.getissuer.ai
  baseurl_source: declared
  description: The Llms.txt API from Allooloo Issuer, for llms.txt.
  name: Allooloo Issuer Llms.txt API
  slug: getissuer-ai-llms-txt-api
- baseURL: https://agent.getissuer.ai
  baseurl_source: declared
  description: The Mcp API from Allooloo Issuer, for mcp.
  name: Allooloo Issuer MCP API
  slug: getissuer-ai-mcp-api
- baseURL: https://agent.getissuer.ai
  baseurl_source: declared
  description: The Nodes.json API from Allooloo Issuer, for nodes.json.
  name: Allooloo Issuer Nodes.json API
  slug: getissuer-ai-nodes-json-api
- baseURL: https://agent.getissuer.ai
  baseurl_source: declared
  description: The Record API from Allooloo Issuer, for record.
  name: Allooloo Issuer Record API
  slug: getissuer-ai-record-api
- baseURL: https://agent.getissuer.ai
  baseurl_source: declared
  description: The .well Known API from Allooloo Issuer, for .well known.
  name: Allooloo Issuer .well Known API
  slug: getissuer-ai-well-known-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/getissuer-ai/mcp/getissuer-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getissuer-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getissuer-ai/agentic-access/getissuer-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getissuer-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/getissuer-ai/rate-limits/getissuer-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getissuer-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getissuer-ai/plans/getissuer-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getissuer-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getissuer-ai/rules/getissuer-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/getissuer-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/getissuer-ai/conventions/getissuer-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getissuer-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://allooloo.io/security
- group: auth
  href: https://artifacts.apis.io/getissuer-ai/authentication/getissuer-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getissuer-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getissuer-ai/scopes/getissuer-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/getissuer-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/getissuer-ai/lifecycle/getissuer-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getissuer-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getissuer-ai/errors/getissuer-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getissuer-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getissuer-ai/conformance/getissuer-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getissuer-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/getissuer-ai/overlays/getissuer-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getissuer-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/getissuer-ai/llms/getissuer-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getissuer-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/getissuer-ai/a2a/getissuer-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getissuer-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/getissuer-ai/well-known/getissuer-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getissuer-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/getissuer-ai/well-known/getissuer-ai-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getissuer-ai-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/getissuer-ai/well-known/getissuer-ai-br-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getissuer-ai-br-security.txt
- group: auth
  href: https://artifacts.apis.io/getissuer-ai/well-known/getissuer-ai-bm-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getissuer-ai-bm-security.txt
- group: auth
  href: https://artifacts.apis.io/getissuer-ai/well-known/getissuer-ai-be-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getissuer-ai-be-security.txt
- group: auth
  href: https://artifacts.apis.io/getissuer-ai/well-known/getissuer-ai-au-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getissuer-ai-au-security.txt
- group: auth
  href: https://artifacts.apis.io/getissuer-ai/well-known/getissuer-ai-at-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getissuer-ai-at-security.txt
- group: auth
  href: https://artifacts.apis.io/getissuer-ai/well-known/getissuer-ai-allooloo-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getissuer-ai-allooloo-io-security.txt
- group: auth
  href: https://artifacts.apis.io/getissuer-ai/well-known/getissuer-ai-agent-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getissuer-ai-agent-security.txt
- group: auth
  href: https://artifacts.apis.io/getissuer-ai/well-known/getissuer-ai-ae-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getissuer-ai-ae-security.txt
- group: agent
  href: https://artifacts.apis.io/getissuer-ai/well-known/getissuer-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getissuer-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/getissuer-ai/hosts/getissuer-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/getissuer-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/getissuer-ai/vendors/getissuer-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/getissuer-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getissuer-ai/security/getissuer-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getissuer-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getissuer-ai/security/getissuer-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getissuer-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getissuer.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://getissuer.ai/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/allooloo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://allooloo.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://allooloo.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://allooloo.io/support
- group: commercial
  title: ''
  type: Pricing
  url: https://allooloo.ai/x402/pricing.json
- group: other
  title: ''
  type: DataResidency
  url: https://getissuer.ai/docs
created: '2026-12-24'
description: 'Issuer (getissuer.ai) is Allooloo Technologies Corp.''s capital markets issuer-record service for AI agents: a public, read-only MCP router that resolves a listed company by ticker, ISIN or LEI and forwards to the regional node in the issuer''s home market, returning a sourced, dated and EdDSA-signed record, its disclosure events and its ACM-68000 trading signal (TRADING, HALTED, NOT ON THE REGISTER, READ THE FILING). Public routes need no account; paid reads settle per call over x402 on Base. Allooloo is based in Vancouver, Canada and London, UK.'
image: https://getissuer.ai/icon-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.getissuer.ai over streamable HTTP; 12 tools listed.
  name: Allooloo Issuer MCP Server
  slug: getissuer
modified: '2026-12-24'
name: Allooloo Issuer
nav: Providers
network: true
overview: 'Allooloo Issuer publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Events API, Facts.json API, Llms.txt API, and 4 more. Tagged areas include Company, Capital Markets, Financial Data, MCP, and AI Agents.


  The Allooloo Issuer catalog on APIs.io includes 1 Spectral governance ruleset.


  Allooloo Issuer''s developer surface includes authentication, documentation, support, pricing, and 34 more developer resources.'
plans:
- name: Allooloo Issuer Plans Pricing
  plan_count: 1
  slug: getissuer-ai-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: Allooloo Issuer Rate Limits
  slug: getissuer-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Allooloo Issuer API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: getissuer-ai-rules
scopes:
- name: Allooloo Issuer Scopes
  scope_count: 3
  slug: getissuer-ai-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.32
      facet: regulatory
      mean: 15.1
      score: 43.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.34
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.5
    catalog_earned_first_party: 16.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 52.3
    developer_ergonomics: 25.6
    discoverability: 85.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Allooloo Issuer Authentication
  slug: getissuer-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Allooloo Issuer Domain Security
  slug: getissuer-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: Allooloo Issuer Vulnerability Disclosure
  slug: getissuer-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: getissuer-ai
tags:
- Company
- Capital Markets
- Financial Data
- MCP
- AI Agents
- Issuer Data
- x402
- Know Your Product
website: https://getissuer.ai/
---
