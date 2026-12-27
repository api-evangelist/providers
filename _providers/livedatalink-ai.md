---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/livedatalink-ai/plans/livedatalink-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/livedatalink-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/livedatalink-ai/llms/livedatalink-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/livedatalink-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/livedatalink-ai/a2a/livedatalink-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/livedatalink-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/livedatalink-ai/mcp/livedatalink-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/livedatalink-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/livedatalink-ai/well-known/livedatalink-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/livedatalink-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/livedatalink-ai/hosts/livedatalink-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/livedatalink-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/livedatalink-ai/vendors/livedatalink-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/livedatalink-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/livedatalink-ai/security/livedatalink-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livedatalink-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://livedatalink.ai/
- group: company
  title: ''
  type: Blog
  url: https://livedatalink.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://livedatalink.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://livedatalink.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://livedatalink.ai/terms
- group: start
  title: ''
  type: SignUp
  url: https://livedatalink.ai/signup/free?source=homepage-hero
- group: start
  title: ''
  type: Sandbox
  url: https://livedatalink.ai/playground
coverage:
  detail: No machine‑readable API contract (OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL) was found despite probing the API host and documentation pages.
  evidence:
  - status: 200
    url: https://livedatalink.ai/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: LiveDataLink provides source‑linked public data for AI agents via a single MCP endpoint. It aggregates millions of indexed records across government, market, regulatory, financial, environmental, and many other domains, offering searchable, up‑to‑date information with provenance and freshness context. Users can query tools for finance, weather, legal, health, and more, with free tier access and no credit card required.
image: https://livedatalink.ai/icon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at livedatalink.ai requiring an API key.
  name: LiveDataLink MCP Server
  slug: livedatalink-ai-mcp-yml
modified: '2026-11-17'
name: LiveDataLink
nav: Providers
network: true
overview: 'LiveDataLink is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Artificial Intelligence, Public Data, MCP, and Aggregation.


  LiveDataLink''s developer surface includes engineering blog, pricing, signup flow, sandbox, and 11 more developer resources.'
plans:
- name: LiveDataLink Plans Pricing
  plan_count: 3
  slug: livedatalink-ai-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 13.3
      score: 7.9
      weight: 0.15
    base: 20.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.22
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/livedatalink-ai/livedatalink-ai-2026-12-08T224952.png
security:
- kind: domain-security
  name: LiveDataLink Domain Security
  slug: livedatalink-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: livedatalink-ai
tags:
- Data
- Artificial Intelligence
- Public Data
- MCP
- Aggregation
website: https://livedatalink.ai/
---
