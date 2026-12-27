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
    mcp_server: verified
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
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/24haowan-com/mcp/24haowan-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/24haowan-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/24haowan-com/llms/24haowan-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/24haowan-com-llms.txt
- group: other
  href: https://artifacts.apis.io/24haowan-com/hosts/24haowan-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/24haowan-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/24haowan-com/security/24haowan-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/24haowan-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://24haowan.com/
coverage:
  checked: '2026-10-30'
  detail: Attempts to fetch OpenAPI spec files on api.24haowan.com and www.24haowan.com returned 404 or timed out, with no machine-readable contract found.
  evidence:
  - status: 404
    url: https://api.24haowan.com/openapi.json
  - status: 404
    url: https://api.24haowan.com/openapi.yaml
  - status: timeout
    url: https://www.24haowan.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: '24haowan-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-10-29'
name: 24haowan-com
nav: Providers
network: true
overview: 24haowan-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 24
score:
  band: minimal
  composite: 1.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 3.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.73
  coverage:
    artifact_dirs: 9
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 38.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/24haowan-com/24haowan-com-2026-11-03T120107.png
security:
- kind: domain-security
  name: 24haowan-com Domain Security
  slug: 24haowan-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: 24haowan-com
tags:
- Company
website: https://24haowan.com/
---
