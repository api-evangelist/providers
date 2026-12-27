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
api_count: 1
apis:
- description: 'Remote MCP server (streamable HTTP) through which Claude, ChatGPT, Claude Code and other OAuth-capable MCP clients read and update a Dowit workspace: tasks, projects, clients, calendar, reminders, tim'
  name: Dowit MCP Server
  slug: dowit-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/dowit-io/rate-limits/dowit-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dowit-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dowit-io/plans/dowit-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dowit-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dowit-io/changelog/dowit-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dowit-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/dowit-io/conventions/dowit-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/dowit-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/dowit-io/conventions/dowit-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dowit-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://dowit.io/en/security
- group: auth
  href: https://artifacts.apis.io/dowit-io/security/dowit-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dowit-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dowit-io/authentication/dowit-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dowit-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dowit-io/scopes/dowit-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dowit-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://dowit.io/en/terms
- group: design
  href: https://artifacts.apis.io/dowit-io/lifecycle/dowit-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dowit-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dowit-io/conformance/dowit-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dowit-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dowit-io/llms/dowit-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dowit-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/dowit-io/well-known/dowit-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dowit-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/dowit-io/hosts/dowit-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dowit-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/dowit-io/integrations/dowit-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dowit-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dowit-io/vendors/dowit-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dowit-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dowit-io/security/dowit-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dowit-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dowit.io/
- group: docs
  title: ''
  type: Documentation
  url: https://dowit.io/en/guides
- group: docs
  title: ''
  type: APIReference
  url: https://dowit.io/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://dowit.io/en/ai
- group: operate
  title: ''
  type: ChangeLog
  url: https://dowit.io/en/whats-new
- group: commercial
  title: ''
  type: Pricing
  url: https://dowit.io/en/pricing
- group: start
  title: ''
  type: Login
  url: https://dowit.io/signin
- group: operate
  title: ''
  type: Support
  url: https://dowit.io/en/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dowit.io/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dowit.io/en/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dowit.io/en/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://dowit.io/en/dpa
- group: operate
  title: ''
  type: IncidentNotification
  url: https://dowit.io/en/dpa
- group: other
  title: ''
  type: ExitAssistance
  url: https://dowit.io/en/terms
- group: other
  title: ''
  type: DataResidency
  url: https://dowit.io/en/security
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://dowit.io/api/mcp
  - status: 200
    url: https://dowit.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Dowit is a work planner and time tracker for freelancers and small agencies who bill by the hour, run by Hexade VOF in Roosdaal, Belgium. It works alongside Claude or ChatGPT through a remote MCP server (OAuth 2.1 with PKCE and dynamic client registration) that lets an AI assistant manage tasks, projects, clients, calendar events, reminders and time entries, and report what to invoice per client. It also offers a web app, two-way Google Calendar and Outlook sync, client reports, and imports from Toggl, Clockify, Harvest and Todoist, on a free plan and a per-user Pro plan.
image: https://dowit.io/og?p=%2F&l=nl&v=2
layout: provider
mcp_servers:
- description: Remote MCP server at dowit.io over streamable HTTP requiring OAuth; 55 tools listed.
  name: Dowit MCP Server
  slug: io-dowit-dowit
modified: '2026-12-25'
name: Dowit
nav: Providers
network: true
overview: 'Dowit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Time Tracking, Freelancers, Productivity, Task Management, and Calendar.


  Dowit''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, support, and 26 more developer resources.'
plans:
- name: Dowit Plans Pricing
  plan_count: 3
  slug: dowit-io-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: Dowit Rate Limits
  slug: dowit-io-rate-limits
scopes:
- name: Dowit Scopes
  scope_count: 1
  slug: dowit-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 44.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.87
      facet: regulatory
      mean: 15.1
      score: 60.9
      weight: 0.15
    base: 37.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.23
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 50.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 60.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Dowit Authentication
  slug: dowit-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Dowit Domain Security
  slug: dowit-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dowit Vulnerability Disclosure
  slug: dowit-io-vulnerability-disclosure
  summary_line: contact published
slug: dowit-io
tags:
- Time Tracking
- Freelancers
- Productivity
- Task Management
- Calendar
- Invoicing
- MCP
- AI Agents
- Company
website: https://dowit.io/
---
