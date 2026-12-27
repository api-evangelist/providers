---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    error_semantics: documented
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
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (streamable HTTP, JSON answers, no sessions) that lets a coding agent draft announcement posts for something that just shipped, publish waiting drafts, list products, read a product '
  name: Heraclitus MCP Server
  slug: heraclitus-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/heraclitus-io/plans/heraclitus-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heraclitus-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/heraclitus-io/conventions/heraclitus-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/heraclitus-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/heraclitus-io/security/heraclitus-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/heraclitus-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/heraclitus-io/authentication/heraclitus-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/heraclitus-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/heraclitus-io/scopes/heraclitus-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/heraclitus-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/heraclitus-io/errors/heraclitus-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/heraclitus-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/heraclitus-io/conformance/heraclitus-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heraclitus-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/heraclitus-io/llms/heraclitus-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heraclitus-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/heraclitus-io/well-known/heraclitus-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heraclitus-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/heraclitus-io/hosts/heraclitus-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/heraclitus-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/heraclitus-io/integrations/heraclitus-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/heraclitus-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/heraclitus-io/vendors/heraclitus-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/heraclitus-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/heraclitus-io/security/heraclitus-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heraclitus-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heraclitus.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.heraclitus.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.heraclitus.io/mcp/tools
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.heraclitus.io/welcome
- group: operate
  title: ''
  type: Support
  url: https://docs.heraclitus.io/contact-support
- group: start
  title: ''
  type: SignUp
  url: https://app.heraclitus.io/auth
- group: commercial
  title: ''
  type: Pricing
  url: https://heraclitus.io/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heraclitus.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heraclitus.io/legal/privacy
- group: auth
  title: ''
  type: Security
  url: https://heraclitus.io/security
- group: other
  title: ''
  type: Subprocessors
  url: https://heraclitus.io/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://heraclitus.io/legal/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://heraclitus.io/legal/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.heraclitus.io/mcp
  - status: 401
    url: https://app.heraclitus.io/mcp
  - status: 200
    url: https://heraclitus.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Heraclitus is social media for developers, operated by UAB Ocoya (Vilnius, Lithuania). When a coding agent ships a feature, Heraclitus writes one post per network (X, LinkedIn, Threads, Bluesky, DEV, Discord, Mastodon, Slack) in the product's own voice and waits for approval before publishing. Its developer surface is a remote MCP server at https://mcp.heraclitus.io, reached with OAuth sign-in or a personal hk_live_ API key, that coding agents such as Claude Code, Cursor, Codex and ChatGPT call to draft and publish release announcements.
image: https://heraclitus.io/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.heraclitus.io over streamable HTTP requiring OAuth; 5 tools listed.
  name: Heraclitus MCP server
  slug: heraclitus-mcp-server
modified: '2026-12-25'
name: Heraclitus
nav: Providers
network: true
overview: 'Heraclitus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Media, Developer Tools, MCP, and Release Announcements.


  Heraclitus'' developer surface includes authentication, documentation, API reference, getting-started guide, support, signup flow, pricing, and 19 more developer resources.'
plans:
- name: Heraclitus Plans Pricing
  plan_count: 1
  slug: heraclitus-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Heraclitus Rate Limits
  slug: heraclitus-io-rate-limits
scopes:
- name: Heraclitus Scopes
  scope_count: 6
  slug: heraclitus-io-scopes
  summary_line: 6 scopes
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.27
      facet: regulatory
      mean: 15.1
      score: 50.2
      weight: 0.15
    base: 30.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.66
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 9.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 50.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Heraclitus Authentication
  slug: heraclitus-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Heraclitus Domain Security
  slug: heraclitus-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Heraclitus Vulnerability Disclosure
  slug: heraclitus-io-vulnerability-disclosure
  summary_line: contact published
slug: heraclitus-io
tags:
- Company
- Social Media
- Developer Tools
- MCP
- Release Announcements
- AI Agents
- Marketing Automation
website: https://heraclitus.io/
---
