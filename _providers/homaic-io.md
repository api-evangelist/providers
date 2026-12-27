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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP) that lets a user-authorized AI client read a Homaic home record and add new entries to it. Access is granted over OAuth 2.1 with PKCE and dynamic client registratio
  name: Homaic MCP Server
  slug: homaic-mcp-server
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/homaic-io/rate-limits/homaic-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/homaic-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/homaic-io/plans/homaic-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/homaic-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/homaic-io/changelog/homaic-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/homaic-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/homaic-io/conventions/homaic-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/homaic-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/homaic-io/security/homaic-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/homaic-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/homaic-io/authentication/homaic-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/homaic-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/homaic-io/scopes/homaic-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/homaic-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/homaic-io/lifecycle/homaic-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/homaic-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/homaic-io/llms/homaic-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/homaic-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/homaic-io/well-known/homaic-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/homaic-io-security.txt
- group: agent
  href: https://artifacts.apis.io/homaic-io/well-known/homaic-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/homaic-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/homaic-io/hosts/homaic-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/homaic-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/homaic-io/integrations/homaic-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/homaic-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/homaic-io/vendors/homaic-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/homaic-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/homaic-io/packages/homaic-io-packages.yml
  title: ''
  type: SDKs
  url: packages/homaic-io-packages.yml
- group: build
  href: https://artifacts.apis.io/homaic-io/packages/homaic-io-packages.yml
  title: ''
  type: Packages
  url: packages/homaic-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.homaic.io
- group: auth
  href: https://artifacts.apis.io/homaic-io/security/homaic-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/homaic-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/homaic-io/security/homaic-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homaic-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://homaic.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://homaic.io/help/getting-started
- group: start
  title: ''
  type: Login
  url: https://app.homaic.io/auth/login
- group: start
  title: ''
  type: SignUp
  url: https://app.homaic.io/start
- group: commercial
  title: ''
  type: Pricing
  url: https://homaic.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://homaic.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://homaic.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://homaic.io/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/homaic
- group: operate
  title: ''
  type: ChangeLog
  url: https://homaic.io/changes
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://homaic.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://homaic.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://homaic.io/dpa
- group: operate
  title: ''
  type: IncidentNotification
  url: https://homaic.io/dpa
- group: other
  title: ''
  type: ExitAssistance
  url: https://homaic.io/data
- group: other
  title: ''
  type: TransparencyReport
  url: https://homaic.io/data
- group: docs
  href: https://artifacts.apis.io/homaic-io/json-schema/homaic-io-core-tables-v1.schema.json
  title: ''
  type: JSONSchema
  url: json-schema/homaic-io-core-tables-v1.schema.json
- group: docs
  href: https://artifacts.apis.io/homaic-io/json-schema/homaic-io-manifest-v1.schema.json
  title: ''
  type: JSONSchema
  url: json-schema/homaic-io-manifest-v1.schema.json
created: '2026-12-25'
description: 'Homaic (Homaic LLC) is a home-record app for homeowners: it keeps a house''s things and papers by room, upkeep and a calendar, shut-offs and who to call, projects and quotes, and an interactive 2D and 3D model of the house. For developers and agents it runs a hosted Model Context Protocol server at mcp.homaic.io that lets Claude, ChatGPT, Cursor, Cline, Gemini CLI, Codex and other MCP clients read a user''s home record and add to it over OAuth 2.1 with PKCE, with no delete tools. It also ships a Home Assistant integration and publishes the open House Record Format as a JSON Schema.'
image: https://homaic.io/opengraph-image?f618269fdb5a0252
json_schemas:
- name: Homaic House Record Core Tables v1 (schema_version 2.0)
  property_count: 0
  slug: homaic-io-core-tables-v1.schema
- name: Homaic Archive Manifest v1
  property_count: 22
  slug: homaic-io-manifest-v1.schema
layout: provider
mcp_servers:
- description: Hosted (remote) MCP server that lets a user's own AI client read their Homaic home record and add new entries to it. Homaic documents that connected clients can never delete items, change settings, or
  name: Homaic MCP Server
  slug: homaic-mcp-server
modified: '2026-12-25'
name: Homaic
nav: Providers
network: true
overview: 'Homaic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Home Management, MCP, Smart Home, and Property.


  Homaic''s developer surface includes changelog, authentication, getting-started guide, signup flow, pricing, support, and 31 more developer resources.'
plans:
- name: Homaic Plans Pricing
  plan_count: 4
  slug: homaic-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Homaic Rate Limits
  slug: homaic-io-rate-limits
scopes:
- name: Homaic Scopes
  scope_count: 3
  slug: homaic-io-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.95
      facet: regulatory
      mean: 15.1
      score: 54.8
      weight: 0.15
    base: 37.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.68
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 85.0
    operational_transparency: 61.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 54.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Homaic Authentication
  slug: homaic-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Homaic Domain Security
  slug: homaic-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Homaic Vulnerability Disclosure
  slug: homaic-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: homaic-io
tags:
- Company
- Home Management
- MCP
- Smart Home
- Property
- Artificial Intelligence
- OAuth
website: https://homaic.io/
---
