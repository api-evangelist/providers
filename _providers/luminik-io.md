---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP) that lets Claude, ChatGPT, Cursor and other MCP clients read a Luminik workspace -- events, attendees, people met, meetings, follow-ups and attri
  name: Luminik MCP Server
  slug: luminik-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/luminik-io/plans/luminik-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/luminik-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/luminik-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/luminik-io/conventions/luminik-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/luminik-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/luminik-io/conventions/luminik-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/luminik-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/luminik-io/authentication/luminik-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/luminik-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/luminik-io/scopes/luminik-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/luminik-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/luminik-io/conformance/luminik-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/luminik-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/luminik-io/llms/luminik-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/luminik-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/luminik-io/mcp/luminik-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/luminik-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/luminik-io/well-known/luminik-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/luminik-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/luminik-io/hosts/luminik-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/luminik-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/luminik-io/integrations/luminik-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/luminik-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/luminik-io/vendors/luminik-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/luminik-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/luminik-io/packages/luminik-io-packages.yml
  title: ''
  type: SDKs
  url: packages/luminik-io-packages.yml
- group: build
  href: https://artifacts.apis.io/luminik-io/packages/luminik-io-packages.yml
  title: ''
  type: Packages
  url: packages/luminik-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/luminik-io/security/luminik-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luminik-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://luminik.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.luminik.io/mcp/
- group: company
  title: ''
  type: Blog
  url: https://www.luminik.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/luminik-io
- group: start
  title: ''
  type: Login
  url: https://app.luminik.io/sign-in
- group: commercial
  title: ''
  type: Pricing
  url: https://www.luminik.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.luminik.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.luminik.io/terms/
- group: build
  title: ''
  type: Integrations
  url: https://www.luminik.io/integrations/
- group: operate
  title: ''
  type: Support
  url: https://www.luminik.io/contact/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.luminik.io/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://www.luminik.io/privacy/
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.luminik.io/privacy/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.luminik.io/mcp
  - status: 200
    url: https://luminik.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Luminik, made by DataRavel Inc. (Newark, Delaware), is an event pipeline platform for B2B marketing and RevOps teams on Salesforce or HubSpot. It sources attendee lists ahead of third-party events, enriches them through the customer's own enrichment vendors (bring your own vendor), pushes ranked targets into existing sequencers, captures leads on the floor with an offline-first mobile app, and writes sourced and influenced pipeline back to the CRM. Agents reach a Luminik workspace through a remote, OAuth-protected MCP server.
image: https://www.luminik.io/luminik-logo-icon.png
layout: provider
mcp_servers:
- description: 'Remote MCP server that connects Claude, ChatGPT, Cursor and other MCP clients to a Luminik workspace: events, attendees, people met, meetings, follow-ups and attributed pipeline, with write tools that'
  name: Luminik MCP server
  slug: luminik-mcp-server
modified: '2026-12-25'
name: Luminik
nav: Providers
network: true
overview: 'Luminik is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Event Marketing, Lead Capture, Marketing Attribution, and CRM Integration.


  Luminik''s developer surface includes authentication, documentation, engineering blog, pricing, support, and 24 more developer resources.'
plans:
- name: Luminik Plans Pricing
  plan_count: 4
  slug: luminik-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Luminik Rate Limits
  slug: luminik-io-rate-limits
scopes:
- name: Luminik Scopes
  scope_count: 8
  slug: luminik-io-scopes
  summary_line: 8 scopes
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 31.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.96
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
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Luminik Authentication
  slug: luminik-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Luminik Domain Security
  slug: luminik-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: event-outbound
  slug: luminik-io-event-outbound-skill
  url: https://artifacts.apis.io/luminik-io/skills/luminik-io-event-outbound-skill.md
slug: luminik-io
tags:
- Company
- Event Marketing
- Lead Capture
- Marketing Attribution
- CRM Integration
- Sales Engagement
- MCP
- B2B Marketing
website: https://luminik.io/
---
