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
  score: 28.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (elip-jobs) at https://mcp.tryelip.ai/mcp, Streamable HTTP with OAuth 2.0 sign-in. Once a person connects it, an AI app (Claude, ChatGPT, Cursor) can do what that person does in Elip
  name: Elip MCP Server
  slug: elip-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/elip-ai/plans/elip-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elip-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/elip-ai/conventions/elip-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/elip-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/elip-ai/security/elip-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/elip-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/elip-ai/authentication/elip-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/elip-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/elip-ai/scopes/elip-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/elip-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/elip-ai/conformance/elip-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elip-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/elip-ai/llms/elip-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elip-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/elip-ai/well-known/elip-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/elip-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/elip-ai/well-known/elip-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elip-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/elip-ai/hosts/elip-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elip-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/elip-ai/integrations/elip-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/elip-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/elip-ai/vendors/elip-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elip-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/elip-ai/security/elip-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/elip-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/elip-ai/security/elip-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elip-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryelip.ai
- group: docs
  title: ''
  type: Documentation
  url: https://tryelip.ai/agents
- group: docs
  title: ''
  type: Guides
  url: https://tryelip.ai/guides
- group: company
  title: ''
  type: Blog
  url: https://tryelip.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://tryelip.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://tryelip.ai/contact
- group: operate
  title: ''
  type: FAQ
  url: https://tryelip.ai/questions
- group: company
  title: ''
  type: About
  url: https://tryelip.ai/about
- group: start
  title: ''
  type: Login
  url: https://dashboard.tryelip.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tryelip.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tryelip.ai/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://tryelip.ai/llms.txt
coverage:
  checked: '2026-12-15'
  detail: Elip documents only a remote MCP server (https://mcp.tryelip.ai/mcp, OAuth 2.0) on tryelip.ai/agents and its server card; it publishes no OpenAPI/AsyncAPI/GraphQL contract and no tool list, and initialize/tools/list answer 401 invalid_token without a signed-in Elip account.
  evidence:
  - status: 200
    url: https://tryelip.ai/agents
  - status: 200
    url: https://tryelip.ai/.well-known/mcp/server-card.json
  - status: 401
    url: https://mcp.tryelip.ai/mcp
  - status: 404
    url: https://mcp.tryelip.ai/openapi.json
  - status: 404
    url: https://tryelip.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Elip (Elip AI, tryelip.ai) is a San Francisco, Y Combinator-backed AI career agent. For candidates it reads job listings against what each person said they want, remembers their preferences and dealbreakers, explains why each role could fit, and tailors a resume for the roles they choose, free of charge. For companies it delivers a short list of candidates with the reasons they could fit, billed as a placement fee on hire. Elip also documents a remote MCP server that lets AI apps act in a person's Elip account with their approval.
image: https://tryelip.ai/og.png
layout: provider
modified: '2026-12-15'
name: Elip
nav: Providers
network: true
overview: 'Elip is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Recruiting, and Job Search.


  Elip''s developer surface includes authentication, documentation, engineering blog, pricing, support, FAQ, and 20 more developer resources.'
plans:
- name: Elip Plans Pricing
  plan_count: 2
  slug: elip-ai-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Elip Rate Limits
  slug: elip-ai-rate-limits
scopes:
- name: Elip Scopes
  scope_count: 1
  slug: elip-ai-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.62
      facet: regulatory
      mean: 15.1
      score: 39.2
      weight: 0.15
    base: 28.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.75
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.7
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Elip Authentication
  slug: elip-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Elip Domain Security
  slug: elip-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Elip Vulnerability Disclosure
  slug: elip-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: elip-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Recruiting
- Job Search
- Careers
- Hiring
- MCP
website: https://tryelip.ai
---
