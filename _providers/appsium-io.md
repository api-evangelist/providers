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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server that lets AI assistants such as Claude, Claude Code and Cursor read an account's App Store data -- keyword ranks, visibility score, change impact, app analytics, s
  name: Appsium MCP Server
  slug: appsium-mcp-server
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/appsium-io/plans/appsium-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appsium-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/appsium-io/cli/appsium-io-cli.yml
  title: ''
  type: CLI
  url: cli/appsium-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/appsium-io/changelog/appsium-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/appsium-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/appsium-io/security/appsium-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/appsium-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/appsium-io/authentication/appsium-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appsium-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/appsium-io/scopes/appsium-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/appsium-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/appsium-io/conformance/appsium-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/appsium-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/appsium-io/mcp/appsium-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/appsium-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/appsium-io/well-known/appsium-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/appsium-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/appsium-io/hosts/appsium-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/appsium-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/appsium-io/integrations/appsium-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/appsium-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/appsium-io/vendors/appsium-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/appsium-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/appsium-io/packages/appsium-io-packages.yml
  title: ''
  type: SDKs
  url: packages/appsium-io-packages.yml
- group: build
  href: https://artifacts.apis.io/appsium-io/packages/appsium-io-packages.yml
  title: ''
  type: Packages
  url: packages/appsium-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://appsium.io/
- group: auth
  href: https://artifacts.apis.io/appsium-io/security/appsium-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appsium-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://appsium.io/features
- group: commercial
  title: ''
  type: Pricing
  url: https://appsium.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://appsium.io/whats-new
- group: company
  title: ''
  type: Blog
  url: https://appsium.io/guides
- group: operate
  title: ''
  type: Support
  url: https://appsium.io/support
- group: start
  title: ''
  type: SignUp
  url: https://app.appsium.io
- group: start
  title: ''
  type: Login
  url: https://app.appsium.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/appsium
- group: commercial
  title: ''
  type: TermsOfService
  url: https://appsium.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://appsium.io/privacy
- group: auth
  title: ''
  type: Security
  url: https://appsium.io/security
- group: other
  title: ''
  type: Subprocessors
  url: https://appsium.io/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://appsium.io/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://appsium.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://appsium.io/dpa
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.appsium.io/mcp
  - status: 200
    url: https://appsium.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Appsium is an App Store Optimization (ASO) workspace for iOS app developers, run by a founder-led studio, covering keyword research, daily rank tracking, competitor watch, review management with AI reply drafts, metadata localization, an AI screenshot studio, a Pre-Review Check for App Review risks, Apple Ads management, app analytics and subscription revenue. Developers and AI agents reach it through a remote MCP server at app.appsium.io/mcp with OAuth sign-in, and through the open-source appsium CLI on npm that scans iOS builds in CI. There is no public REST API.
image: https://appsium.io/assets/favicon-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.appsium.io over streamable HTTP requiring OAuth; 11 tools listed.
  name: Appsium MCP Server
  slug: io-appsium-appsium
modified: '2026-12-24'
name: Appsium
nav: Providers
network: true
overview: 'Appsium is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, App Store Optimization, Mobile App, iOS, and MCP.


  Appsium''s developer surface includes CLI, changelog, authentication, documentation, pricing, engineering blog, support, and 24 more developer resources.'
plans:
- name: Appsium Plans Pricing
  plan_count: 3
  slug: appsium-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Appsium Rate Limits
  slug: appsium-io-rate-limits
scopes:
- name: Appsium Scopes
  scope_count: 1
  slug: appsium-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.15
      facet: regulatory
      mean: 15.1
      score: 56.1
      weight: 0.15
    base: 33.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.06
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 68.3
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 56.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Appsium Authentication
  slug: appsium-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Appsium Domain Security
  slug: appsium-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Appsium Vulnerability Disclosure
  slug: appsium-io-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Appsium Trust Center
  slug: appsium-io-trust-center
  summary_line: trust center published
slug: appsium-io
tags:
- Company
- App Store Optimization
- Mobile App
- iOS
- MCP
- Analytics
- Marketing
website: https://appsium.io/
---
