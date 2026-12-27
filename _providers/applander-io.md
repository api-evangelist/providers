---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (streamable HTTP) that exposes AppLander account resources as tools: apps and submit readiness, landing page sections and features, privacy policy, terms and cooki'
  name: AppLander MCP Server
  slug: applander-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/applander-io/rate-limits/applander-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/applander-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/applander-io/plans/applander-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/applander-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/applander-io/security/applander-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/applander-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/applander-io/authentication/applander-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/applander-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/applander-io/scopes/applander-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/applander-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/applander-io/llms/applander-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/applander-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/applander-io/mcp/applander-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/applander-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/applander-io/well-known/applander-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/applander-io-security.txt
- group: auth
  href: https://artifacts.apis.io/applander-io/well-known/applander-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/applander-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/applander-io/well-known/applander-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/applander-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/applander-io/hosts/applander-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/applander-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/applander-io/vendors/applander-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/applander-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/applander-io/security/applander-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/applander-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/applander-io/security/applander-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/applander-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://applander.io/
- group: company
  title: ''
  type: Blog
  url: https://applander.io/blog
- group: start
  title: ''
  type: Login
  url: https://applander.io/users/sign_in
- group: start
  title: ''
  type: SignUp
  url: https://applander.io/users/sign_up
- group: company
  title: ''
  type: Newsroom
  url: https://applander.io/announcements
- group: commercial
  title: ''
  type: Pricing
  url: https://applander.io/plans
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://applander.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://applander.io/terms
- group: operate
  title: ''
  type: Support
  url: https://applander.io/contact
- group: other
  title: ''
  type: Features
  url: https://applander.io/features
- group: company
  title: ''
  type: About
  url: https://applander.io/about
- group: other
  title: ''
  type: X
  url: https://x.com/applander
- group: other
  title: ''
  type: Subprocessors
  url: https://applander.io/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://applander.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://applander.io/cookies
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://applander.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://applander.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.applander.io/mcp
  - status: 401
    url: https://applander.io/mcp
  - status: 200
    url: https://applander.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'AppLander is a hosted web-presence platform for mobile apps, operated by buzzjective GmbH in Berlin, Germany. From one dashboard it hosts what the App Store and Google Play ask for: a landing page, generated privacy policy, terms of service and cookie policy, support page and ticket inbox, Google Play account-deletion page, FAQs, changelog, status page, guides, blog and app-ads.txt, each on the app''s own subdomain and translatable into several languages. It ships a remote MCP server at applander.io/mcp, authenticated with OAuth 2.1 in the browser, so Claude, Cursor, VS Code and other MCP clients can build and manage every page; Pro plans also include a REST API with dashboard-issued keys for changelog, tickets, status components and deletion requests.'
image: https://applander.io/assets/opengraph-0ad891b3.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at applander.io over streamable HTTP requiring OAuth; 26 tools listed.
  name: AppLander MCP Server
  slug: io-applander-applander
modified: '2026-12-24'
name: AppLander
nav: Providers
network: true
overview: 'AppLander is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile App, App Store, Landing Pages, and Privacy Policy.


  AppLander''s developer surface includes authentication, engineering blog, signup flow, pricing, support, and 26 more developer resources.'
plans:
- name: AppLander Plans Pricing
  plan_count: 2
  slug: applander-io-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: AppLander Rate Limits
  slug: applander-io-rate-limits
scopes:
- name: AppLander Scopes
  scope_count: 1
  slug: applander-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.85
      facet: regulatory
      mean: 15.1
      score: 54.1
      weight: 0.15
    base: 29.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.07
  coverage:
    artifact_dirs: 12
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 86.7
    operational_transparency: 33.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 54.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AppLander Authentication
  slug: applander-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AppLander Domain Security
  slug: applander-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: AppLander Vulnerability Disclosure
  slug: applander-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: applander-io
tags:
- Company
- Mobile App
- App Store
- Landing Pages
- Privacy Policy
- Legal Documents
- MCP
- Status Pages
- Customer Service
website: https://applander.io/
---
