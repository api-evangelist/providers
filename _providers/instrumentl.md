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
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Instrumentl's authenticated remote Model Context Protocol (MCP) server, exposing the grant-management platform to AI agents. Access is gated by OAuth 2.0 (authorization code + PKCE, dynamic client reg
  name: Instrumentl MCP Server
  slug: instrumentl-mcp-server
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/instrumentl/mcp/instrumentl-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/instrumentl-mcp.yml
- group: auth
  href: https://artifacts.apis.io/instrumentl/authentication/instrumentl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/instrumentl-authentication.yml
- group: auth
  href: https://artifacts.apis.io/instrumentl/scopes/instrumentl-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/instrumentl-scopes.yml
- group: design
  href: https://artifacts.apis.io/instrumentl/conventions/instrumentl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/instrumentl-conventions.yml
- group: agent
  href: https://artifacts.apis.io/instrumentl/llms/instrumentl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instrumentl-llms.txt
- group: agent
  href: https://artifacts.apis.io/instrumentl/well-known/instrumentl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/instrumentl-well-known.yml
- group: auth
  href: https://artifacts.apis.io/instrumentl/well-known/instrumentl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/instrumentl-security.txt
- group: design
  href: https://artifacts.apis.io/instrumentl/lifecycle/instrumentl-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/instrumentl-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.instrumentl.com
- group: auth
  href: https://artifacts.apis.io/instrumentl/security/instrumentl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/instrumentl-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://instrumentl.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/instrumentl/security/instrumentl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instrumentl-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://help.instrumentl.com
- group: company
  title: ''
  type: Blog
  url: https://www.instrumentl.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/instrumentl
- group: commercial
  title: ''
  type: Pricing
  url: https://www.instrumentl.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.instrumentl.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.instrumentl.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.instrumentl.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.instrumentl.com/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://instrumentl.com
- group: commercial
  href: https://artifacts.apis.io/instrumentl/terms/instrumentl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/instrumentl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/instrumentl/privacy/instrumentl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/instrumentl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/instrumentl/eligibility/instrumentl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/instrumentl-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/instrumentl/ai-preferences/instrumentl-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/instrumentl-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/instrumentl/data-license/instrumentl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/instrumentl-data-license.yml
created: '2026-07-17'
description: Instrumentl is the all-in-one grant management platform for nonprofits and grant-writing consultants, helping 5,500+ organizations discover, apply for, and manage grants across the full funding lifecycle. Its Discover capability uses AI-powered matching across 35,000+ active grant opportunities; Apply provides AI-assisted proposal drafting trained on an organization's own winning proposals and funder insights; and Manage handles post-award administration, spend-down tracking, compliance monitoring, and deadline management. Instrumentl maintains a grants database and a 450,000+ funder Foundation Directory built from IRS Form 990 filings, and exposes an authenticated remote MCP server (mcp.instrumentl.com) for agent access.
image: https://static-assets.instrumentl.com/assets/open-graph-image-7aeb77fce8b2e99a998345583d30006a4f24546304a720cb2a2c7c97372f6212.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.instrumentl.com over HTTP.
  name: Instrumentl MCP Server
  slug: instrumentl
modified: '2026-07-19'
name: Instrumentl
nav: Providers
network: true
overview: 'Instrumentl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Grants, Non-Profit, Fundraising, and Grant Management.


  Instrumentl''s developer surface includes authentication, support, engineering blog, pricing, signup flow, and 21 more developer resources.'
random_paper: 21
scopes:
- name: Instrumentl Scopes
  scope_count: 2
  slug: instrumentl-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    base: 24.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.63
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 27.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/instrumentl/instrumentl-2026-07-25T222622.png
security:
- kind: authentication
  name: Instrumentl Authentication
  slug: instrumentl-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: Instrumentl Domain Security
  slug: instrumentl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Instrumentl Vulnerability Disclosure
  slug: instrumentl-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: instrumentl
tags:
- Company
- Grants
- Non-Profit
- Fundraising
- Grant Management
- Foundation Data
- Philanthropy
- MCP
website: https://instrumentl.com
---
