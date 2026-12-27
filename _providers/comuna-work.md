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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 18.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Model Context Protocol server exposing Comuna boards, columns, cards, task queries, notes, wiki pages, goals, chat/DMs, canvases and coordination tools (about 80 tools) to any MCP client; OAuth2 authe
  name: Comuna MCP Server
  slug: comuna-mcp-server
- description: Plain JSON REST mirror of the Comuna MCP server operations (boards, columns, cards, notes, wiki, chat, canvases, coordination), documented on the MCP integration page as exposed at https://api.comuna.
  name: Comuna REST API
  slug: comuna-rest-api
artifact_total: 9
common:
- group: auth
  title: ''
  type: Security
  url: https://comuna.work/security-policy/
- group: commercial
  href: https://artifacts.apis.io/comuna-work/plans/comuna-work-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/comuna-work-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/comuna-work/conventions/comuna-work-conventions.yml
  title: ''
  type: Conventions
  url: conventions/comuna-work-conventions.yml
- group: auth
  href: https://artifacts.apis.io/comuna-work/authentication/comuna-work-authentication.yml
  title: ''
  type: Authentication
  url: authentication/comuna-work-authentication.yml
- group: auth
  href: https://artifacts.apis.io/comuna-work/scopes/comuna-work-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/comuna-work-scopes.yml
- group: agent
  href: https://artifacts.apis.io/comuna-work/llms/comuna-work-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/comuna-work-llms.txt
- group: agent
  href: https://artifacts.apis.io/comuna-work/mcp/comuna-work-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/comuna-work-mcp.yml
- group: auth
  href: https://artifacts.apis.io/comuna-work/well-known/comuna-work-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/comuna-work-security.txt
- group: agent
  href: https://artifacts.apis.io/comuna-work/well-known/comuna-work-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/comuna-work-well-known.yml
- group: other
  href: https://artifacts.apis.io/comuna-work/hosts/comuna-work-hosts.yml
  title: ''
  type: Hosts
  url: hosts/comuna-work-hosts.yml
- group: build
  href: https://artifacts.apis.io/comuna-work/integrations/comuna-work-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/comuna-work-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/comuna-work/vendors/comuna-work-vendors.yml
  title: ''
  type: Vendors
  url: vendors/comuna-work-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://comuna.work/
- group: auth
  href: https://artifacts.apis.io/comuna-work/security/comuna-work-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/comuna-work-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/comuna-work/security/comuna-work-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comuna-work-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://comuna.work/integrations/mcp/
- group: build
  title: ''
  type: Integrations
  url: https://comuna.work/integrations/
- group: company
  title: ''
  type: Blog
  url: https://comuna.work/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://comuna.work/free/
- group: company
  title: ''
  type: About
  url: https://comuna.work/about/
- group: start
  title: ''
  type: SignUp
  url: https://app.comuna.work/
- group: operate
  title: ''
  type: Support
  url: mailto:hello@comuna.work
- group: commercial
  title: ''
  type: TermsOfService
  url: https://comuna.work/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://comuna.work/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/itscomuna/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@itscomuna
- group: commercial
  href: https://artifacts.apis.io/comuna-work/terms/comuna-work-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/comuna-work-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/comuna-work/privacy/comuna-work-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/comuna-work-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/comuna-work/eligibility/comuna-work-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/comuna-work-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/comuna-work/data-license/comuna-work-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/comuna-work-data-license.yml
created: '2026-11-04'
description: 'Comuna (comuna.work) is a free-forever project management workspace combining kanban boards, chat, calendar and notes, with an AI coworker: teams connect Claude or ChatGPT and the AI works real cards alongside them with its own identity and an audit trail. Comuna exposes its data and operations through a Model Context Protocol server at https://api.comuna.work/mcp (OAuth2 via Supabase OAuth Server, about 80 tools covering boards, cards, notes, wiki, chat and canvases), with a REST mirror of the same operations at https://api.comuna.work/api/v1/. Built by a small team led by founder Alex Jaime, based in Mexico.'
image: https://comuna.work/social.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.comuna.work over streamable HTTP requiring OAuth; 44 tools listed.
  name: Comuna MCP Server
  slug: work-comuna-comuna
modified: '2026-11-04'
name: Comuna
nav: Providers
network: true
overview: 'Comuna is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Project Management, Kanban, Collaboration, and AI Agents.


  Comuna''s developer surface includes authentication, documentation, engineering blog, pricing, signup flow, support, YouTube channel, and 23 more developer resources.'
plans:
- name: Comuna Plans Pricing
  plan_count: 2
  slug: comuna-work-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Comuna Rate Limits
  slug: comuna-work-rate-limits
scopes:
- name: Comuna Scopes
  scope_count: 4
  slug: comuna-work-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    base: 25.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.04
  coverage:
    artifact_dirs: 20
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 85.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Comuna Authentication
  slug: comuna-work-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Comuna Domain Security
  slug: comuna-work-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Comuna Vulnerability Disclosure
  slug: comuna-work-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: comuna-work
tags:
- Company
- Project Management
- Kanban
- Collaboration
- AI Agents
- MCP
- Productivity
website: https://comuna.work/
---
