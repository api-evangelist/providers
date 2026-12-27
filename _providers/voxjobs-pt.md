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
    consent_identity: signal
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/voxjobs-pt/llms/voxjobs-pt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voxjobs-pt-llms.txt
- group: agent
  href: https://artifacts.apis.io/voxjobs-pt/mcp/voxjobs-pt-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/voxjobs-pt-mcp.yml
- group: other
  href: https://artifacts.apis.io/voxjobs-pt/hosts/voxjobs-pt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/voxjobs-pt-hosts.yml
- group: other
  href: https://artifacts.apis.io/voxjobs-pt/vendors/voxjobs-pt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/voxjobs-pt-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.voxjobs.pt/privacidade
- group: auth
  href: https://artifacts.apis.io/voxjobs-pt/security/voxjobs-pt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voxjobs-pt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voxjobs.pt/
coverage:
  checked: '2026-11-28'
  detail: Main website renders with JavaScript and provides no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://www.voxjobs.pt/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: Voxjobs aggregates job listings from the entire Portuguese market, removing duplicates and providing detailed information for each posting, including salary, requirements, and source, without fine print.
image: https://www.voxjobs.pt/og-voxjobs.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.voxjobs.pt.
  name: Voxjobs MCP Server
  slug: voxjobs-pt-mcp-yml
modified: '2026-11-28'
name: Voxjobs
nav: Providers
network: true
overview: Voxjobs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 12
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 15.1
      score: 3.0
      weight: 0.15
    base: 5.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.05
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Voxjobs Domain Security
  slug: voxjobs-pt-domain-security
  summary_line: TLSv1.3 · HSTS
slug: voxjobs-pt
tags:
- Company
website: https://voxjobs.pt/
---
