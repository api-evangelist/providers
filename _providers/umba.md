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
  - sandbox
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
  score: 27.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Banking for platforms on Umba Microfinance Bank in Kenya: open named accounts for the businesses a platform serves, collect bank transfers and M-Pesa (including STK push) into them, pay out over PesaL'
  name: Umba Partner API
  slug: partner-api
- description: Quote and issue Umba bid bonds from a Trade Finance Agent or agent platform in one call, with Umba Microfinance Bank as guarantor, a guarantee PDF on issue, verifiable Umba references, and webhooks fo
  name: Umba Trade Finance API
  slug: trade-finance-api
- description: A remote Model Context Protocol server Umba advertises through its own OAuth protected-resource metadata on api.umba.com. Clients authorize with OAuth 2.1 (authorization code with PKCE, dynamic client
  name: Umba Actions (MCP)
  slug: actions-mcp
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/umba/rate-limits/umba-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/umba-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/umba/plans/umba-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/umba-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/umba/conventions/umba-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/umba-conventions.yml
- group: design
  href: https://artifacts.apis.io/umba/conventions/umba-conventions.yml
  title: ''
  type: Conventions
  url: conventions/umba-conventions.yml
- group: start
  href: https://artifacts.apis.io/umba/sandbox/umba-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/umba-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/umba/authentication/umba-authentication.yml
  title: ''
  type: Authentication
  url: authentication/umba-authentication.yml
- group: auth
  href: https://artifacts.apis.io/umba/scopes/umba-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/umba-scopes.yml
- group: agent
  href: https://artifacts.apis.io/umba/mcp/umba-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/umba-mcp.yml
- group: agent
  href: https://artifacts.apis.io/umba/well-known/umba-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/umba-well-known.yml
- group: other
  href: https://artifacts.apis.io/umba/hosts/umba-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/umba-hosts.yml
- group: build
  href: https://artifacts.apis.io/umba/integrations/umba-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/umba-integration-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://umba.com/docs/Umba-Banking-Tariff-Guide-2026.pdf
- group: auth
  href: https://artifacts.apis.io/umba/security/umba-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/umba-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.umba.com
- group: start
  title: ''
  type: SignUp
  url: https://umba.com/partners/get-started
- group: start
  title: ''
  type: Login
  url: https://umba.com/sign-in
- group: company
  title: ''
  type: Blog
  url: https://umba.com/kenya/blog
- group: operate
  title: ''
  type: Support
  url: https://umba.com/kenya/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://umba.com/kenya/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://umba.com/kenya/transparency
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/umba
- group: company
  title: ''
  type: Newsroom
  url: https://umba.com/kenya/press-page
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://umba.com/kenya/transparency
created: '2026-12-24'
description: Umba is a digital bank licensed by the Central Bank of Kenya that provides savings, loan and payment services through its mobile app and website. It offers personal banking products such as high‑interest savings and logbook car loans, as well as business banking features including bulk payments, international transfers and trade finance. The platform also supplies partner APIs for accounts, collections, payouts and bid‑bond issuance.
image: https://umba.com/opengraph-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.umba.com over streamable HTTP requiring OAuth.
  name: Umba Actions
  slug: umba-actions
modified: '2026-12-24'
name: Umba
nav: Providers
network: true
overview: 'Umba is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Savings, Loans, Payments, Business Banking, and Consumer Banking.


  Umba''s developer surface includes sandbox, authentication, documentation, signup flow, engineering blog, support, and 17 more developer resources.'
plans:
- name: Umba Plans Pricing
  plan_count: 1
  slug: umba-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Umba Rate Limits
  slug: umba-rate-limits
scopes:
- name: Umba Scopes
  scope_count: 2
  slug: umba-scopes
  summary_line: 2 scopes
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.4
      score: 23.8
      weight: 0.15
    base: 25.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.19
  coverage:
    artifact_dirs: 13
    catalog_earned: 51.0
    catalog_earned_first_party: 16.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.7
    operational_transparency: 23.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Umba Authentication
  slug: umba-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Umba Domain Security
  slug: umba-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: umba
tags:
- Savings
- Loans
- Payments
- Business Banking
- Consumer Banking
- Trade Finance
website: https://www.umba.com
---
