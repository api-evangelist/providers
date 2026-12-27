---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Masaro provides a task platform with AI agents, documented at https://masaro.ai/docs. No machine‑readable contract was found.
  name: Masaro API
  slug: masaro-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/masaro-ai/plans/masaro-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/masaro-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/masaro-ai/llms/masaro-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/masaro-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/masaro-ai/mcp/masaro-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/masaro-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/masaro-ai/mcp/masaro-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/masaro-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/masaro-ai/well-known/masaro-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/masaro-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/masaro-ai/hosts/masaro-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/masaro-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/masaro-ai/vendors/masaro-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/masaro-ai-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://masaro.ai/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/masaro-ai/security/masaro-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/masaro-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://masaro.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://masaro.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://masaro.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://masaro.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://masaro.ai/terms
- group: operate
  title: ''
  type: Roadmap
  url: https://masaro.ai/roadmap
coverage:
  checked: '2026-11-18'
  detail: Documentation pages are public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or gRPC specs were found.
  evidence:
  - status: 200
    url: https://masaro.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Masaro provides a task platform that combines human collaboration with AI agents. It offers real‑time board views, AI‑generated epics, tasks, and acceptance criteria, and supports features like live cursor presence, CRDT‑based concurrent editing, and integration with MCP. Users can plan, brainstorm, and execute projects with AI assistance, all on a single live board without requiring passwords or credit cards.
image: https://masaro.ai/opengraph-image?bc45cde7bbcf73ca
layout: provider
mcp_servers:
- description: Remote MCP server at masaro.ai requiring OAuth.
  name: Masaro MCP Server
  slug: masaro-ai-mcp-yml
modified: '2026-11-18'
name: Masaro
nav: Providers
network: true
overview: 'Masaro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Task Management, AI Agents, Software Teams, Project Planning, and MCP integration.


  Masaro''s developer surface includes getting-started guide, documentation, pricing, and 12 more developer resources.'
plans:
- name: Masaro Plans Pricing
  plan_count: 1
  slug: masaro-ai-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 19.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.17
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/masaro-ai/masaro-ai-2026-12-08T230246.png
security:
- kind: domain-security
  name: Masaro Domain Security
  slug: masaro-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: masaro-ai
tags:
- Task Management
- AI Agents
- Software Teams
- Project Planning
- MCP integration
website: https://masaro.ai/
---
