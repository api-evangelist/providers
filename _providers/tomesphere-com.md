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
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Tomesphere provides an API for accessing paper summaries, benchmarks, peer reviews, code, and videos. Documentation is listed at the API reference pages.
  name: Tomesphere API
  slug: tomesphere-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/tomesphere-com/llms/tomesphere-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tomesphere-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tomesphere-com/mcp/tomesphere-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tomesphere-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tomesphere-com/well-known/tomesphere-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tomesphere-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tomesphere-com/hosts/tomesphere-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tomesphere-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tomesphere-com/vendors/tomesphere-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tomesphere-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tomesphere.com/privacy
- group: auth
  href: https://artifacts.apis.io/tomesphere-com/security/tomesphere-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tomesphere-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tomesphere.com/
coverage:
  checked: '2026-11-26'
  detail: Documentation pages are JavaScript‑rendered and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 404
    url: https://tomesphere.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Tomesphere provides rich paper pages for research papers, offering TLDR summaries, benchmarks, peer reviews, code, videos, and other supplemental material that arXiv often lacks. The platform aggregates and presents scientific content in an accessible, interactive format, aiming to enhance discoverability and reproducibility of research outputs.
layout: provider
mcp_servers:
- description: Remote MCP server at tomesphere.com.
  name: Tomesphere MCP Server
  slug: tomesphere-com-mcp-yml
modified: '2026-11-26'
name: Tomesphere
nav: Providers
network: true
overview: Tomesphere is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Research, Paper, Summary, Benchmarks, and Open Science.
random_paper: 8
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.65
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tomesphere Domain Security
  slug: tomesphere-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tomesphere-com
tags:
- Research
- Paper
- Summary
- Benchmarks
- Open Science
website: https://tomesphere.com/
---
