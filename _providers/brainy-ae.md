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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    mcp_registry_listing: listed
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
  score: 4.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/brainy-ae/llms/brainy-ae-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brainy-ae-llms.txt
- group: agent
  href: https://artifacts.apis.io/brainy-ae/mcp/brainy-ae-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/brainy-ae-mcp.yml
- group: other
  href: https://artifacts.apis.io/brainy-ae/hosts/brainy-ae-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brainy-ae-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brainy.ae/privacy
- group: auth
  href: https://artifacts.apis.io/brainy-ae/security/brainy-ae-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brainy-ae-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brainy.ae/
- group: other
  title: ''
  type: Image
  url: https://brainy.ae/static/img/og.png
- group: other
  href: https://artifacts.apis.io/brainy-ae/privacy/brainy-ae-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brainy-ae-privacy-policy.yml
coverage:
  checked: '2026-11-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found despite probing known hosts.
  evidence:
  - status: 406
    url: https://pos.brainy.ae/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: Brainy is a small product studio that builds and runs live AI‑native products, including luxury market trackers, fan platforms, ad‑tech solutions, and AI tools. They operate with a fleet of AI agents to deliver innovative services for clients, focusing on cutting‑edge technology and rapid product development. The company emphasizes a boutique approach, combining design, engineering, and AI expertise to create market‑ready solutions.
image: https://brainy.ae/static/img/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at pos.brainy.ae.
  name: Brainy MCP Server
  slug: brainy-ae-mcp-yml
modified: '2026-11-02'
name: Brainy
nav: Providers
network: true
overview: Brainy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Product Studio, Innovation, and Technology.
random_paper: 8
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 8.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.8
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Brainy Domain Security
  slug: brainy-ae-domain-security
  summary_line: TLSv1.3 · DMARC
slug: brainy-ae
tags:
- Company
- Artificial Intelligence
- Product Studio
- Innovation
- Technology
website: https://brainy.ae/
---
