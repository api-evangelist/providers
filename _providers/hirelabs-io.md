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
  band: agent-ready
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (streamable HTTP, OAuth 2.0 with PKCE) that lets an AI assistant work a Hirelabs recruiting workspace: check plan usage, create roles, run AI talent searches, read matched profiles, '
  name: Hirelabs MCP Server
  slug: hirelabs-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/hirelabs-io/rate-limits/hirelabs-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hirelabs-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hirelabs-io/plans/hirelabs-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hirelabs-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hirelabs-io/conventions/hirelabs-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hirelabs-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://hirelabs.io/support
- group: auth
  href: https://artifacts.apis.io/hirelabs-io/authentication/hirelabs-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hirelabs-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hirelabs-io/scopes/hirelabs-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hirelabs-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/hirelabs-io/conformance/hirelabs-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hirelabs-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hirelabs-io/llms/hirelabs-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hirelabs-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/hirelabs-io/well-known/hirelabs-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hirelabs-io-security.txt
- group: agent
  href: https://artifacts.apis.io/hirelabs-io/well-known/hirelabs-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hirelabs-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/hirelabs-io/hosts/hirelabs-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hirelabs-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/hirelabs-io/integrations/hirelabs-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hirelabs-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hirelabs-io/vendors/hirelabs-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hirelabs-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://hirelabs.io/
- group: auth
  href: https://artifacts.apis.io/hirelabs-io/security/hirelabs-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hirelabs-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hirelabs-io/security/hirelabs-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hirelabs-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://hirelabs.io/docs/mcp
- group: company
  title: ''
  type: Blog
  url: https://hirelabs.io/blog
- group: start
  title: ''
  type: Login
  url: https://hirelabs.io/app/login
- group: start
  title: ''
  type: SignUp
  url: https://hirelabs.io/app/signup
- group: operate
  title: ''
  type: Support
  url: https://hirelabs.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hirelabs.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hirelabs.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://hirelabs.io/#pricing
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://hirelabs.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://hirelabs.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://hirelabs.io/mcp
  - status: 200
    url: https://hirelabs.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Hirelabs is a recruiting platform for hiring teams looking for native iGaming and web3 talent. Candidates come from the Hirelabs-run job boards igamingjobs.io and web3vacancy.com, where they created a profile and opted in to be found. Recruiters paste a role, AI search ranks the people who fit with the evidence behind each score, and recruiters message them directly; contact details are exchanged when both sides tap Connect. Hirelabs publishes a remote MCP server at https://hirelabs.io/mcp, signed in with OAuth, so AI assistants can create roles, run AI searches, read matches and profiles, save people and send messages under the same plan limits as the website.
image: https://hirelabs.io/static/og/og-hirelabs-v3.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at hirelabs.io over streamable HTTP requiring OAuth; 16 tools listed.
  name: Hirelabs MCP server
  slug: io-hirelabs-hirelabs
modified: '2026-12-25'
name: Hirelabs
nav: Providers
network: true
overview: 'Hirelabs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Hiring, iGaming, and Web3.


  Hirelabs'' developer surface includes authentication, documentation, engineering blog, signup flow, support, pricing, and 20 more developer resources.'
plans:
- name: Hirelabs Plans Pricing
  plan_count: 3
  slug: hirelabs-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 10
  name: Hirelabs Rate Limits
  slug: hirelabs-io-rate-limits
scopes:
- name: Hirelabs Scopes
  scope_count: 4
  slug: hirelabs-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.23
      facet: regulatory
      mean: 15.1
      score: 43.3
      weight: 0.15
    base: 33.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.79
  coverage:
    artifact_dirs: 14
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 85.0
    operational_transparency: 38.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Hirelabs Authentication
  slug: hirelabs-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hirelabs Domain Security
  slug: hirelabs-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Hirelabs Vulnerability Disclosure
  slug: hirelabs-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hirelabs-io
tags:
- Company
- Recruiting
- Hiring
- iGaming
- Web3
- Talent Search
- Artificial Intelligence
- MCP
website: https://hirelabs.io/
---
