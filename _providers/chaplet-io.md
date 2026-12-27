---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    mcp_registry_listing: hosted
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
  score: 30.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP) that lets an AI assistant read computers, groups, jobs, alerts, changes, scripts, rules, inventory, network and event logs, write records, and dr
  name: Chaplet MCP Server
  slug: chaplet-mcp-server
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/chaplet-io/mcp/chaplet-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chaplet-io-mcp.yml
- group: operate
  href: https://artifacts.apis.io/chaplet-io/rate-limits/chaplet-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chaplet-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chaplet-io/plans/chaplet-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chaplet-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/chaplet-io/changelog/chaplet-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chaplet-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/chaplet-io/conventions/chaplet-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chaplet-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/chaplet-io/security/chaplet-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chaplet-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chaplet-io/authentication/chaplet-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chaplet-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chaplet-io/scopes/chaplet-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/chaplet-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/chaplet-io/lifecycle/chaplet-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chaplet-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/chaplet-io/well-known/chaplet-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chaplet-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/chaplet-io/hosts/chaplet-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/chaplet-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/chaplet-io/integrations/chaplet-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/chaplet-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chaplet-io/vendors/chaplet-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/chaplet-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://chaplet.io/security
- group: operate
  title: ''
  type: FAQ
  url: https://docs.chaplet.io/reference/faq
- group: auth
  href: https://artifacts.apis.io/chaplet-io/security/chaplet-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chaplet-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chaplet.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.chaplet.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.chaplet.io/start
- group: commercial
  title: ''
  type: Pricing
  url: https://chaplet.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://chaplet.io/support
- group: start
  title: ''
  type: Login
  url: https://app.chaplet.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chaplet.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chaplet.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://chaplet.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://chaplet.io/dpa
- group: operate
  title: ''
  type: IncidentNotification
  url: https://chaplet.io/dpa
- group: other
  title: ''
  type: DataResidency
  url: https://chaplet.io/security
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.chaplet.io/mcp
  - status: 200
    url: https://chaplet.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'Chaplet is a remote monitoring and management (RMM) service for small offices and IT consultants, run by Cloud Wise Consulting LLC of Cheyenne, Wyoming. It manages Windows, Mac and Linux computers from one console: inventory, updates and app installs, remote desktop, alerts, rules, automations, lock and wipe, onboarding and offboarding. Chaplet publishes a remote MCP server at app.chaplet.io/mcp, listed in the official MCP registry as io.chaplet/chaplet, that lets AI assistants read the fleet and draft changes a signed-in person runs; access is by OAuth sign-in with read, write, plan and execute scopes, or by expiring chp_ API tokens.'
image: https://chaplet.io/og-card.png
layout: provider
mcp_servers:
- description: Read a fleet of Windows and Mac computers and draft changes that a signed-in person runs.
  name: Chaplet MCP server
  slug: io-chaplet-chaplet
modified: '2026-12-24'
name: Chaplet
nav: Providers
network: true
overview: 'Chaplet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, RMM, Device Management, IT Management, and Remote Desktop.


  Chaplet''s developer surface includes changelog, authentication, FAQ, documentation, getting-started guide, pricing, support, and 21 more developer resources.'
plans:
- name: Chaplet Plans Pricing
  plan_count: 2
  slug: chaplet-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: Chaplet Rate Limits
  slug: chaplet-io-rate-limits
scopes:
- name: Chaplet Scopes
  scope_count: 4
  slug: chaplet-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.21
      facet: regulatory
      mean: 17.9
      score: 52.6
      weight: 0.15
    base: 30.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.69
  coverage:
    artifact_dirs: 14
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 68.3
    operational_transparency: 42.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 52.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Chaplet Authentication
  slug: chaplet-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Chaplet Domain Security
  slug: chaplet-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Chaplet Vulnerability Disclosure
  slug: chaplet-io-vulnerability-disclosure
  summary_line: contact published
slug: chaplet-io
tags:
- Company
- RMM
- Device Management
- IT Management
- Remote Desktop
- MCP
- AI Assistant
- Endpoint Management
website: https://chaplet.io/
---
