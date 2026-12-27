---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: FanZero provides a Machine-Readable Control Protocol (MCP) for listing guidelines, checking builds, and other publishing tools.
  name: FanZero MCP
  slug: fanzero-mcp
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/fanzero-app/conventions/fanzero-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fanzero-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/fanzero-app/conventions/fanzero-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fanzero-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fanzero-app/authentication/fanzero-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fanzero-app-authentication.yml
- group: agent
  href: https://artifacts.apis.io/fanzero-app/llms/fanzero-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fanzero-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/fanzero-app/mcp/fanzero-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fanzero-app-mcp.yml
- group: other
  href: https://artifacts.apis.io/fanzero-app/hosts/fanzero-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fanzero-app-hosts.yml
- group: auth
  href: https://artifacts.apis.io/fanzero-app/security/fanzero-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fanzero-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fanzero.app/
- group: docs
  title: ''
  type: Documentation
  url: https://fanzero.app/docs/pact-rules
- group: start
  title: ''
  type: GettingStarted
  url: https://fanzero.app/docs/how-pacts-work
- group: operate
  title: ''
  type: Support
  url: https://fanzero.app/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fanzero.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fanzero.app/privacy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://fanzero.app/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found; only MCP JSON-RPC is available.
  evidence:
  - status: 405
    url: https://fanzero.app/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: FanZero is a platform that connects indie game studios with influencers to publish and distribute games through revenue‑share agreements. Studios set the share and duration (2–8 weeks) for each offer, and a human curator approves every game. The service provides tools and APIs for listing guidelines, building, publishing, and browsing games, with optional AI‑agent integration for automated publishing workflows.
image: https://fanzero.app/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at fanzero.app.
  name: FanZero MCP Server
  slug: fanzero-app-mcp-yml
modified: '2026-11-07'
name: FanZero
nav: Providers
network: true
overview: 'FanZero is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Influencer Marketing, Revenue Share, Indie Games, and Platform.


  FanZero''s developer surface includes authentication, documentation, getting-started guide, support, and 10 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 18.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.79
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 43.5
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FanZero Authentication
  slug: fanzero-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FanZero Domain Security
  slug: fanzero-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: fanzero-app
tags:
- Gaming
- Influencer Marketing
- Revenue Share
- Indie Games
- Platform
website: https://fanzero.app/
---
