---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
api_count: 2
apis:
- description: The TRITIUM platform API is Episode Six's real-time RESTful interface for card issuing, issuer processing and ledger management — card program setup, account and ledger operations, transaction process
  name: Episode Six TRITIUM Platform API
  slug: episode-six-tritium-platform-api
- description: 'A Model Context Protocol server published by Episode Six on its own documentation host at https://docs.episodesix.com/mcp, exposing the TRITIUM developer documentation to agents. The endpoint answers '
  name: Episode Six Documentation MCP Server
  slug: episode-six-docs-mcp
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/episode-six/security/episode-six-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/episode-six-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://episodesix.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://episodesix.com/platform/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.episodesix.com/
- group: start
  title: ''
  type: SignUp
  url: https://episodesix.com/access-request
- group: operate
  title: ''
  type: Support
  url: https://episodesix.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://buzz.episodesix.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://buzz.episodesix.com/rss.xml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://episodesix.com/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://episodesix.com/cookie-policy
- group: company
  title: ''
  type: Careers
  url: https://episodesix.com/company/careers
- group: company
  title: ''
  type: Newsroom
  url: https://episodesix.com/newsroom
- group: auth
  title: ''
  type: Compliance
  url: https://episodesix.com/platform/paymentsecurity
- group: design
  href: https://artifacts.apis.io/episode-six/conformance/episode-six-conformance.yml
  title: ''
  type: Conformance
  url: conformance/episode-six-conformance.yml
- group: agent
  href: https://artifacts.apis.io/episode-six/mcp/episode-six-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/episode-six-mcp.yml
- group: auth
  href: https://artifacts.apis.io/episode-six/scopes/episode-six-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/episode-six-scopes.yml
- group: auth
  href: https://artifacts.apis.io/episode-six/authentication/episode-six-authentication.yml
  title: ''
  type: Authentication
  url: authentication/episode-six-authentication.yml
- group: agent
  href: https://artifacts.apis.io/episode-six/well-known/episode-six-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/episode-six-well-known.yml
- group: agent
  href: https://artifacts.apis.io/episode-six/llms/episode-six-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/episode-six-llms.txt
- group: build
  href: https://artifacts.apis.io/episode-six/packages/episode-six-packages.yml
  title: ''
  type: Packages
  url: packages/episode-six-packages.yml
- group: commercial
  href: https://artifacts.apis.io/episode-six/plans/episode-six-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/episode-six-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/episode-six/rate-limits/episode-six-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/episode-six-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/episode-six/lifecycle/episode-six-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/episode-six-lifecycle.yml
- group: other
  title: ''
  type: ForgeGlobalListing
  url: https://forgeglobal.com/episode-six_stock/
- group: other
  href: https://artifacts.apis.io/episode-six/privacy/episode-six-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/episode-six-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/episode-six/compliance/episode-six-compliance.yml
  title: ''
  type: Attestations
  url: compliance/episode-six-compliance.yml
coverage:
  checked: '2026-08-12'
  detail: The TRITIUM API reference at docs.episodesix.com answers every path with an "Access Restricted — provide your access code" screen and 307-redirects docs.json, llms.txt and every deep path to /login, with the only route in being the "Request access to our documentation and APIs" contact-sales form at episodesix.com/access-request.
  evidence:
  - status: 307
    url: https://docs.episodesix.com/docs.json
  - status: 307
    url: https://docs.episodesix.com/llms.txt
  - status: 200
    url: https://docs.episodesix.com/
  - status: 200
    url: https://episodesix.com/access-request
  reason: sales-gate
  state: gated
created: '2026-08-12'
description: Episode Six is a global payment technology company founded in 2015 by John Mitchell, Chermaine Hu and Futeh Kao that supplies banks, fintechs and brands with a cloud-native card issuing and ledger management platform marketed as TRITIUM. The platform is described by the company as an API-first open architecture delivering real-time RESTful API processing for credit, debit, prepaid, commercial, installment and virtual card programs alongside a parallel ledger supporting virtual accounts, revolving credit, installments, loans, interest-bearing and term deposits, multi-currency and negative balance accounts. Episode Six operates in 45+ countries with staff in 20 countries, and states it is a PCI DSS Level 1 Service Provider that is SOC 2 Type II audited and uses GDPR as its global data baseline. Its API documentation is published at docs.episodesix.com behind an access-code gate, so no public OpenAPI is available.
image: https://episodesix.com/hubfs/Home%20Page%20Featured%20Image%20Oct2025.png
layout: provider
mcp_servers:
- description: A Model Context Protocol server Episode Six serves from its own documentation host. It exposes the TRITIUM developer documentation to agents. It is not a TRITIUM platform (card issuing / ledger) MCP s
  name: Episode Six MCP Server
  slug: episode-six-docs
modified: '2026-08-12'
name: Episode Six
nav: Providers
network: true
overview: 'Episode Six is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Card Issuing, Issuer Processing, and Ledger.


  Episode Six''s developer surface includes documentation, signup flow, support, engineering blog, authentication, and 21 more developer resources.'
plans:
- name: Episode Six Plans Pricing
  plan_count: 0
  slug: episode-six-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Episode Six Rate Limits
  slug: episode-six-rate-limits
scopes:
- name: Episode Six Scopes
  scope_count: 1
  slug: episode-six-scopes
  summary_line: 1 scope · authorizationCode/clientCredentials
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 19.5
      score: 28.5
      weight: 0.15
    base: 21.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.41
  coverage:
    artifact_dirs: 18
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 65.0
    operational_transparency: 0.0
  previous_composite: 22.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/episode-six/episode-six-2026-09-02T145414.png
security:
- kind: authentication
  name: Episode Six Authentication
  slug: episode-six-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Episode Six Domain Security
  slug: episode-six-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: episode-six
tags:
- Company
- Payments
- Card Issuing
- Issuer Processing
- Ledger
- Banking
- Financial Services
- Embedded Finance
- Fintech
- Virtual Accounts
- Virtual Cards
- Credit
- Prepaid
- Multi-Currency
website: https://episodesix.com/
---
