---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: self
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
  score: 37.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (Streamable HTTP) for agent shopping at AntiStagFlation: natural-language product search, item details and reviews, carts, checkout confirmation with a single-use token, idempotent o'
  name: AntiStagFlation Shop MCP Server
  slug: antistagflation-shop-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/antistagflation-com/rate-limits/antistagflation-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/antistagflation-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/antistagflation-com/conventions/antistagflation-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/antistagflation-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/antistagflation-com/conventions/antistagflation-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/antistagflation-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/antistagflation-com/authentication/antistagflation-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/antistagflation-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/antistagflation-com/scopes/antistagflation-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/antistagflation-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/antistagflation-com/errors/antistagflation-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/antistagflation-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/antistagflation-com/conformance/antistagflation-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/antistagflation-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/antistagflation-com/llms/antistagflation-com-shop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/antistagflation-com-shop-llms.txt
- group: agent
  href: https://artifacts.apis.io/antistagflation-com/llms/antistagflation-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/antistagflation-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/antistagflation-com/mcp/antistagflation-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/antistagflation-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/antistagflation-com/well-known/antistagflation-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/antistagflation-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/antistagflation-com/hosts/antistagflation-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/antistagflation-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/antistagflation-com/integrations/antistagflation-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/antistagflation-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/antistagflation-com/vendors/antistagflation-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/antistagflation-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/antistagflation-com/security/antistagflation-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/antistagflation-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://antistagflation.com/
- group: docs
  title: ''
  type: Documentation
  url: https://shop.antistagflation.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://shop.antistagflation.com/agents
- group: start
  title: ''
  type: GettingStarted
  url: https://antistagflation.com/connect
- group: operate
  title: ''
  type: Support
  url: https://antistagflation.com/contact
- group: start
  title: ''
  type: Login
  url: https://account.antistagflation.com/
- group: start
  title: ''
  type: SignUp
  url: https://account.antistagflation.com/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shop.antistagflation.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://shop.antistagflation.com/privacy
created: '2026-12-24'
description: AntiStagFlation (ASF) is a US online store for warehouse-pack groceries and everyday essentials, built for both people and AI agents. Agents shop on behalf of a customer over a remote Model Context Protocol (MCP) server that supports product search in 63 languages, carts, checkout and order management, plus Universal Commerce Protocol (UCP) checkout; a human always reviews the order summary and pays through Shop Pay. Access is anonymous for search, or via an asf_ API key or OAuth 2.0 from the ASF account site, and customers receive a weekly store-credit Wallet.
image: https://antistagflation.com/icon-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at antistagflation.com over streamable HTTP requiring OAuth; 21 tools listed.
  name: AntiStagFlation Shop MCP server
  slug: shop
modified: '2026-12-24'
name: AntiStagFlation
nav: Providers
network: true
overview: 'AntiStagFlation is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Groceries, Retail, and MCP.


  AntiStagFlation''s developer surface includes authentication, documentation, API reference, getting-started guide, support, signup flow, and 18 more developer resources.'
plans:
- name: AntiStagFlation Plans Pricing
  plan_count: 0
  slug: antistagflation-com-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 4
  name: AntiStagFlation Rate Limits
  slug: antistagflation-com-rate-limits
scopes:
- name: AntiStagFlation Scopes
  scope_count: 3
  slug: antistagflation-com-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 26.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.16
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AntiStagFlation Authentication
  slug: antistagflation-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: AntiStagFlation Domain Security
  slug: antistagflation-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: antistagflation-com
tags:
- Company
- E-Commerce
- Groceries
- Retail
- MCP
- AI Agents
- Agentic Commerce
- Shopping
website: https://antistagflation.com/
---
