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
    agent_card: false
    agent_skills: documented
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
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Machine-Readable API providing domain authority scores, backlink graphs, and link analytics.
  name: BacklinkMCP MCP API
  slug: backlinkmcp-mcp-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/backlinkmcp-com/plans/backlinkmcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/backlinkmcp-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/backlinkmcp-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/backlinkmcp-com/llms/backlinkmcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/backlinkmcp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/backlinkmcp-com/mcp/backlinkmcp-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/backlinkmcp-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/backlinkmcp-com/well-known/backlinkmcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/backlinkmcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/backlinkmcp-com/hosts/backlinkmcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/backlinkmcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/backlinkmcp-com/vendors/backlinkmcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/backlinkmcp-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://backlinkmcp.com/login
- group: auth
  href: https://artifacts.apis.io/backlinkmcp-com/security/backlinkmcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/backlinkmcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://backlinkmcp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://backlinkmcp.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://backlinkmcp.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://backlinkmcp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://backlinkmcp.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://backlinkmcp.com/articles
- group: commercial
  href: https://artifacts.apis.io/backlinkmcp-com/terms/backlinkmcp-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/backlinkmcp-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/backlinkmcp-com/privacy/backlinkmcp-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/backlinkmcp-com-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/backlinkmcp-com/ai-preferences/backlinkmcp-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/backlinkmcp-com-ai-preferences.yml
coverage:
  checked: '2026-10-30'
  detail: Provider offers MCP endpoint but no OpenAPI/AsyncAPI/GraphQL spec; docs are markdown without machine-readable contracts.
  evidence:
  - status: 200
    url: https://backlinkmcp.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: BacklinkMCP provides an MCP (Machine-Readable) and REST API that delivers domain authority scores, backlink graphs, and link analytics for AI agents and applications. The service offers real-time backlink data without requiring user sign‑up, enabling developers to integrate SEO intelligence directly into their tools. Features include domain rating, referring domain counts, top linkers, and bulk analysis, all accessible via simple HTTP endpoints. Updated regularly, the API aims to provide high‑trust link signals from authoritative sources while remaining affordable and easy to use.
image: https://backlinkmcp.com/og/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at backlinkmcp.com.
  name: backlinkmcp-com MCP Server
  slug: backlinkmcp-com-mcp-yml
modified: '2026-10-30'
name: backlinkmcp-com
nav: Providers
network: true
overview: 'backlinkmcp-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Backlink Data, Domain Authority, AI Agents, and REST.


  backlinkmcp-com''s developer surface includes documentation, pricing, engineering blog, and 15 more developer resources.'
plans:
- name: backlinkmcp-com Plans Pricing
  plan_count: 2
  slug: backlinkmcp-com-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 23.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.35
  coverage:
    artifact_dirs: 14
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.3
  provenance:
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/backlinkmcp-com/backlinkmcp-com-2026-11-03T121509.png
security:
- kind: domain-security
  name: backlinkmcp-com Domain Security
  slug: backlinkmcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: backlinkmcp-com
tags:
- SEO
- Backlink Data
- Domain Authority
- AI Agents
- REST
- MCP
website: https://backlinkmcp.com/
---
