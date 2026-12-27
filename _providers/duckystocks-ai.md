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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server for Ducky Stocks US equity research data (SEC Form 4 insider trades, Form 144, 13F holdings, Congress and OGE disclosures, FINRA short data, options positioning and f
  name: Ducky Stocks MCP Server
  slug: ducky-stocks-mcp
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/duckystocks-ai/plans/duckystocks-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/duckystocks-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/duckystocks-ai/conventions/duckystocks-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/duckystocks-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/duckystocks-ai/conventions/duckystocks-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/duckystocks-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/duckystocks-ai/authentication/duckystocks-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/duckystocks-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/duckystocks-ai/scopes/duckystocks-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/duckystocks-ai-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://duckystocks.ai/en/speed/
- group: design
  href: https://artifacts.apis.io/duckystocks-ai/lifecycle/duckystocks-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/duckystocks-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/duckystocks-ai/errors/duckystocks-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/duckystocks-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/duckystocks-ai/conformance/duckystocks-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/duckystocks-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/duckystocks-ai/llms/duckystocks-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/duckystocks-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/duckystocks-ai/well-known/duckystocks-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/duckystocks-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/duckystocks-ai/hosts/duckystocks-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/duckystocks-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/duckystocks-ai/integrations/duckystocks-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/duckystocks-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/duckystocks-ai/vendors/duckystocks-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/duckystocks-ai-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://duckystocks.ai/en/connect-gemini
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/duckystocks
- group: auth
  href: https://artifacts.apis.io/duckystocks-ai/security/duckystocks-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/duckystocks-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://duckystocks.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://duckystocks.ai/en/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://duckystocks.ai/en/guide/
- group: company
  title: ''
  type: About
  url: https://duckystocks.ai/en/about/
- group: company
  title: ''
  type: Newsroom
  url: https://duckystocks.ai/en/news/today/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://duckystocks.ai/en/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://duckystocks.ai/en/terms/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/duckystocks
created: '2026-12-24'
description: Ducky Stocks (duckystocks.ai, formerly duckybot.app) is an independent, open-access US equity research platform and remote MCP server. It brings together SEC Form 4 insider trades (separating open-market buys from 10b5-1 plan trades), Form 144 filings, institutional 13F holdings, US Congress STOCK Act and OGE executive-branch disclosures, FINRA short data, options walls and timestamped financial influencer views in bilingual English and Chinese pages. Its Signal Studio and DuckyQL query language support screening and alerts, and AI assistants such as Claude, ChatGPT, Cursor and Gemini can connect to its remote MCP endpoint at api.duckystocks.ai/mcp.
image: https://duckystocks.ai/og-ducky-scout-en-v1.png
layout: provider
mcp_servers:
- description: ''
  name: Ducky Stocks MCP Server
  slug: mcp
- description: ''
  name: MCP Server (public research profile)
  slug: mcp-server-public-research-profile
modified: '2026-12-24'
name: Ducky Stocks
nav: Providers
network: true
overview: 'Ducky Stocks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Stock Market, Financial Data, Insider Trading, and SEC Filings.


  Ducky Stocks'' developer surface includes authentication, getting-started guide, documentation, and 22 more developer resources.'
plans:
- name: Ducky Stocks Plans Pricing
  plan_count: 1
  slug: duckystocks-ai-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Ducky Stocks Rate Limits
  slug: duckystocks-ai-rate-limits
scopes:
- name: Ducky Stocks Scopes
  scope_count: 5
  slug: duckystocks-ai-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 20.6
      score: 32.8
      weight: 0.15
    base: 27.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.33
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 76.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ducky Stocks Authentication
  slug: duckystocks-ai-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Ducky Stocks Domain Security
  slug: duckystocks-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: duckystocks-ai
tags:
- Company
- Stock Market
- Financial Data
- Insider Trading
- SEC Filings
- 13F Holdings
- Investment Research
- MCP
website: https://duckystocks.ai/
---
