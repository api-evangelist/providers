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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for TORNEO platform providing measurement results and tool evidence via MCP and JSON endpoints.
  name: TORNEO API
  slug: torneo-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/torneo-ai/llms/torneo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/torneo-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/torneo-ai/mcp/torneo-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/torneo-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/torneo-ai/hosts/torneo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/torneo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/torneo-ai/vendors/torneo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/torneo-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://torneo.ai/privacy
- group: auth
  href: https://artifacts.apis.io/torneo-ai/security/torneo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/torneo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://torneo.ai/
created: '2026-11-26'
description: TORNEO provides a platform that measures AI tool performance on standardized frozen tasks, reporting results with confidence intervals, costs, and dates. Operated by Tempo AI LLC and funded by the Swiss B2B agency devlo, the service ensures transparency by publishing raw data, methodology, and conflict disclosures. It aggregates metrics across multiple tools, offering comparative insights without ranking when intervals overlap, and maintains a privacy‑focused approach with minimal data collection.
image: https://torneo.ai/og/og-home.png
layout: provider
mcp_servers:
- description: Remote MCP server at torneo.ai.
  name: TORNEO MCP Server
  slug: torneo-ai-mcp-yml
modified: '2026-11-26'
name: TORNEO
nav: Providers
network: true
overview: TORNEO is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Measurements, Transparency, Data, and Privacy.
random_paper: 30
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 15.1
      score: 7.6
      weight: 0.15
    base: 8.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.25
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TORNEO Domain Security
  slug: torneo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: torneo-ai
tags:
- Artificial Intelligence
- Measurements
- Transparency
- Data
- Privacy
- Benchmarks
website: https://torneo.ai/
---
