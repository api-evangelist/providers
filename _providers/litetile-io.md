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
- description: Official remote MCP server (streamable HTTP) that lets an AI assistant read a litetile site and draft pages, sections, translations, brand, header, footer, menus, media and tool connections as drafts,
  name: litetile MCP Server
  slug: litetile-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/litetile-io/rate-limits/litetile-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/litetile-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/litetile-io/plans/litetile-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/litetile-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/litetile-io/changelog/litetile-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/litetile-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/litetile-io/conventions/litetile-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/litetile-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/litetile-io/authentication/litetile-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/litetile-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/litetile-io/scopes/litetile-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/litetile-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/litetile-io/conformance/litetile-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/litetile-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/litetile-io/llms/litetile-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/litetile-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/litetile-io/well-known/litetile-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/litetile-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/litetile-io/hosts/litetile-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/litetile-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/litetile-io/integrations/litetile-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/litetile-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/litetile-io/vendors/litetile-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/litetile-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/litetile-io/security/litetile-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/litetile-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://litetile.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.litetile.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.litetile.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.litetile.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.litetile.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.litetile.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.litetile.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.litetile.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.litetile.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.litetile.io/privacy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.litetile.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.litetile.io/docs/troubleshooting
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://app.litetile.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://app.litetile.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://app.litetile.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.litetile.io/api/mcp
  - status: 401
    url: https://www.litetile.io/graphql
  - status: 401
    url: https://www.litetile.io/mcp
  - status: 200
    url: https://litetile.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: 'litetile is a website builder for small businesses from DONEC SARL (trading as eDonec, Tunis), where professionally designed sections follow your brand settings and you add your words and publish. Its developer surface is an official remote MCP server at app.litetile.io/api/mcp, listed in the official MCP registry and in the Claude and ChatGPT connector directories: assistants sign in with OAuth (PKCE, dynamic client registration) or a per-site bearer token, and can read sites and draft pages, blocks, brand, media and settings, while publishing stays with the human owner.'
image: https://media.litetile.app/media/6eee3550-99b4-4494-8fc5-d588d1e67e1e/eb1981ca-0c81-47cc-aa8a-ea0839ced8aa.svg
layout: provider
mcp_servers:
- description: 'Build and edit litetile websites: pages, blocks, brand, media and settings, saved as drafts.'
  name: litetile MCP server manifest
  slug: io-litetile-mcp
modified: '2026-12-25'
name: litetile
nav: Providers
network: true
overview: 'litetile is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Website Builder, MCP, AI Assistant, and Small Business.


  litetile''s developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, pricing, signup flow, and 21 more developer resources.'
plans:
- name: litetile Plans Pricing
  plan_count: 2
  slug: litetile-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 2
  name: litetile Rate Limits
  slug: litetile-io-rate-limits
scopes:
- name: litetile Scopes
  scope_count: 2
  slug: litetile-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.18
      facet: regulatory
      mean: 17.9
      score: 39.1
      weight: 0.15
    base: 32.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.73
  coverage:
    artifact_dirs: 15
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: litetile Authentication
  slug: litetile-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: litetile Domain Security
  slug: litetile-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: litetile-io
tags:
- Company
- Website Builder
- MCP
- AI Assistant
- Small Business
- No-Code
- OAuth
website: https://litetile.io/
---
