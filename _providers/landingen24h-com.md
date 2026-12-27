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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Landing en 24h Agentic Access
  operation_count: 10
  slug: landingen24h-com-agentic-access
  summary_line: 10 operations · 8 acting
api_count: 1
apis:
- description: 'Remote streamable-HTTP Model Context Protocol server with no auth: a free landing page generator and service catalog, plus Argentine data, FX and web audit tools paid per call through the x402 MCP tra'
  name: Landing en 24h MCP Server
  slug: landing-en-24h-mcp-server
- description: 'Pay-per-call Argentine data on Celo mainnet via x402, priced in pesos (wARS) with USDC, USDT and USAT also accepted: USD/ARS quotes, INDEC inflation, holidays and business days, and CUIT/CBU validatio'
  name: AR Data Agent (Celo)
  slug: ar-data-agent
- baseURL: https://landingen24h.com
  baseurl_source: declared
  description: The X402 API from Landing en 24h, for x402.
  name: Landing en 24h X402 API
  slug: landingen24h-com-x402-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/landingen24h-com/agentic-access/landingen24h-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/landingen24h-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/landingen24h-com/plans/landingen24h-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/landingen24h-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/landingen24h-com/rules/landingen24h-com-rules.yml
  title: ''
  type: Spectral
  url: rules/landingen24h-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/landingen24h-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/landingen24h-com/components/landingen24h-com-components.yml
  title: ''
  type: Components
  url: components/landingen24h-com-components.yml
- group: design
  href: https://artifacts.apis.io/landingen24h-com/conventions/landingen24h-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/landingen24h-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/landingen24h-com/authentication/landingen24h-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/landingen24h-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/landingen24h-com/errors/landingen24h-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/landingen24h-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/landingen24h-com/conformance/landingen24h-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/landingen24h-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/landingen24h-com/llms/landingen24h-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/landingen24h-com-llms.txt
- group: other
  href: https://artifacts.apis.io/landingen24h-com/a2a/landingen24h-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/landingen24h-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/landingen24h-com/mcp/landingen24h-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/landingen24h-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/landingen24h-com/well-known/landingen24h-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/landingen24h-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/landingen24h-com/hosts/landingen24h-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/landingen24h-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/landingen24h-com/integrations/landingen24h-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/landingen24h-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/landingen24h-com/vendors/landingen24h-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/landingen24h-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/landingen24h-com/security/landingen24h-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/landingen24h-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://landingen24h.com/
- group: docs
  title: ''
  type: Documentation
  url: https://landingen24h.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://landingen24h.com/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://landingen24h.com/api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/landingen24h
- group: commercial
  title: ''
  type: TermsOfService
  url: https://landingen24h.com/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://landingen24h.com/privacidad
- group: start
  title: ''
  type: GettingStarted
  url: https://landingen24h.com/pedir/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://landingen24h.com/privacidad
created: '2026-12-23'
description: 'Landing en 24h is an Argentine small-business web service (landingen24h.com) that writes and publishes done-for-you landing pages within 24 hours, paid in USDT or USDC. It also runs pay-per-call JSON APIs for AI agents using the x402 protocol: a single-file HTML landing page generator, a web page SEO/security audit, FX rates, and Argentine data (dollar quotes, INDEC inflation, holidays, CUIT/CBU validators, phone normalization), exposed as an OpenAPI 3.1 contract, a free remote MCP server, an A2A agent card, and a Celo-based AR Data Agent priced in wARS.'
image: https://landingen24h.com/assets/cafe-tostado.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at landingen24h.com over streamable HTTP; 11 tools listed.
  name: Landing en 24h MCP Server
  slug: landing-en-24h
modified: '2026-12-23'
name: Landing en 24h
nav: Providers
network: true
overview: 'Landing en 24h publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including X402 API, and 2 more. Tagged areas include Company, Landing Pages, Website Builder, x402, and MCP.


  The Landing en 24h catalog on APIs.io includes 1 Spectral governance ruleset.


  Landing en 24h''s developer surface includes authentication, documentation, API reference, pricing, getting-started guide, and 21 more developer resources.'
plans:
- name: Landing en 24h Plans Pricing
  plan_count: 4
  slug: landingen24h-com-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Landing en 24h Rate Limits
  slug: landingen24h-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Landing en 24h API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: landingen24h-com-rules
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 19.5
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.78
  coverage:
    artifact_dirs: 22
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 62.2
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Landing en 24h Authentication
  slug: landingen24h-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Landing en 24h Domain Security
  slug: landingen24h-com-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: landingen24h-com-argentina-data-lookup
  slug: landingen24h-com-argentina-data-lookup
  url: https://artifacts.apis.io/landingen24h-com/skills/landingen24h-com-argentina-data-lookup.md
- name: landingen24h-com-landing-page-generation
  slug: landingen24h-com-landing-page-generation
  url: https://artifacts.apis.io/landingen24h-com/skills/landingen24h-com-landing-page-generation.md
slug: landingen24h-com
tags:
- Company
- Landing Pages
- Website Builder
- x402
- MCP
- Argentina
- Payments
- Cryptocurrency
- Exchange Rates
- Agent-Native
website: https://landingen24h.com/
---
