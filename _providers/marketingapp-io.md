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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 16.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) that lets an AI agent read a marketingapp.io workspace - brand context, Reels, tests, measurements, scores, saved research and Reel analyses - an
  name: marketingapp.io MCP Server
  slug: marketingapp-mcp-server
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/marketingapp-io/rate-limits/marketingapp-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/marketingapp-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/marketingapp-io/plans/marketingapp-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marketingapp-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/marketingapp-io/conventions/marketingapp-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/marketingapp-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/marketingapp-io/authentication/marketingapp-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marketingapp-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/marketingapp-io/errors/marketingapp-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/marketingapp-io-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/marketingapp-io/llms/marketingapp-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marketingapp-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/marketingapp-io/mcp/marketingapp-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/marketingapp-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/marketingapp-io/hosts/marketingapp-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/marketingapp-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/marketingapp-io/integrations/marketingapp-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/marketingapp-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/marketingapp-io/vendors/marketingapp-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/marketingapp-io-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://marketingapp.io/agent
- group: auth
  href: https://artifacts.apis.io/marketingapp-io/security/marketingapp-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marketingapp-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marketingapp.io/
- group: docs
  title: ''
  type: Documentation
  url: https://marketingapp.io/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://marketingapp.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.marketingapp.io/login
- group: start
  title: ''
  type: SignUp
  url: https://marketingapp.io/app/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marketingapp.io/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marketingapp.io/legal/terms
- group: other
  title: ''
  type: Subprocessors
  url: https://marketingapp.io/legal/providers
- group: other
  title: ''
  type: DataResidency
  url: https://marketingapp.io/legal/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://marketingapp.io/legal/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://marketingapp.io/legal/privacy
created: '2026-12-25'
description: marketingapp.io is an Instagram Reels testing workspace operated by Pavlovic Media (Dimitrije Pavlovic, a Swiss sole proprietorship). Creators and small businesses change one variable per Reel, record views at about 24 hours, 3 days and 7 days, and get a share, repeat or drop verdict against their own baseline. It also researches public Reels, publishes to connected Instagram accounts, runs a comment and message inbox with keyword automations, and offers a Telegram video-editor bot. AI agents such as Claude Code, Codex, Cursor and OpenCode read and write the workspace through a remote, token-authenticated MCP server.
image: https://marketingapp.io/static/images/og/homepage.png
layout: provider
mcp_servers:
- description: Remote MCP server at marketingapp.io over streamable HTTP requiring an API key; 19 tools listed.
  name: marketingapp.io MCP server
  slug: marketingapp
modified: '2026-12-25'
name: marketingapp.io
nav: Providers
network: true
overview: 'marketingapp.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Instagram, Social Media, and Video.


  marketingapp.io''s developer surface includes authentication, getting-started guide, documentation, pricing, signup flow, and 18 more developer resources.'
plans:
- name: marketingapp.io Plans Pricing
  plan_count: 1
  slug: marketingapp-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: marketingapp.io Rate Limits
  slug: marketingapp-io-rate-limits
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 27.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.37
  coverage:
    artifact_dirs: 13
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: marketingapp.io Authentication
  slug: marketingapp-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: marketingapp.io Domain Security
  slug: marketingapp-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: marketingapp-io
tags:
- Company
- Marketing
- Instagram
- Social Media
- Video
- Analytics
- MCP
- AI Agents
website: https://marketingapp.io/
---
