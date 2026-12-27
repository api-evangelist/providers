---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
api_count: 1
apis:
- description: Remote streamable-HTTP Model Context Protocol server (registry name io.brandlife/brandlife) for searching and managing brand assets, colors, logos, fonts and guidelines in a BrandLife workspace. Acces
  name: BrandLife MCP Server
  slug: brandlife-mcp-server
artifact_total: 7
common:
- group: company
  title: ''
  type: Newsroom
  url: https://www.brandlife.io/industry/media
- group: operate
  href: https://artifacts.apis.io/brandlife-io/rate-limits/brandlife-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brandlife-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/brandlife-io/plans/brandlife-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brandlife-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/brandlife-io/authentication/brandlife-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brandlife-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/brandlife-io/scopes/brandlife-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/brandlife-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/brandlife-io/conformance/brandlife-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brandlife-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/brandlife-io/well-known/brandlife-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brandlife-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/brandlife-io/hosts/brandlife-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/brandlife-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/brandlife-io/integrations/brandlife-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/brandlife-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/brandlife-io/vendors/brandlife-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/brandlife-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.brandlife.io/security
- group: auth
  href: https://artifacts.apis.io/brandlife-io/security/brandlife-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brandlife-io-domain-security.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.brandlife.io/help-center-categories/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.brandlife.io/get-started
- group: operate
  title: ''
  type: Support
  url: https://www.brandlife.io/help-center
- group: company
  title: ''
  type: Blog
  url: https://www.brandlife.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brandlife.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brandlife.io/terms-of-use
- group: start
  title: ''
  type: Login
  url: https://app.brandlife.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.brandlife.io/try-for-free
- group: build
  title: ''
  type: Integrations
  url: https://www.brandlife.io/product/integrations
- group: company
  title: ''
  type: Website
  url: https://www.brandlife.io/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.brandlife.io/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.brandlife.io/security
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.brandlife.io/mcp
  - status: 401
    url: https://app.brandlife.io/api/mcp
  - status: 200
    url: https://brandlife.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: BrandLife is an AI-powered digital asset management (DAM) and brand management platform, based in Franklin, Tennessee, that helps marketing, design and agency teams organize, find, share and protect digital assets, publish interactive brand guidelines, check brand compliance with AI and run approval workflows. Its machine surface is a remote Model Context Protocol server, listed in the official MCP Registry, that lets an AI client search and manage brand assets, colors, logos, fonts and guidelines after an OAuth sign-in.
image: https://cdn.prod.website-files.com/661843b47f82d8ac62a316db/68d607a05b3916881bb0ea25_Article%20Cover.png
layout: provider
mcp_servers:
- description: Search and manage brand assets, colors, logos, fonts and guidelines in BrandLife.
  name: BrandLife MCP Server
  slug: brandlife
modified: '2026-12-24'
name: BrandLife
nav: Providers
network: true
overview: 'BrandLife is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Asset Management, Brand Management, Marketing, and Artificial Intelligence.


  BrandLife''s developer surface includes authentication, getting-started guide, pricing, support, engineering blog, signup flow, and 18 more developer resources.'
plans:
- name: BrandLife Plans Pricing
  plan_count: 4
  slug: brandlife-io-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: BrandLife Rate Limits
  slug: brandlife-io-rate-limits
scopes:
- name: BrandLife Scopes
  scope_count: 2
  slug: brandlife-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    base: 31.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.88
  coverage:
    artifact_dirs: 12
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 70.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BrandLife Authentication
  slug: brandlife-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BrandLife Domain Security
  slug: brandlife-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brandlife-io
tags:
- Company
- Digital Asset Management
- Brand Management
- Marketing
- Artificial Intelligence
- MCP
website: https://www.brandlife.io/
---
