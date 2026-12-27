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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote MCP server (Streamable HTTP) that lets AI assistants such as Claude and ChatGPT read an ampee account's solar charging status, history, savings and solar forecast, and, when the user grants con
  name: ampee MCP Server
  slug: ampee-mcp-server
- description: Push feed that accepts live solar, home, battery and grid readings in kilowatts as an HTTPS POST with a JSON body authorized by a per-account push key, in the same format as ChargeHQ's push feed, so H
  name: ampee Push API
  slug: ampee-push-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/ampee-io/mcp/ampee-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ampee-io-mcp.yml
- group: build
  href: https://artifacts.apis.io/ampee-io/integrations/ampee-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ampee-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/ampee-io/rate-limits/ampee-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ampee-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ampee-io/plans/ampee-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ampee-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ampee-io/conventions/ampee-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ampee-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://ampee.io/security/
- group: auth
  href: https://artifacts.apis.io/ampee-io/authentication/ampee-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ampee-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ampee-io/scopes/ampee-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ampee-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/ampee-io/llms/ampee-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ampee-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/ampee-io/well-known/ampee-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ampee-io-security.txt
- group: agent
  href: https://artifacts.apis.io/ampee-io/well-known/ampee-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ampee-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ampee-io/hosts/ampee-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ampee-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/ampee-io/vendors/ampee-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ampee-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://ampee.io/
- group: auth
  href: https://artifacts.apis.io/ampee-io/security/ampee-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ampee-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ampee-io/security/ampee-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ampee-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://api.ampee.io/guides
- group: company
  title: ''
  type: Blog
  url: https://ampee.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://api.ampee.io/pricing
- group: operate
  title: ''
  type: FAQ
  url: https://api.ampee.io/faq
- group: start
  title: ''
  type: Login
  url: https://app.ampee.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.ampee.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.ampee.io/privacy
- group: build
  title: ''
  type: Integrations
  url: https://api.ampee.io/integrations
- group: company
  title: ''
  type: About
  url: https://api.ampee.io/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://api.ampee.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://api.ampee.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://api.ampee.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://ampee.io/security/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.ampee.io/mcp
  - status: 401
    url: https://app.ampee.io/mcp
  - status: 200
    url: https://ampee.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: ampee is a solar-aware EV charging app for iPhone, Android and the web, made by Ampee LLC in Vista, California. It reads a home's live solar production and usage from inverter, battery and energy-monitor clouds and steers a Tesla directly, or any EV on a supported OCPP 1.6/1.6J charger, so surplus solar charges the car instead of being exported. Developers and AI agents reach it through a remote MCP server at api.ampee.io/mcp (OAuth sign-in with read or control scopes) and a ChargeHQ-compatible push feed that accepts live solar readings from Home Assistant, Shelly meters or scripts.
image: https://ampee.io/images/uLYWnzUicDAM5wMpcnsn7UjL3I.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.ampee.io over streamable HTTP requiring OAuth.
  name: ampee MCP Server
  slug: ampee
modified: '2026-12-24'
name: ampee
nav: Providers
network: true
overview: 'ampee is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Vehicles, EV Charging, Solar, and Energy.


  ampee''s developer surface includes authentication, documentation, engineering blog, pricing, FAQ, and 24 more developer resources.'
plans:
- name: ampee Plans Pricing
  plan_count: 2
  slug: ampee-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: ampee Rate Limits
  slug: ampee-io-rate-limits
scopes:
- name: ampee Scopes
  scope_count: 2
  slug: ampee-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.26
      facet: regulatory
      mean: 13.2
      score: 41.6
      weight: 0.15
    base: 27.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.78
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
    developer_ergonomics: 23.3
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 41.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ampee Authentication
  slug: ampee-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ampee Domain Security
  slug: ampee-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: ampee Vulnerability Disclosure
  slug: ampee-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ampee-io
tags:
- Company
- Electric Vehicles
- EV Charging
- Solar
- Energy
- MCP
- Smart Home
website: https://ampee.io/
---
