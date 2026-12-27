---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
  score: 9.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: SkipSeek's prediction market data API. The provider's /mcp page says the same API key, minted at Account -> API and sent as an Authorization Bearer header, covers both the API and the MCP server. It a
  name: SkipSeek API
  slug: skipseek-api
- description: A remote MCP server that is stateless and uses streamable HTTP (one JSON-RPC request, one JSON response, no SSE). It has nine documented tools, eight of them read-only and create_forecast the only one
  name: SkipSeek MCP Server
  slug: skipseek-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/skipseek-com/rate-limits/skipseek-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skipseek-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skipseek-com/plans/skipseek-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skipseek-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skipseek-com/conventions/skipseek-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skipseek-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/skipseek-com/authentication/skipseek-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skipseek-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/skipseek-com/conformance/skipseek-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skipseek-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/skipseek-com/mcp/skipseek-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skipseek-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/skipseek-com/hosts/skipseek-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skipseek-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/skipseek-com/integrations/skipseek-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skipseek-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skipseek-com/vendors/skipseek-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skipseek-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/skipseek
- group: company
  title: ''
  type: Website
  url: https://skipseek.com/
- group: auth
  href: https://artifacts.apis.io/skipseek-com/security/skipseek-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skipseek-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://skipseek.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://skipseek.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://skipseek.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://skipseek.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skipseek.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skipseek.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://app.skipseek.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.skipseek.com/auth/sign-up
created: '2026-11-30'
description: 'SkipSeek (operated by SkipSeek Inc.) provides prediction market intelligence: a cited, cross-platform view of what prediction markets are pricing, why probabilities are moving, and where venues disagree. It pools venues such as Polymarket, Manifold and Metaculus into a single Fair Probability per standardized question, reports probability gaps, discrepancies and movers, and publishes calibrated research and a publicly scored forecasting track record. Developers can reach the data through the SkipSeek API and a remote, streamable-HTTP Model Context Protocol (MCP) server at skipseek.com/mcp that AI assistants can query for politics, macro, crypto, world-event and tech probabilities.'
image: https://skipseek.com/skipseek-social.png
layout: provider
mcp_servers:
- description: Remote, stateless streamable-HTTP MCP server for SkipSeek cross-venue prediction-market intelligence. Tool list captured from a live tools/list call on 2026-11-30.
  name: SkipSeek MCP Server
  slug: skipseek
modified: '2026-11-30'
name: SkipSeek
nav: Providers
network: true
overview: 'SkipSeek is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Prediction Markets, Forecasting, Probabilities, and Market Data.


  SkipSeek''s developer surface includes authentication, documentation, API reference, pricing, support, engineering blog, signup flow, and 13 more developer resources.'
plans:
- name: SkipSeek Plans Pricing
  plan_count: 4
  slug: skipseek-com-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 4
  name: SkipSeek Rate Limits
  slug: skipseek-com-rate-limits
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    base: 31.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.19
  coverage:
    artifact_dirs: 12
    catalog_earned: 56.0
    catalog_earned_first_party: 24.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 60.0
    operational_transparency: 33.3
  previous_composite: 32.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SkipSeek Authentication
  slug: skipseek-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SkipSeek Domain Security
  slug: skipseek-com-domain-security
  summary_line: TLSv1.3
slug: skipseek-com
tags:
- Company
- Prediction Markets
- Forecasting
- Probabilities
- Market Data
- MCP
- AI Agents
website: https://skipseek.com/
---
