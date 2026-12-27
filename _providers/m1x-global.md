---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 0
  name: M1X Global Agentic Access
  operation_count: 98
  slug: m1x-global-agentic-access
  summary_line: 98 operations · 53 acting
api_count: 2
apis:
- baseURL: https://api.m1global.xyz
  baseurl_source: declared
  description: The Agent API from M1X Global, for agent.
  name: M1X Global Agent API
  slug: m1x-global-agent-api
- baseURL: https://api.m1global.xyz
  baseurl_source: declared
  description: The Auth API from M1X Global, for auth.
  name: M1X Global Auth API
  slug: m1x-global-auth-api
- baseURL: https://api.m1global.xyz
  baseurl_source: declared
  description: The Canton API from M1X Global, for canton.
  name: M1X Global Canton API
  slug: m1x-global-canton-api
- baseURL: https://api.m1global.xyz
  baseurl_source: declared
  description: The Chains API from M1X Global, for chains.
  name: M1X Global Chains API
  slug: m1x-global-chains-api
- baseURL: https://api.m1global.xyz
  baseurl_source: declared
  description: The Circulating Supply API from M1X Global, for circulating supply.
  name: M1X Global Circulating Supply API
  slug: m1x-global-circulating-supply-api
- baseURL: https://api.m1global.xyz
  baseurl_source: declared
  description: The Ethereum API from M1X Global, for ethereum.
  name: M1X Global Ethereum API
  slug: m1x-global-ethereum-api
- baseURL: https://api.m1global.xyz
  baseurl_source: declared
  description: The M1 API API from M1X Global, for m1 api.
  name: M1X Global M1 API
  slug: m1x-global-m1-api-api
- baseURL: https://api.m1global.xyz
  baseurl_source: declared
  description: The Operations API from M1X Global, for operations.
  name: M1X Global Operations API
  slug: m1x-global-operations-api
- baseURL: https://api.m1global.xyz
  baseurl_source: declared
  description: The Permits API from M1X Global, for permits.
  name: M1X Global Permits API
  slug: m1x-global-permits-api
- baseURL: https://api.m1global.xyz
  baseurl_source: declared
  description: The Price Attestations API from M1X Global, for price attestations.
  name: M1X Global Price Attestations API
  slug: m1x-global-price-attestations-api
- baseURL: https://api.m1global.xyz
  baseurl_source: declared
  description: The Solana API from M1X Global, for solana.
  name: M1X Global Solana API
  slug: m1x-global-solana-api
- baseURL: https://api.m1global.xyz
  baseurl_source: declared
  description: The Stellar API from M1X Global, for stellar.
  name: M1X Global Stellar API
  slug: m1x-global-stellar-api
- baseURL: https://api.m1global.xyz
  baseurl_source: declared
  description: The Transwarp API from M1X Global, for transwarp.
  name: M1X Global Transwarp API
  slug: m1x-global-transwarp-api
- baseURL: https://api.m1global.xyz
  baseurl_source: declared
  description: The Usdm1 API from M1X Global, for usdm1.
  name: M1X Global Usdm1 API
  slug: m1x-global-usdm1-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/m1x-global/agentic-access/m1x-global-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/m1x-global-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/m1x-global/rules/m1x-global-rules.yml
  title: ''
  type: Spectral
  url: rules/m1x-global-rules.yml
- group: design
  href: https://artifacts.apis.io/m1x-global/conventions/m1x-global-conventions.yml
  title: ''
  type: Conventions
  url: conventions/m1x-global-conventions.yml
- group: start
  href: https://artifacts.apis.io/m1x-global/sandbox/m1x-global-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/m1x-global-sandbox.yml
- group: design
  href: https://artifacts.apis.io/m1x-global/lifecycle/m1x-global-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/m1x-global-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/m1x-global/errors/m1x-global-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/m1x-global-problem-types.yml
- group: design
  href: https://artifacts.apis.io/m1x-global/conformance/m1x-global-conformance.yml
  title: ''
  type: Conformance
  url: conformance/m1x-global-conformance.yml
- group: other
  href: https://artifacts.apis.io/m1x-global/overlays/m1x-global-usdm1-platform-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/m1x-global-usdm1-platform-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/m1x-global/llms/m1x-global-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/m1x-global-llms.txt
- group: build
  href: https://artifacts.apis.io/m1x-global/mcp/m1x-global-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/m1x-global-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/m1x-global/mcp/m1x-global-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/m1x-global-mcp.yml
- group: agent
  href: https://artifacts.apis.io/m1x-global/well-known/m1x-global-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/m1x-global-well-known.yml
- group: other
  href: https://artifacts.apis.io/m1x-global/hosts/m1x-global-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/m1x-global-hosts.yml
- group: build
  href: https://artifacts.apis.io/m1x-global/integrations/m1x-global-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/m1x-global-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/m1x-global/vendors/m1x-global-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/m1x-global-vendors.yml
- group: auth
  href: https://artifacts.apis.io/m1x-global/authentication/m1x-global-authentication.yml
  title: ''
  type: Authentication
  url: authentication/m1x-global-authentication.yml
- group: auth
  href: https://artifacts.apis.io/m1x-global/security/m1x-global-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/m1x-global-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://m1xglobal.com
- group: company
  title: ''
  type: About
  url: https://m1xglobal.com/about
- group: company
  title: ''
  type: Blog
  url: https://m1xglobal.com/announcements
- group: other
  title: ''
  type: RSSFeed
  url: https://m1xglobal.com/announcements/rss.xml
- group: company
  title: ''
  type: Press
  url: https://m1xglobal.com/in-the-press
- group: operate
  title: ''
  type: Support
  url: https://m1xglobal.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://m1xglobal.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://m1xglobal.com/legal/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/m1x-global/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/m1xglobal
- group: docs
  title: ''
  type: Documentation
  url: https://docs.usdm1.com/
created: '2026-12-23'
description: M1X Global builds what it calls the sovereign layer of onchain capital markets, unlocking applications of blockchain technology across public sector programs and institutional markets by partnering with governments to identify opportunities, coordinate expertise and support long-term economic development. In the Republic of the Marshall Islands it helped design and implement USDM1, a sovereign, USD-denominated instrument issued natively onchain and collateralized 1:1 by short-duration US Treasuries and cash, used to deliver regular disbursements. Backed by Paradigm. Its USDM1 platform API (mint, redeem, swap, attestations and balances across Solana, Ethereum, Stellar and Canton) is documented in an M1X API Reference at api-docs.usdm1.com.
image: https://cdn.prod.website-files.com/68fbe0b805e2348f1ea996ce/691b487f1fc848e101b32033_og-m1x.png
layout: provider
mcp_servers:
- description: Streamable HTTP for USDM trade and CCXP burn tools. The server does not sign and does not broadcast.
  name: M1X USDM1 MCP servers
  slug: m1-api-agent-mcp
modified: '2026-12-23'
name: M1X Global
nav: Providers
network: true
overview: 'M1X Global publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Agent API, Auth API, Canton API, and 11 more. Tagged areas include Company, Blockchain, Tokenization, Sovereign Debt, and Capital Markets.


  The M1X Global catalog on APIs.io includes 1 Spectral governance ruleset.


  M1X Global''s developer surface includes sandbox, authentication, engineering blog, support, documentation, and 23 more developer resources.'
plans:
- name: M1X Global Plans Pricing
  plan_count: 0
  slug: m1x-global-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: M1X Global Rate Limits
  slug: m1x-global-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: M1X Global API Rules
  rule_count: 39
  severity_counts:
    error: 26
    hint: 0
    info: 6
    warn: 7
  slug: m1x-global-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 13.3
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.53
  coverage:
    artifact_dirs: 23
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 50.7
    developer_ergonomics: 53.5
    discoverability: 76.7
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: M1X Global Authentication
  slug: m1x-global-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: M1X Global Domain Security
  slug: m1x-global-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: m1x-global
tags:
- Company
- Blockchain
- Tokenization
- Sovereign Debt
- Capital Markets
- Government
- Digital Assets
- Fintech
website: https://m1xglobal.com
---
