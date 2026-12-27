---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    mcp_registry_listing: hosted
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
  score: 3.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Explore Impact Engines tools for survey teams, including the Survey Solutions MCP Server, Simple BYOK, specialised AI, and dashboard prototypes.
  name: Impact Engines Tools API
  slug: impact-engines-tools-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/impactengines-ai/llms/impactengines-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/impactengines-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/impactengines-ai/mcp/impactengines-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/impactengines-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/impactengines-ai/hosts/impactengines-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/impactengines-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/impactengines-ai/vendors/impactengines-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/impactengines-ai-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lbruce-wq
- group: auth
  href: https://artifacts.apis.io/impactengines-ai/security/impactengines-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/impactengines-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://impactengines.ai/
- group: company
  title: ''
  type: Blog
  url: https://impactengines.ai/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://impactengines.ai/tools/
- group: operate
  title: ''
  type: Support
  url: https://impactengines.ai/contact/
coverage:
  checked: '2026-10-30'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's documented tools page.
  evidence:
  - status: 200
    url: https://impactengines.ai/tools/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: Impact Engines is a specialist AI consulting practice for global development data, national statistics, and survey systems. They help organisations use AI across the full data lifecycle, from field collection and cleaning to analysis, statistics, and reporting, offering services such as AI‑driven survey quality control, data cleaning workflows, responsible AI implementation, and bespoke application development.
image: https://impactengines.ai/assets/impact-engines-og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at classifications.impactengines.ai.
  name: impactengines-ai MCP Server
  slug: impactengines-ai-mcp-yml
modified: '2026-10-30'
name: impactengines-ai
nav: Providers
network: true
overview: 'impactengines-ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Consulting, Development Data, and Official Statistics.


  impactengines-ai''s developer surface includes engineering blog, documentation, support, and 7 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 10.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.29
  coverage:
    artifact_dirs: 20
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/impactengines-ai/impactengines-ai-2026-11-03T133718.png
security:
- kind: authentication
  name: impactengines-ai Authentication
  slug: impactengines-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: impactengines-ai Domain Security
  slug: impactengines-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: impactengines-ai
tags:
- Company
- Artificial Intelligence
- Consulting
- Development Data
- Official Statistics
- Survey Quality
website: https://impactengines.ai/
---
