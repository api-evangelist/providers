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
  - scopes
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server that lets an AI assistant read CoreFeeds projects, rules, catalog previews, runs, audit log, usage and A/B tests, and, when the organization allows changes, create
  name: CoreFeeds MCP Server
  slug: corefeeds-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/corefeeds-io/rate-limits/corefeeds-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corefeeds-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/corefeeds-io/plans/corefeeds-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corefeeds-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/corefeeds-io/changelog/corefeeds-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/corefeeds-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/corefeeds-io/conventions/corefeeds-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/corefeeds-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/corefeeds-io/authentication/corefeeds-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corefeeds-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/corefeeds-io/scopes/corefeeds-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/corefeeds-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/corefeeds-io/llms/corefeeds-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corefeeds-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/corefeeds-io/mcp/corefeeds-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/corefeeds-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/corefeeds-io/well-known/corefeeds-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corefeeds-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/corefeeds-io/hosts/corefeeds-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/corefeeds-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/corefeeds-io/integrations/corefeeds-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/corefeeds-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/corefeeds-io/security/corefeeds-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corefeeds-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.corefeeds.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.corefeeds.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.corefeeds.io/getting-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.corefeeds.io/whats-new/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.corefeeds.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://manager.corefeeds.io/register
- group: start
  title: ''
  type: Login
  url: https://manager.corefeeds.io/
- group: operate
  title: ''
  type: Support
  url: https://www.corefeeds.io/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.corefeeds.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.corefeeds.io/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/corefeeds
- group: other
  title: ''
  type: Subprocessors
  url: https://www.corefeeds.io/subprocessors/
- group: other
  title: ''
  type: DataResidency
  url: https://www.corefeeds.io/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.corefeeds.io/privacy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.corefeeds.io/dpa/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.corefeeds.io/mcp
  - status: 200
    url: https://corefeeds.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: CoreFeeds is an AI-native product feed management platform published by ADDITIZ (France). It imports product catalogs from web addresses, FTP/SFTP, S3, Google Sheets, WooCommerce and PrestaShop, transforms them with rules and mapping tables, and publishes feeds for Google Merchant Center, Meta, marketplaces, ChatGPT and custom channels, with feed A/B tests measured against Google Ads and Merchant Center. Instead of a built-in chatbot it exposes a remote MCP server (OAuth or personal API token) so customers drive feeds from Claude, ChatGPT, Gemini or any MCP client; a REST API described in OpenAPI is available to token holders. Data is hosted in the European Union.
image: https://www.corefeeds.io/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.corefeeds.io over streamable HTTP requiring OAuth; 45 tools listed.
  name: CoreFeeds MCP server
  slug: corefeeds-mcp-server
modified: '2026-12-24'
name: CoreFeeds
nav: Providers
network: true
overview: 'CoreFeeds is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Product Feeds, E-Commerce, Google Shopping, Marketplace, and MCP.


  CoreFeeds'' developer surface includes changelog, authentication, documentation, getting-started guide, pricing, signup flow, support, and 20 more developer resources.'
plans:
- name: CoreFeeds Plans Pricing
  plan_count: 3
  slug: corefeeds-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 3
  name: CoreFeeds Rate Limits
  slug: corefeeds-io-rate-limits
scopes:
- name: CoreFeeds Scopes
  scope_count: 3
  slug: corefeeds-io-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.79
      facet: regulatory
      mean: 15.1
      score: 40.4
      weight: 0.15
    base: 33.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.26
  coverage:
    artifact_dirs: 14
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CoreFeeds Authentication
  slug: corefeeds-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CoreFeeds Domain Security
  slug: corefeeds-io-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: corefeeds-io
tags:
- Product Feeds
- E-Commerce
- Google Shopping
- Marketplace
- MCP
- Catalog Management
- AI Agents
- Marketing
website: https://www.corefeeds.io/
---
