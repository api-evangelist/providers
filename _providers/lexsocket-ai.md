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
  - rate-limits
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted streamable-http MCP server for European public procurement tenders (TED plus national below-threshold sources) and EUR-Lex legislation, with search, notice retrieval, similarity, deadline brows
  name: LexSocket MCP Server
  slug: lexsocket-mcp-server
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/lexsocket-ai/rate-limits/lexsocket-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lexsocket-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lexsocket-ai/plans/lexsocket-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lexsocket-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/lexsocket-ai/authentication/lexsocket-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lexsocket-ai-authentication.yml
- group: other
  href: https://artifacts.apis.io/lexsocket-ai/hosts/lexsocket-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lexsocket-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/lexsocket-ai/integrations/lexsocket-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lexsocket-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lexsocket-ai/vendors/lexsocket-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lexsocket-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/lexsocket-ai/packages/lexsocket-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/lexsocket-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/lexsocket-ai/packages/lexsocket-ai-packages.yml
  title: ''
  type: Packages
  url: packages/lexsocket-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/lexsocket-ai/security/lexsocket-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lexsocket-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lexsocket.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lexsocket
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/lexsocket/mcp-tenders/blob/main/README.md
created: '2026-12-24'
description: 'LexSocket (LexSocket.ai, GitHub org based in Belgium) provides AI-agent access to European public procurement and EU law data through hosted Model Context Protocol servers: TED (Tenders Electronic Daily) above-threshold EU notices, below-threshold national tenders from European national procurement platforms, and EUR-Lex directives, regulations and case law, with hybrid full-text and semantic search and CPV, NUTS, buyer, value and deadline filters. It also publishes npm stdio proxy packages and a Claude Code plugin marketplace.'
image: https://avatars.githubusercontent.com/u/255319367?v=4
layout: provider
mcp_servers:
- description: LexSocket publishes a hosted (streamable-http) MCP server for European public procurement (TED above-threshold notices plus below-threshold national tenders) and EUR-Lex legislation, documented in its
  name: LexSocket - European Public Procurement
  slug: lexsocket---european-public-procurement
modified: '2026-12-24'
name: LexSocket
nav: Providers
network: true
overview: 'LexSocket is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Public Procurement, Tenders, and EU Law.


  LexSocket''s developer surface includes authentication, documentation, and 10 more developer resources.'
plans:
- name: LexSocket Plans Pricing
  plan_count: 2
  slug: lexsocket-ai-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: LexSocket Rate Limits
  slug: lexsocket-ai-rate-limits
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 13.3
      score: 6.9
      weight: 0.15
    base: 18.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.94
  coverage:
    artifact_dirs: 10
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 68.3
    operational_transparency: 23.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: LexSocket Authentication
  slug: lexsocket-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: LexSocket Domain Security
  slug: lexsocket-ai-domain-security
  summary_line: no transport/DNS hardening detected
slug: lexsocket-ai
tags:
- Company
- MCP
- Public Procurement
- Tenders
- EU Law
- Legal
- Government Data
- Search
website: https://lexsocket.ai/
---
