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
  score: 24.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Free public MCP server (Streamable HTTP) that checks whether a brand, product or company name is available as a US trademark, scores similar USPTO marks by conflict risk and suggests Nice classes. Ano
  name: Arcangel Trademark Search MCP
  slug: trademark-search-mcp
- description: Hosted MCP server that lets an AI assistant read a user's Arcangel patents, trademarks and deadlines and create or edit trademark application drafts and saved companies. Auth is OAuth (Sign in with Ar
  name: Arcangel Account MCP
  slug: account-mcp
- description: REST bot API that accepts the same bot token as the account MCP server. The connect-bot page documents it under the /api/bot/v0 path; no public reference or OpenAPI is published.
  name: Arcangel Bot API
  slug: bot-api
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/arcangel-ai/rate-limits/arcangel-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arcangel-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arcangel-ai/plans/arcangel-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arcangel-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/arcangel-ai/conventions/arcangel-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arcangel-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/arcangel-ai/authentication/arcangel-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arcangel-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/arcangel-ai/scopes/arcangel-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/arcangel-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/arcangel-ai/conformance/arcangel-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arcangel-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arcangel-ai/llms/arcangel-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arcangel-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/arcangel-ai/well-known/arcangel-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arcangel-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/arcangel-ai/hosts/arcangel-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/arcangel-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/arcangel-ai/integrations/arcangel-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/arcangel-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/arcangel-ai/vendors/arcangel-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/arcangel-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/arcangel-ai/packages/arcangel-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/arcangel-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/arcangel-ai/packages/arcangel-ai-packages.yml
  title: ''
  type: Packages
  url: packages/arcangel-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/arcangel-ai/security/arcangel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcangel-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arcangel.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.arcangel.ai/resources
- group: start
  title: ''
  type: GettingStarted
  url: https://www.arcangel.ai/connect-bot
- group: commercial
  title: ''
  type: Pricing
  url: https://www.arcangel.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.arcangel.ai/signup
- group: start
  title: ''
  type: Login
  url: https://www.arcangel.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arcangel.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arcangel.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.arcangel.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://www.arcangel.ai/articles
- group: operate
  title: ''
  type: FAQ
  url: https://www.arcangel.ai/faq
- group: company
  title: ''
  type: About
  url: https://www.arcangel.ai/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.arcangel.ai/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.arcangel.ai/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.arcangel.ai/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://www.arcangel.ai/api/mcp
  - status: 200
    url: https://arcangel.ai/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Arcangel AI (Arcangel App, Inc., a Delaware corporation in East Brunswick, NJ) is a patent and trademark filing platform for independent inventors, founders, students and teams. Its AI assistant, Halo, turns a plain-language description, a document or a GitHub repository into a patent or trademark filing, with independent USPTO-licensed attorneys reviewing where it matters. For AI agents it runs a free public trademark-availability MCP server, a hosted account MCP server secured with OAuth (bot:read / bot:write) or bot tokens, a local stdio MCP package on npm, and a REST bot API. Arcangel AI is not a law firm.
image: https://www.arcangel.ai/apple-touch-icon.png
layout: provider
mcp_servers:
- description: ''
  name: Arcangel AI MCP Server
  slug: trademark
- description: ''
  name: MCP Server (account, sign-in required)
  slug: mcp-server-account-sign-in-required
- description: ''
  name: Arcangel AI MCP Server
  slug: mcp
modified: '2026-12-24'
name: Arcangel AI
nav: Providers
network: true
overview: 'Arcangel AI is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Patents, Trademarks, Intellectual Property, and Legal Tech.


  Arcangel AI''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, support, engineering blog, and 22 more developer resources.'
plans:
- name: Arcangel AI Plans Pricing
  plan_count: 9
  slug: arcangel-ai-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: Arcangel AI Rate Limits
  slug: arcangel-ai-rate-limits
scopes:
- name: Arcangel AI Scopes
  scope_count: 2
  slug: arcangel-ai-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.49
      facet: regulatory
      mean: 15.1
      score: 38.4
      weight: 0.15
    base: 34.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.79
  coverage:
    artifact_dirs: 15
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 80.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Arcangel AI Authentication
  slug: arcangel-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Arcangel AI Domain Security
  slug: arcangel-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arcangel-ai
tags:
- Company
- Patents
- Trademarks
- Intellectual Property
- Legal Tech
- Artificial Intelligence
- MCP
website: https://www.arcangel.ai/
---
