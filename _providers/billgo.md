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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The GraphQL API behind the BillGO Exchange biller portal. A live graphql-java server answers POST requests at https://exchange.billgo.com/graphql; schema introspection is disabled by the server, so no
  name: BillGO Exchange GraphQL API
  slug: billgo-exchange-graphql-api
artifact_total: 6
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://billgo.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/billgo/security/billgo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/billgo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/billgo/security/billgo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/billgo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://billgo.com/
- group: company
  title: ''
  type: Blog
  url: https://billgo.com/blog
- group: operate
  title: ''
  type: Support
  url: https://billgo.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://start.billgo.com/
- group: start
  title: ''
  type: Login
  url: https://exchange.billgo.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://billgo.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://billgo.com/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://billgo.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://billgo.com/security
- group: operate
  title: ''
  type: StatusPage
  url: https://billgo.statuspage.io/
- group: agent
  href: https://artifacts.apis.io/billgo/well-known/billgo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/billgo-well-known.yml
- group: auth
  href: https://artifacts.apis.io/billgo/authentication/billgo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/billgo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/billgo/scopes/billgo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/billgo-scopes.yml
- group: design
  href: https://artifacts.apis.io/billgo/conformance/billgo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/billgo-conformance.yml
- group: design
  href: https://artifacts.apis.io/billgo/conventions/billgo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/billgo-conventions.yml
- group: design
  href: https://artifacts.apis.io/billgo/lifecycle/billgo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/billgo-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/billgo/llms/billgo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/billgo-llms.txt
- group: commercial
  href: https://artifacts.apis.io/billgo/terms/billgo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/billgo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/billgo/privacy/billgo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/billgo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/billgo/compliance/billgo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/billgo-compliance.yml
- group: other
  href: https://artifacts.apis.io/billgo/eligibility/billgo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/billgo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/billgo/ai-preferences/billgo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/billgo-ai-preferences.yml
coverage:
  checked: '2026-08-07'
  detail: docs.billgo.com — the only BillGO developer reference — is a private ReadMe project that answers every path, including /reference and /openapi.json, with an HTTP 302 to https://dash.readme.com/to/billgo-group, so no contract, endpoint list or auth guide is readable without a BillGO account; the live GraphQL endpoint at exchange.billgo.com/graphql confirms the API exists but returns "Introspection has been disabled for this request".
  evidence:
  - status: 302
    url: https://docs.billgo.com/reference
  - status: 302
    url: https://docs.billgo.com/openapi.json
  - status: 200
    url: https://exchange.billgo.com/graphql
  - status: 404
    url: https://billgo.com/developers
  reason: partner-login
  state: gated
created: '2026-08-07'
description: BillGO is a Fort Collins, Colorado bill-payment technology company founded in 2015 that operates a real-time payments network connecting financial institutions, fintechs and billers. Its BillGO Exchange platform lets billers of any size receive electronic payments over ACH and one-time-use virtual cards instead of paper checks, and lets banks and credit unions embed real-time bill pay into their own applications. The Exchange web application at exchange.billgo.com is driven by a live GraphQL API with Okta-hosted OpenID Connect sign-in; the developer reference at docs.billgo.com is a private ReadMe project that redirects anonymous visitors to a login.
image: https://billgo.com/hubfs/raw_assets/public/Billgo_January2023/images/Logo_Deep_Full.svg
layout: provider
mcp_servers:
- description: Remote MCP server at docs.billgo.com over HTTP.
  name: BillGO MCP Server
  slug: billgo
modified: '2026-10-06'
name: BillGO
nav: Providers
network: true
overview: 'BillGO is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Bill Pay, Financial Services, Banking, and ACH.


  BillGO''s developer surface includes engineering blog, support, signup flow, authentication, and 21 more developer resources.'
random_paper: 33
scopes:
- name: BillGO Scopes
  scope_count: 8
  slug: billgo-scopes
  summary_line: 8 scopes · authorizationCode
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.61
      facet: regulatory
      mean: 19.5
      score: 36.9
      weight: 0.15
    base: 25.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.8
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 68.3
    operational_transparency: 23.8
  previous_composite: 27.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 36.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/billgo/billgo-2026-08-07T162429.png
security:
- kind: authentication
  name: BillGO Authentication
  slug: billgo-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: BillGO Domain Security
  slug: billgo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: BillGO Trust Center
  slug: billgo-trust-center
  summary_line: SOC 2 Type II, SOC 1 Type I, PCI DSS Level 1 (via service providers)
slug: billgo
tags:
- Payments
- Bill Pay
- Financial Services
- Banking
- ACH
- Virtual Cards
- Fintech
- GraphQL
website: https://billgo.com/
---
