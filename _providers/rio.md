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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'REST API for converting between stablecoins and Latin American fiat currencies: create quotes, place buy (fiat-to-crypto), sell (crypto-to-fiat) and swap orders, register crypto addresses and bank acc'
  name: Rio Transfer API
  slug: rio-transfer-api
artifact_total: 6
asyncapis:
- description: ''
  name: Rio Webhooks Catalog
  slug: rio-webhooks-catalog
common:
- group: agent
  href: https://artifacts.apis.io/rio/mcp/rio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rio/asyncapi/rio-webhooks-catalog.yml
  title: ''
  type: Webhooks
  url: asyncapi/rio-webhooks-catalog.yml
- group: start
  href: https://artifacts.apis.io/rio/sandbox/rio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/rio-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/rio/authentication/rio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rio-authentication.yml
- group: agent
  href: https://artifacts.apis.io/rio/llms/rio-www-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rio-www-llms.txt
- group: agent
  href: https://artifacts.apis.io/rio/llms/rio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rio-llms.txt
- group: other
  href: https://artifacts.apis.io/rio/a2a/rio-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rio-a2a.yml
- group: agent
  href: https://artifacts.apis.io/rio/well-known/rio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rio-well-known.yml
- group: other
  href: https://artifacts.apis.io/rio/hosts/rio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rio-hosts.yml
- group: other
  href: https://artifacts.apis.io/rio/vendors/rio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rio-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.rio.trade
- group: auth
  href: https://artifacts.apis.io/rio/security/rio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rio-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.rio.trade/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rio.trade/introduction
- group: company
  title: ''
  type: Blog
  url: https://www.rio.trade/blog
- group: operate
  title: ''
  type: Support
  url: https://www.rio.trade/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rio.trade/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rio.trade/legal/us/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.rio.trade/en/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rio-trade/
- group: other
  title: ''
  type: X
  url: https://x.com/rio_latam
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.rio.trade/legal/us/privacy-policy
created: '2026-12-23'
description: Rio (rio.trade) is stablecoin FX and payments infrastructure for Latin America, built in Mexico City and backed by Y Combinator. It gives fintechs, remittance providers, PSPs, neobanks and enterprises institutional liquidity between stablecoins (USDC, USDT, EURC and others) and local currencies (MXN, COP, PEN, USD), with payout to local rails such as SPEI, CCI and PSE; cross-border payments and virtual accounts are in beta. Rio is a brand of Rampa Holdings Limited, operating through Rampa Blockchain (Mexico), Rampa Machu (Peru), Rampa Colombia and Rampa Labs Inc. (US). Its Transfer API documentation is available to approved accounts inside the Rio dashboard.
image: https://www.rio.trade/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at docs.rio.trade over streamable HTTP; 3 tools listed.
  name: Rio
  slug: rio
modified: '2026-12-23'
name: Rio
nav: Providers
network: true
overview: 'Rio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Stablecoins, Foreign Exchange, Payments, and Cross-Border Payments.


  The Rio catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Rio''s developer surface includes sandbox, authentication, documentation, engineering blog, support, and 18 more developer resources.'
random_paper: 10
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 19.5
      score: 18.3
      weight: 0.15
    base: 33.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.77
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 51.2
    discoverability: 75.0
    operational_transparency: 7.1
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Rio Authentication
  slug: rio-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Rio Domain Security
  slug: rio-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: riotransfer
  slug: rio-riotransfer
  url: https://artifacts.apis.io/rio/skills/rio-riotransfer.md
slug: rio
tags:
- Company
- Stablecoins
- Foreign Exchange
- Payments
- Cross-Border Payments
- Latin America
- Fintech
- Cryptocurrency
website: https://www.rio.trade
---
