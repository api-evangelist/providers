---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Posy Agentic Access
  operation_count: 2
  slug: posy-page-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: Make and edit a Posy link‑in‑bio page. Everything edits the draft until you call publish.
  name: Posy API
  slug: posy-api
artifact_total: 8
common:
- group: docs
  title: ''
  type: Documentation
  url: https://docs.posy.page/
- group: agent
  href: https://artifacts.apis.io/posy-page/agentic-access/posy-page-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/posy-page-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/posy-page/plans/posy-page-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/posy-page-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/posy-page/rules/posy-page-rules.yml
  title: ''
  type: Spectral
  url: rules/posy-page-rules.yml
- group: agent
  href: https://artifacts.apis.io/posy-page/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/posy-page/errors/posy-page-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/posy-page-problem-types.yml
- group: design
  href: https://artifacts.apis.io/posy-page/conformance/posy-page-conformance.yml
  title: ''
  type: Conformance
  url: conformance/posy-page-conformance.yml
- group: agent
  href: https://artifacts.apis.io/posy-page/llms/posy-page-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/posy-page-llms.txt
- group: other
  href: https://artifacts.apis.io/posy-page/a2a/posy-page-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/posy-page-a2a.yml
- group: build
  href: https://artifacts.apis.io/posy-page/mcp/posy-page-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/posy-page-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/posy-page/mcp/posy-page-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/posy-page-mcp.yml
- group: agent
  href: https://artifacts.apis.io/posy-page/well-known/posy-page-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/posy-page-well-known.yml
- group: other
  href: https://artifacts.apis.io/posy-page/hosts/posy-page-hosts.yml
  title: ''
  type: Hosts
  url: hosts/posy-page-hosts.yml
- group: other
  href: https://artifacts.apis.io/posy-page/vendors/posy-page-vendors.yml
  title: ''
  type: Vendors
  url: vendors/posy-page-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://posy.page/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.posy.page/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.posy.page/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.posy.page/api-reference/introduction
- group: auth
  href: https://artifacts.apis.io/posy-page/scopes/posy-page-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/posy-page-scopes.yml
- group: auth
  href: https://artifacts.apis.io/posy-page/authentication/posy-page-authentication.yml
  title: ''
  type: Authentication
  url: authentication/posy-page-authentication.yml
- group: auth
  href: https://artifacts.apis.io/posy-page/security/posy-page-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/posy-page-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://posy.page/
- group: company
  title: ''
  type: Blog
  url: https://posy.page/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://posy.page/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://posy.page/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://posy.page/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://posy.page/openapi.json
  - status: null
    url: https://docs.posy.page/mcp
  - status: 401
    url: https://posy.page/api/mcp
  - status: 200
    url: https://posy.page/
  reason: partner-login
  state: gated
created: '2026-11-21'
description: Posy is a link‑in‑bio platform that lets users create a personalized landing page with custom looks, unlimited links, and AI‑assisted editing. It offers a free tier with all core features and a Pro plan for $5/month adding custom domains, analytics, and additional layouts.
image: https://posy.page/brand/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.posy.page.
  name: Posy MCP Server
  slug: posy-page-mcp-yml
modified: '2026-11-21'
name: Posy
nav: Providers
network: true
overview: 'Posy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Link-in-bio, Software-as-a-Service, Personalization, Artificial Intelligence, and Free Tier.


  The Posy catalog on APIs.io includes 1 Spectral governance ruleset.


  Posy''s developer surface includes documentation, changelog, getting-started guide, API reference, authentication, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: Posy Plans Pricing
  plan_count: 2
  slug: posy-page-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Posy API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: posy-page-rules
scopes:
- name: Posy Scopes
  scope_count: 1
  slug: posy-page-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 31.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.6
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.1
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.6
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Posy Authentication
  slug: posy-page-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Posy Domain Security
  slug: posy-page-domain-security
  summary_line: TLSv1.3 · HSTS
slug: posy-page
tags:
- Link-in-bio
- Software-as-a-Service
- Personalization
- Artificial Intelligence
- Free Tier
website: https://posy.page/
---
