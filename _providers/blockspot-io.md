---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free, read-only remote Model Context Protocol server (Streamable HTTP, stateless, no sign-up) exposing Blockspot.io data on coins, exchanges, wallets, blockchain companies, blockchains, country crypto
  name: Blockspot.io MCP Server
  slug: blockspot-io-mcp-server
artifact_total: 6
common:
- group: other
  title: ''
  type: Leadership
  url: https://blockspot.io/coin/team/
- group: operate
  href: https://artifacts.apis.io/blockspot-io/rate-limits/blockspot-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blockspot-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/blockspot-io/plans/blockspot-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blockspot-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/blockspot-io/changelog/blockspot-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/blockspot-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/blockspot-io/conventions/blockspot-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blockspot-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/blockspot-io/authentication/blockspot-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blockspot-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/blockspot-io/lifecycle/blockspot-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blockspot-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/blockspot-io/mcp/blockspot-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/blockspot-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/blockspot-io/hosts/blockspot-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/blockspot-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/blockspot-io/integrations/blockspot-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/blockspot-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/blockspot-io/vendors/blockspot-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/blockspot-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://portal.blockspot.io/
- group: auth
  href: https://artifacts.apis.io/blockspot-io/security/blockspot-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blockspot-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blockspot.io/
- group: company
  title: ''
  type: Blog
  url: https://blockspot.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blockspot-io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blockspot.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blockspot.io/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://blockspot.io/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://blockspot.io/frequently-asked-questions/
- group: docs
  title: ''
  type: Documentation
  url: https://blockspot.io/mcp/
- group: commercial
  title: ''
  type: Pricing
  url: https://blockspot.io/resources/data-exports/
- group: start
  title: ''
  type: SignUp
  url: https://blockspot.io/api/
- group: company
  title: ''
  type: About
  url: https://blockspot.io/about/
created: '2026-12-24'
description: Blockspot.io, operated by Blockspot B.V. in Amsterdam, is a multilingual (English, Dutch, German) directory of cryptocurrencies, exchanges, wallets, blockchain companies, blockchains and country crypto regulation, tracking which projects are live, new, self-verified or offline, including dead coin, exchange and wallet datasets. It runs a free, anonymous, read-only remote MCP server listed in the official MCP Registry as io.blockspot/blockspot, sells CSV dataset exports, and has announced a REST API at api.blockspot.io that is not yet live.
image: https://blockspot.io/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at blockspot.io over streamable HTTP; 19 tools listed.
  name: Blockspot.io MCP Server
  slug: blockspot
modified: '2026-12-24'
name: Blockspot.io
nav: Providers
network: true
overview: 'Blockspot.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Blockchain, Crypto Exchanges, and Crypto Wallets.


  Blockspot.io''s developer surface includes changelog, authentication, engineering blog, support, FAQ, documentation, pricing, and 17 more developer resources.'
plans:
- name: Blockspot.io Plans Pricing
  plan_count: 4
  slug: blockspot-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: Blockspot.io Rate Limits
  slug: blockspot-io-rate-limits
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 20.6
      score: 21.8
      weight: 0.15
    base: 30.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.72
  coverage:
    artifact_dirs: 14
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 76.7
    operational_transparency: 38.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Blockspot.io Authentication
  slug: blockspot-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Blockspot.io Domain Security
  slug: blockspot-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: blockspot-io
tags:
- Company
- Cryptocurrency
- Blockchain
- Crypto Exchanges
- Crypto Wallets
- Regulations
- MCP
- Data
website: https://blockspot.io/
---
