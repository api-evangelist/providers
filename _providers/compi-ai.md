---
access_model:
  confidence: high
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
  - scopes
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
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server that lets Claude, ChatGPT, Grok, Muse or any MCP client read account, position, market and strategy data and propose orders and strategies on Hyperliquid, Aster, Ligh
  name: compi MCP Server
  slug: compi-mcp-server
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/compi-ai/conventions/compi-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/compi-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/compi-ai/conventions/compi-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/compi-ai-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/compi-ai/plans/compi-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/compi-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/compi-ai/authentication/compi-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/compi-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/compi-ai/scopes/compi-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/compi-ai-scopes.yml
- group: agent
  href: https://artifacts.apis.io/compi-ai/llms/compi-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/compi-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/compi-ai/mcp/compi-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/compi-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/compi-ai/well-known/compi-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/compi-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/compi-ai/hosts/compi-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/compi-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/compi-ai/integrations/compi-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/compi-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/compi-ai/vendors/compi-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/compi-ai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://compi.ai/
- group: auth
  href: https://artifacts.apis.io/compi-ai/security/compi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compi-ai-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://compi.ai/hyperliquid-mcp-claude
- group: operate
  title: ''
  type: Support
  url: https://compi.ai/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://compi.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://compi.ai/privacy
- group: start
  title: ''
  type: SignUp
  url: https://compi.ai/#waitlist
- group: company
  title: ''
  type: Twitter
  url: https://x.com/getcompi
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://compi.ai/privacy
- group: start
  title: ''
  type: Portal
  url: https://trade.compi.ai/
created: '2026-12-24'
description: compi is a non-custodial agentic gateway to DeFi and 24/7 markets. Its web trading hub, THICC (coming soon), connects a user's own wallet (MetaMask, Rabby, Coinbase Wallet, Trust Wallet, OKX Wallet, Phantom) to trading venues (Hyperliquid, Aster, Lighter, Uniswap spot swaps) and to any AI agent or bot the user chooses. Agents connect through a remote OAuth-protected MCP server at https://mcp.compi.ai/mcp, and every order sent through compi is checked against user-set rules (spend caps, max leverage, daily loss limit, allowed markets, kill switch) before it is signed. Agent keys are trade-only where the venue supports it, so agents can trade but cannot withdraw.
image: https://compi.ai/og-compi.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.compi.ai over streamable HTTP requiring OAuth; 38 tools listed.
  name: compi MCP Server
  slug: ai-compi-compi
- description: ''
  name: compi MCP Server
  slug: server-card-json
modified: '2026-12-24'
name: compi
nav: Providers
network: true
overview: 'compi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DeFi, Crypto Trading, MCP, and AI Agents.


  compi''s developer surface includes authentication, documentation, support, signup flow, developer portal, and 16 more developer resources.'
plans:
- name: compi Plans Pricing
  plan_count: 2
  slug: compi-ai-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: compi Rate Limits
  slug: compi-ai-rate-limits
scopes:
- name: compi Scopes
  scope_count: 1
  slug: compi-ai-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 20.6
      score: 35.1
      weight: 0.15
    base: 23.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.6
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 35.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: compi Authentication
  slug: compi-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: compi Domain Security
  slug: compi-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: compi-ai
tags:
- Company
- DeFi
- Crypto Trading
- MCP
- AI Agents
- Hyperliquid
- Non-custodial
- Trading
website: https://compi.ai/
---
