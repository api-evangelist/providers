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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (streamable HTTP, OAuth 2.0 with PKCE) that gives AI assistants access to a customer''s Amazon Ads, Seller Central and Amazon Marketing Cloud data: performance reporting, campaign and'
  name: Geenie MCP Server
  slug: geenie-mcp-server
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/geenie-io/llms/geenie-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/geenie-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/geenie-io/mcp/geenie-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/geenie-io-mcp.yml
- group: operate
  href: https://artifacts.apis.io/geenie-io/rate-limits/geenie-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/geenie-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/geenie-io/plans/geenie-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/geenie-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/geenie-io/conventions/geenie-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/geenie-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/geenie-io/authentication/geenie-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/geenie-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/geenie-io/conformance/geenie-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/geenie-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/geenie-io/well-known/geenie-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/geenie-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/geenie-io/hosts/geenie-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/geenie-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/geenie-io/integrations/geenie-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/geenie-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/geenie-io/vendors/geenie-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/geenie-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/geenie-io/packages/geenie-io-packages.yml
  title: ''
  type: SDKs
  url: packages/geenie-io-packages.yml
- group: build
  href: https://artifacts.apis.io/geenie-io/packages/geenie-io-packages.yml
  title: ''
  type: Packages
  url: packages/geenie-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/geenie-io/security/geenie-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geenie-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://geenie.io/
- group: docs
  title: ''
  type: Documentation
  url: https://geenie.io/connector
- group: commercial
  title: ''
  type: Pricing
  url: https://geenie.io/#pricing
- group: company
  title: ''
  type: Blog
  url: https://geenie.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.geenie.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.geenie.io/login
- group: operate
  title: ''
  type: Support
  url: https://app.geenie.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://geenie.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://geenie.io/privacy-policy
- group: company
  title: ''
  type: About
  url: https://geenie.io/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://geenie.io/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://geenie.io/privacy-policy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.geenie.io/mcp
  - status: 200
    url: https://geenie.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Geenie, operated by Foxglove Brands LLC (Foxglove Brands LLC DBA Geenie), is an Amazon seller and advertiser assistant that connects Amazon Ads, Seller Central and Amazon Marketing Cloud data to AI assistants through a remote MCP connector at api.geenie.io/mcp. Sellers and agencies ask plain-English questions about ads, sales, inventory, fees and AMC, and make confirmed, logged changes to campaigns, bids, budgets, keywords and listings from Claude, ChatGPT and other MCP clients, plus a built-in dashboard chat, scheduled reports and alerts, and a Slack bot. It supports the Amazon US and Canada marketplaces.
image: https://api.geenie.io/favicon-512.png
layout: provider
mcp_servers:
- description: Remote MCP server (streamable HTTP) that gives an AI assistant access to Amazon Ads, Seller Central and Amazon Marketing Cloud data for the connected brands, including reporting, campaign management a
  name: Geenie MCP Server
  slug: io-geenie-geenie
modified: '2026-12-25'
name: Geenie
nav: Providers
network: true
overview: 'Geenie is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Amazon, Advertising, and E-Commerce.


  Geenie''s developer surface includes authentication, documentation, pricing, engineering blog, signup flow, support, and 20 more developer resources.'
plans:
- name: Geenie Plans Pricing
  plan_count: 3
  slug: geenie-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 1
  name: Geenie Rate Limits
  slug: geenie-io-rate-limits
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 15.1
      score: 26.4
      weight: 0.15
    base: 30.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.5
  coverage:
    artifact_dirs: 14
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 68.3
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Geenie Authentication
  slug: geenie-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Geenie Domain Security
  slug: geenie-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: geenie-io
tags:
- Company
- MCP
- Amazon
- Advertising
- E-Commerce
- Marketplace Sellers
- Artificial Intelligence
- Analytics
website: https://geenie.io/
---
