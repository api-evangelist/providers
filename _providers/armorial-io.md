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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Read-only remote MCP server over Streamable HTTP exposing a workspace''s published brandbooks to AI tools: brand overview, tone of voice and writing rules, visual identity, logo download links, full-te'
  name: Armorial MCP Server
  slug: armorial-mcp-server
- description: 'Per-brand exports served at each brand portal address: the whole brandbook as one Markdown file (brand.md), single pages as Markdown, and design tokens as CSS custom properties or JSON in the W3C desi'
  name: Armorial Brand Exports
  slug: armorial-brand-exports
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/armorial-io/rate-limits/armorial-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/armorial-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/armorial-io/plans/armorial-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/armorial-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/armorial-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/armorial-io/changelog/armorial-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/armorial-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/armorial-io/conventions/armorial-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/armorial-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/armorial-io/authentication/armorial-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/armorial-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/armorial-io/scopes/armorial-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/armorial-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://armorial.io/changelog
- group: design
  href: https://artifacts.apis.io/armorial-io/lifecycle/armorial-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/armorial-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/armorial-io/errors/armorial-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/armorial-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/armorial-io/conformance/armorial-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/armorial-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/armorial-io/llms/armorial-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/armorial-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/armorial-io/mcp/armorial-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/armorial-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/armorial-io/well-known/armorial-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/armorial-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/armorial-io/hosts/armorial-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/armorial-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/armorial-io/integrations/armorial-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/armorial-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/armorial-io/vendors/armorial-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/armorial-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/armorial-io/security/armorial-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/armorial-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://armorial.io/
- group: docs
  title: ''
  type: Documentation
  url: https://armorial.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://armorial.io/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://armorial.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://armorial.io/changelog
- group: start
  title: ''
  type: Login
  url: https://app.armorial.io/login
- group: start
  title: ''
  type: SignUp
  url: https://armorial.io/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://armorial.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://armorial.io/terms
- group: operate
  title: ''
  type: Support
  url: https://armorial.io/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://armorial.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://armorial.io/docs/security
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://armorial.io/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://armorial.io/terms
- group: other
  title: ''
  type: NoticeAndAction
  url: https://armorial.io/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://mcp.armorial.io/mcp
  - status: 200
    url: https://armorial.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Armorial, made by Bart Warrot and run by BW Digital BV (Hamme, Belgium), keeps each client's brand in one brandbook that people browse as a brand portal and AI tools read through a read-only remote MCP server at https://mcp.armorial.io/mcp. Claude, ChatGPT, Grok, Cursor, VS Code and any Streamable HTTP MCP client connect with OAuth (PKCE, brands:read scope) or an arm_ bearer API key to read a brand's voice, visual identity, logos and pages; every published brand also exports as brand.md and W3C design tokens.
image: https://armorial.io/icon-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.armorial.io requiring OAuth; 7 tools listed.
  name: Armorial MCP server
  slug: io-armorial-armorial
modified: '2026-12-24'
name: Armorial
nav: Providers
network: true
overview: 'Armorial is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Brand Management, Brand Guidelines, MCP, and AI Agents.


  Armorial''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, signup flow, support, and 26 more developer resources.'
plans:
- name: Armorial Plans Pricing
  plan_count: 2
  slug: armorial-io-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: Armorial Rate Limits
  slug: armorial-io-rate-limits
scopes:
- name: Armorial Scopes
  scope_count: 5
  slug: armorial-io-scopes
  summary_line: 5 scopes
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.04
      facet: regulatory
      mean: 15.1
      score: 48.7
      weight: 0.15
    base: 37.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.48
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 85.0
    operational_transparency: 45.2
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 48.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Armorial Authentication
  slug: armorial-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Armorial Domain Security
  slug: armorial-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: brand-review
  slug: armorial-io-brand-review
  url: https://artifacts.apis.io/armorial-io/skills/armorial-io-brand-review.md
- name: on-brand-visual
  slug: armorial-io-on-brand-visual
  url: https://artifacts.apis.io/armorial-io/skills/armorial-io-on-brand-visual.md
- name: on-brand-writing
  slug: armorial-io-on-brand-writing
  url: https://artifacts.apis.io/armorial-io/skills/armorial-io-on-brand-writing.md
slug: armorial-io
tags:
- Company
- Brand Management
- Brand Guidelines
- MCP
- AI Agents
- Design Tokens
- Marketing Agencies
website: https://armorial.io/
---
