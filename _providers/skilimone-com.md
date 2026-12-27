---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Ski Limone Agentic Access
  operation_count: 8
  slug: skilimone-com-agentic-access
  summary_line: 8 operations · 1 acting
api_count: 4
apis:
- description: The catalog API from Ski Limone, for catalog.
  name: Ski Limone Catalog API
  slug: skilimone-com-catalog-api
- description: The mcp API from Ski Limone, for mcp.
  name: Ski Limone MCP API
  slug: skilimone-com-mcp-api
- description: The search API from Ski Limone, for search.
  name: Ski Limone Search API
  slug: skilimone-com-search-api
- description: The snow API from Ski Limone, for snow.
  name: Ski Limone Snow API
  slug: skilimone-com-snow-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/skilimone-com/agentic-access/skilimone-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skilimone-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/skilimone-com/rate-limits/skilimone-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skilimone-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/skilimone-com/rules/skilimone-com-rules.yml
  title: ''
  type: Spectral
  url: rules/skilimone-com-rules.yml
- group: design
  href: https://artifacts.apis.io/skilimone-com/vocabulary/skilimone-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/skilimone-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/skilimone-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/skilimone-com/conventions/skilimone-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skilimone-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/skilimone-com/lifecycle/skilimone-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skilimone-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skilimone-com/errors/skilimone-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skilimone-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skilimone-com/conformance/skilimone-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skilimone-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/skilimone-com/overlays/skilimone-com-agent-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/skilimone-com-agent-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/skilimone-com/llms/skilimone-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skilimone-com-llms.txt
- group: build
  href: https://artifacts.apis.io/skilimone-com/mcp/skilimone-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/skilimone-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/skilimone-com/mcp/skilimone-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skilimone-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/skilimone-com/well-known/skilimone-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skilimone-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/skilimone-com/hosts/skilimone-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skilimone-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/skilimone-com/vendors/skilimone-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skilimone-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/skilimone-com/security/skilimone-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skilimone-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.skilimone.com/
- group: company
  title: ''
  type: Blog
  url: https://www.skilimone.com/blog
created: '2026-11-30'
description: Ski Limone (skilimone.com) is a curated travel guide to Limone Piemonte in the Cuneo province of Piemonte, Italy, created by Afore Travel Inc. It covers skiing, handpicked hotels, restaurants, wineries, village places and journal articles, and it shows live snow conditions and webcams from the Riserva Bianca ski area. Its .well-known/ai-catalog.json advertises an agent OpenAPI surface, a destination catalog, snow report, conditions and webcam endpoints, and a hosted Model Context Protocol server for travel-planning agents.
image: https://www.skilimone.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at www.skilimone.com over streamable HTTP; 7 tools listed.
  name: Ski Limone MCP Server
  slug: skilimone-mcp-server
modified: '2026-11-30'
name: Ski Limone
nav: Providers
network: true
overview: 'Ski Limone is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Catalog API, MCP API, Search API, and 1 more. Tagged areas include Company, Travel, Ski Resorts, Hospitality, and Weather.


  The Ski Limone catalog on APIs.io includes 1 Spectral governance ruleset.


  Ski Limone''s developer surface includes engineering blog and 18 more developer resources.'
plans:
- name: Ski Limone Plans Pricing
  plan_count: 0
  slug: skilimone-com-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: Ski Limone Rate Limits
  slug: skilimone-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Ski Limone API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: skilimone-com-rules
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 22.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.53
  coverage:
    artifact_dirs: 23
    catalog_earned: 53.8
    catalog_earned_first_party: 8.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 28.6
    developer_ergonomics: 13.4
    discoverability: 80.0
    operational_transparency: 19.0
  previous_composite: 21.5
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ski Limone Authentication
  slug: skilimone-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Ski Limone Domain Security
  slug: skilimone-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: check-ski-conditions
  slug: skilimone-com-check-ski-conditions
  url: https://artifacts.apis.io/skilimone-com/skills/skilimone-com-check-ski-conditions.md
- name: find-places-to-stay-and-eat
  slug: skilimone-com-find-places-to-stay-and-eat
  url: https://artifacts.apis.io/skilimone-com/skills/skilimone-com-find-places-to-stay-and-eat.md
slug: skilimone-com
tags:
- Company
- Travel
- Ski Resorts
- Hospitality
- Weather
- MCP
website: https://www.skilimone.com/
---
