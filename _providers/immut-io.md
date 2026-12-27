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
    agent_skills: documented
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
  score: 29.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Remote MCP server over streamable HTTP that lets a founder''s own AI assistant (Claude, ChatGPT, Grok, Claude Code) manage their immut account: add a pitch deck, approve answers, give investors their o'
  name: immut connector (MCP) for founders
  slug: immut-connector
- description: 'Remote MCP server over streamable HTTP that lets an investor''s own AI list the companies that shared a deck with them, accept or decline, ask founders questions, search founders who chose to be found '
  name: immut MCP server for investors
  slug: immut-investor-connector
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/immut-io/rate-limits/immut-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/immut-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/immut-io/plans/immut-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/immut-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/immut-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/immut-io/conventions/immut-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/immut-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/immut-io/authentication/immut-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/immut-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/immut-io/scopes/immut-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/immut-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/immut-io/errors/immut-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/immut-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/immut-io/conformance/immut-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/immut-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/immut-io/llms/immut-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/immut-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/immut-io/mcp/immut-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/immut-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/immut-io/well-known/immut-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/immut-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/immut-io/hosts/immut-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/immut-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/immut-io/integrations/immut-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/immut-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/immut-io/vendors/immut-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/immut-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/immut-io/security/immut-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/immut-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.immut.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.immut.io/skills
- group: company
  title: ''
  type: Blog
  url: https://www.immut.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.immut.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.immut.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.immut.io/deck
- group: operate
  title: ''
  type: Support
  url: https://www.immut.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.immut.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.immut.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.immut.io/privacy
created: '2026-12-25'
description: immut is an AI pitch deck for fundraising, run by DJ Horne trading as immut Tech in England and Wales. A founder uploads a pitch deck and shares it with investors by private link; investors open it with no sign-in, ask it questions and get answers the founder approved, while the founder sees who opened the deck, time on each slide and every question. immut publishes remote MCP servers (connectors) for founders and for investors, OAuth 2.1 sign-in with dynamic client registration, an llms.txt with markdown twins of its pages, and provider-published Agent Skills.
image: https://www.immut.io/og-cover.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.immut.io over streamable HTTP requiring OAuth; 46 tools listed.
  name: immut MCP servers
  slug: immut-mcp-servers
modified: '2026-12-25'
name: immut
nav: Providers
network: true
overview: 'immut is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fundraising, Pitch Decks, Investor, and Startups.


  immut''s developer surface includes authentication, documentation, engineering blog, pricing, signup flow, support, and 19 more developer resources.'
plans:
- name: immut Plans Pricing
  plan_count: 5
  slug: immut-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 6
  name: immut Rate Limits
  slug: immut-io-rate-limits
scopes:
- name: immut Scopes
  scope_count: 3
  slug: immut-io-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.31
      facet: regulatory
      mean: 15.1
      score: 30.5
      weight: 0.15
    base: 32.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.03
  coverage:
    artifact_dirs: 16
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: immut Authentication
  slug: immut-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: immut Domain Security
  slug: immut-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: immut-founder-outreach
  slug: immut-io-founder-outreach
  url: https://artifacts.apis.io/immut-io/skills/immut-io-founder-outreach.md
slug: immut-io
tags:
- Company
- Fundraising
- Pitch Decks
- Investor
- Startups
- MCP
- Artificial Intelligence
- Venture Capital
website: https://www.immut.io/
---
