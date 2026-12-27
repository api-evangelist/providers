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
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: AGENTUM Agentic Access
  operation_count: 7
  slug: agentum-lat-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 2
apis:
- description: 'Agent2Agent (A2A) protocol surface of AGENTUM Business: an agent card at https://business.agentum.lat/.well-known/agent-card.json (A2A 1.0 shape — supportedInterfaces with protocolBinding JSONRPC and '
  name: AGENTUM Business A2A Agent
  slug: business-a2a-agent
- baseURL: https://agentum.lat
  baseurl_source: contract
  description: The Business Intelligence API from AGENTUM — 1 operation(s) for business intelligence.
  name: AGENTUM Business Intelligence API
  slug: agentum-lat-business-intelligence-api
- baseURL: https://business.agentum.lat
  baseurl_source: declared
  description: The Company Intelligence API from AGENTUM — 2 operation(s) for company intelligence.
  name: AGENTUM Company Intelligence API
  slug: agentum-lat-company-intelligence-api
- baseURL: https://business.agentum.lat
  baseurl_source: declared
  description: The Counterparty Verification API from AGENTUM — 1 operation(s) for counterparty verification.
  name: AGENTUM Counterparty Verification API
  slug: agentum-lat-counterparty-verification-api
- baseURL: https://agentum.lat
  baseurl_source: contract
  description: The Finance API from AGENTUM — 1 operation(s) for finance.
  name: AGENTUM Finance API
  slug: agentum-lat-finance-api
- baseURL: https://agentum.lat
  baseurl_source: contract
  description: The Verification API from AGENTUM — 2 operation(s) for verification.
  name: AGENTUM Verification API
  slug: agentum-lat-verification-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/agentum-lat/capabilities/agentum-lat-capability-edges.yml
  title: AGENTUM Business Capability Map
  type: CapabilityMap
  url: capabilities/agentum-lat-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/agentum-lat/overlays/agentum-lat-apis-brasil-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agentum-lat-apis-brasil-overlay.yaml
- group: other
  href: https://artifacts.apis.io/agentum-lat/overlays/agentum-lat-business-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agentum-lat-business-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/agentum-lat/agentic-access/agentum-lat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentum-lat-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/agentum-lat/security/agentum-lat-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agentum-lat-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentum-lat/security/agentum-lat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentum-lat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentum.lat/
- group: docs
  title: ''
  type: Documentation
  url: https://agentum.lat/
- group: commercial
  title: ''
  type: Pricing
  url: https://agentum.lat/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/orionlabsai
- group: agent
  href: https://artifacts.apis.io/agentum-lat/llms/agentum-lat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentum-lat-llms.txt
- group: agent
  title: llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://agentum.lat/llms.txt
- group: agent
  href: https://artifacts.apis.io/agentum-lat/well-known/agentum-lat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentum-lat-well-known.yml
- group: auth
  href: https://artifacts.apis.io/agentum-lat/well-known/agentum-lat-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentum-lat-security.txt
- group: other
  href: https://artifacts.apis.io/agentum-lat/a2a/agentum-lat-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentum-lat-a2a.yml
- group: agent
  href: https://artifacts.apis.io/agentum-lat/mcp/agentum-lat-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentum-lat-mcp.yml
- group: agent
  title: MCP server source (GitHub)
  type: MCPServer
  url: https://github.com/orionlabsai/agentum-mcp-server
- group: build
  href: https://artifacts.apis.io/agentum-lat/mcp/agentum-lat-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/agentum-lat-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/agentum-lat/packages/agentum-lat-packages.yml
  title: ''
  type: Packages
  url: packages/agentum-lat-packages.yml
- group: build
  href: https://artifacts.apis.io/agentum-lat/packages/agentum-lat-packages.yml
  title: ''
  type: SDKs
  url: packages/agentum-lat-packages.yml
- group: auth
  href: https://artifacts.apis.io/agentum-lat/authentication/agentum-lat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentum-lat-authentication.yml
- group: design
  href: https://artifacts.apis.io/agentum-lat/conventions/agentum-lat-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentum-lat-conventions.yml
- group: design
  href: https://artifacts.apis.io/agentum-lat/errors/agentum-lat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentum-lat-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentum-lat/lifecycle/agentum-lat-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agentum-lat-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/agentum-lat/rate-limits/agentum-lat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentum-lat-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentum-lat/plans/agentum-lat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentum-lat-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentum-lat/conformance/agentum-lat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentum-lat-conformance.yml
- group: design
  href: https://artifacts.apis.io/agentum-lat/data-model/agentum-lat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentum-lat-data-model.yml
- group: agent
  href: https://artifacts.apis.io/agentum-lat/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/agentum-lat/security/agentum-lat-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/agentum-lat-vulnerability-disclosure.yml
created: '2026-09-19'
description: 'AGENTUM (AGENTUM LTDA, a software company in Sertãozinho, São Paulo, Brazil, registered September 2026) is a "payment agent" data provider: eleven HTTP endpoints sold per call over the x402 protocol — USDC on Base mainnet (eip155:8453) — with no account, no API key and no subscription; an agent pays inside the request and receives the result in the same round trip. Nine routes on agentum.lat cover Brazilian and global company and market data (CNPJ registration status, CEP address lookup, CPF check-digit validation, Banco Central Selic/CDI/commercial-dollar rates, ECB FX rates, World Bank indicators, EU VIES VAT validation, GLEIF LEI lookup and an AI-summarised business-intelligence report on a CNPJ), and three on business.agentum.lat (AGENTUM Business) add counterparty compliance checks against TCU, CEIS/CNEP, CNJ and CVM plus a consolidated preflight verdict. The same routes ship as eleven tools in the @agentum/mcp-server npm package (stdio, the caller''s own wallet pays),
  and AGENTUM Business is also an A2A 1.0 JSON-RPC agent with a card at business.agentum.lat/.well-known/agent-card.json. Partial OpenAPI 3.1 contracts, an llms.txt and an RFC 9116 security.txt are published; every paid route answers a genuine x402 v2 challenge with Bazaar discovery metadata and IETF RateLimit headers.'
finops:
- has_sources: true
  method: derived
  name: AGENTUM Finops
  primary_unit: call
  service_category: ''
  slug: agentum-lat-finops
  template: false
image: https://agentum.lat/agentum-logo.png
layout: provider
mcp_servers:
- description: '(Portuguese) AGENTUM''s MCP server — exposes the eleven paid HTTP routes (nine on agentum.lat, two on business.agentum.lat) as MCP tools so any MCP-capable agent host can call them and pay per call in '
  name: AGENTUM MCP Server
  slug: agentum-mcp
modified: '2026-09-19'
name: AGENTUM
nav: Providers
network: true
overview: 'AGENTUM publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Business Intelligence API, Company Intelligence API, Counterparty Verification API, and 3 more. Tagged areas include Company, Business Intelligence, KYB, Company Data, and Compliance.


  The AGENTUM catalog on APIs.io includes 1 Spectral governance ruleset.


  AGENTUM''s developer surface includes documentation, pricing, authentication, and 27 more developer resources.'
plans:
- name: AGENTUM Plans Pricing
  plan_count: 18
  slug: agentum-lat-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: AGENTUM Rate Limits
  slug: agentum-lat-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: AGENTUM API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: agentum-lat-rules
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.98
  coverage:
    artifact_dirs: 32
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 56.8
    developer_ergonomics: 36.6
    discoverability: 81.7
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 40.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agentum-lat/agentum-lat-2026-10-11T093100.png
security:
- kind: authentication
  name: AGENTUM Authentication
  slug: agentum-lat-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AGENTUM Domain Security
  slug: agentum-lat-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AGENTUM Vulnerability Disclosure
  slug: agentum-lat-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: Fetch official Brazilian rates (Selic, CDI, commercial dollar)
  slug: agentum-lat-brazil-official-rates
  url: https://artifacts.apis.io/agentum-lat/skills/agentum-lat-brazil-official-rates.md
- name: Pull a consolidated business-intelligence report on a CNPJ
  slug: agentum-lat-cnpj-business-report
  url: https://artifacts.apis.io/agentum-lat/skills/agentum-lat-cnpj-business-report.md
- name: Validate a Brazilian address from a CEP
  slug: agentum-lat-validate-brazilian-address
  url: https://artifacts.apis.io/agentum-lat/skills/agentum-lat-validate-brazilian-address.md
- name: Verify a Brazilian counterparty before doing business
  slug: agentum-lat-verify-brazilian-counterparty
  url: https://artifacts.apis.io/agentum-lat/skills/agentum-lat-verify-brazilian-counterparty.md
- name: AGENTUM x402 payment and rate-limit rules (shared)
  slug: agentum-lat-x402-payment-rules
  url: https://artifacts.apis.io/agentum-lat/skills/agentum-lat-x402-payment-rules.md
slug: agentum-lat
tags:
- Company
- Business Intelligence
- KYB
- Company Data
- Compliance
- Brazil
- x402
- Agentic Commerce
- Exchange Rates
- Address Verification
- Economic Data
- MCP
- A2A
- Agents
website: https://agentum.lat/
---
