---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Offhand MCP provides a JSON‑RPC API for managing AI agent tasks. Documentation is at https://offhandapp.com/docs and the MCP endpoint is https://offhandapp.com/mcp. No public OpenAPI or other machine‑
  name: Offhand MCP API
  slug: offhand-mcp-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/offhandapp-com/security/offhandapp-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/offhandapp-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/offhandapp-com/llms/offhandapp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/offhandapp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/offhandapp-com/mcp/offhandapp-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/offhandapp-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/offhandapp-com/well-known/offhandapp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/offhandapp-com-security.txt
- group: agent
  href: https://artifacts.apis.io/offhandapp-com/well-known/offhandapp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/offhandapp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/offhandapp-com/hosts/offhandapp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/offhandapp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/offhandapp-com/vendors/offhandapp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/offhandapp-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://offhandapp.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://offhandapp.com/changelog
- group: auth
  href: https://artifacts.apis.io/offhandapp-com/security/offhandapp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/offhandapp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/offhandapp-com/security/offhandapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/offhandapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://offhandapp.com
- group: docs
  title: ''
  type: Documentation
  url: https://offhandapp.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://offhandapp.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://offhandapp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://offhandapp.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://offhandapp.com/support
- group: company
  title: ''
  type: Blog
  url: https://offhandapp.com/blog
coverage:
  checked: '2026-12-06'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or gRPC contracts are publicly available.
  evidence:
  - status: 200
    url: https://offhandapp.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Offhand AI, LLC creates Offhand MCP, a free multi‑agent collaboration platform that provides a shared to‑do list for AI agents. Users sign in with Apple or Google, connect their agents to the MCP server at https://offhandapp.com/mcp, and manage tasks across multiple agents. The service aims to enable coordinated AI workflows where agents hand off tasks, report results, and maintain a unified task view.
image: https://offhandapp.com/assets/share-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at offhandapp.com.
  name: Offhand MCP (Offhand AI, LLC) MCP Server
  slug: offhandapp-com-mcp-yml
modified: '2026-12-06'
name: Offhand MCP (Offhand AI, LLC)
nav: Providers
network: true
overview: 'Offhand MCP (Offhand AI, LLC) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Collaboration, and Task Management.


  Offhand MCP (Offhand AI, LLC)''s developer surface includes changelog, documentation, pricing, support, engineering blog, and 13 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 19.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.56
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 78.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Offhand MCP (Offhand AI, LLC) Domain Security
  slug: offhandapp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Offhand MCP (Offhand AI, LLC) Vulnerability Disclosure
  slug: offhandapp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: offhandapp-com
tags:
- Company
- Artificial Intelligence
- Collaboration
- Task Management
website: https://offhandapp.com
---
