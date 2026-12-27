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
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: RICHTEG Agentic Access
  operation_count: 24
  slug: richteg-com-agentic-access
  summary_line: 24 operations
api_count: 1
apis:
- baseURL: https://richteg.com
  baseurl_source: declared
  description: The company API from RICHTEG, for company.
  name: RICHTEG Company API
  slug: richteg-com-company-api
- baseURL: https://richteg.com
  baseurl_source: declared
  description: The crypto API from RICHTEG, for crypto.
  name: RICHTEG Crypto API
  slug: richteg-com-crypto-api
- baseURL: https://richteg.com
  baseurl_source: declared
  description: The energy API from RICHTEG, for energy.
  name: RICHTEG Energy API
  slug: richteg-com-energy-api
- baseURL: https://richteg.com
  baseurl_source: declared
  description: The Health API from RICHTEG, for health.
  name: RICHTEG Health API
  slug: richteg-com-health-api
- baseURL: https://richteg.com
  baseurl_source: declared
  description: The macro API from RICHTEG, for macro.
  name: RICHTEG Macro API
  slug: richteg-com-macro-api
- baseURL: https://richteg.com
  baseurl_source: declared
  description: The payments API from RICHTEG, for payments.
  name: RICHTEG Payments API
  slug: richteg-com-payments-api
- baseURL: https://richteg.com
  baseurl_source: declared
  description: The security API from RICHTEG, for security.
  name: RICHTEG Security API
  slug: richteg-com-security-api
- baseURL: https://richteg.com
  baseurl_source: declared
  description: The tables API from RICHTEG, for tables.
  name: RICHTEG Tables API
  slug: richteg-com-tables-api
- baseURL: https://richteg.com
  baseurl_source: declared
  description: The trademarks API from RICHTEG, for trademarks.
  name: RICHTEG Trademarks API
  slug: richteg-com-trademarks-api
- baseURL: https://richteg.com
  baseurl_source: declared
  description: The transport API from RICHTEG, for transport.
  name: RICHTEG Transport API
  slug: richteg-com-transport-api
- baseURL: https://richteg.com
  baseurl_source: declared
  description: The vignette API from RICHTEG, for vignette.
  name: RICHTEG Vignette API
  slug: richteg-com-vignette-api
- baseURL: https://richteg.com
  baseurl_source: declared
  description: The web API from RICHTEG, for web.
  name: RICHTEG Web API
  slug: richteg-com-web-api
- baseURL: https://richteg.com
  baseurl_source: declared
  description: The web-search API from RICHTEG, for web-search.
  name: RICHTEG Web Search API
  slug: richteg-com-web-search-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/richteg-com/agentic-access/richteg-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/richteg-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/richteg-com/plans/richteg-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/richteg-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/richteg-com/rules/richteg-com-rules.yml
  title: ''
  type: Spectral
  url: rules/richteg-com-rules.yml
- group: design
  href: https://artifacts.apis.io/richteg-com/vocabulary/richteg-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/richteg-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/richteg-com/conventions/richteg-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/richteg-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/richteg-com/authentication/richteg-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/richteg-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/richteg-com/errors/richteg-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/richteg-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/richteg-com/conformance/richteg-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/richteg-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/richteg-com/llms/richteg-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/richteg-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/richteg-com/mcp/richteg-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/richteg-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/richteg-com/well-known/richteg-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/richteg-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/richteg-com/hosts/richteg-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/richteg-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/richteg-com/vendors/richteg-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/richteg-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/richteg-com/security/richteg-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/richteg-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://richteg.com/
- group: docs
  title: ''
  type: Documentation
  url: https://richteg.com/guides/
- group: docs
  title: ''
  type: APIReference
  url: https://richteg.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://richteg.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://richteg.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://richteg.com/privacy/
created: '2026-12-23'
description: RICHTEG provides real‑world intelligence for AI agents, offering data on European train and long‑distance bus journeys, company due‑diligence, financial statements, motorway vignette information, and web pages rendered as Markdown. The service includes on‑chain pricing and supports one free call per day, after which usage is billed per call via card credits or USDC using the x402 payment method. Based in Prague, RICHTEG aims to streamline access to transport and corporate data for automated agents.
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.richteg.com.
  name: RICHTEG MCP Server
  slug: richteg-com-mcp-yml
modified: '2026-12-23'
name: RICHTEG
nav: Providers
network: true
overview: 'RICHTEG publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Company API, Crypto API, Energy API, and 10 more. Tagged areas include Ai Data, Transit, Company Enrichment, Due Diligence, and Crypto Prices.


  The RICHTEG catalog on APIs.io includes 1 Spectral governance ruleset.


  RICHTEG''s developer surface includes authentication, documentation, API reference, pricing, and 16 more developer resources.'
plans:
- name: RICHTEG Plans Pricing
  plan_count: 6
  slug: richteg-com-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: RICHTEG API Rules
  rule_count: 51
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 8
  slug: richteg-com-rules
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 40.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.43
  coverage:
    artifact_dirs: 18
    catalog_earned: 52.8
    catalog_earned_first_party: 12.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 59.8
    developer_ergonomics: 27.9
    discoverability: 71.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: RICHTEG Authentication
  slug: richteg-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: RICHTEG Domain Security
  slug: richteg-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: richteg-com
tags:
- Ai Data
- Transit
- Company Enrichment
- Due Diligence
- Crypto Prices
- Markets
website: https://richteg.com/
---
