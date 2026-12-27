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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Stackcut provides an MCP endpoint for AI agents; no public OpenAPI spec is available.
  name: Stackcut API
  slug: stackcut-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/stackcut-io/llms/stackcut-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stackcut-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/stackcut-io/mcp/stackcut-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stackcut-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/stackcut-io/hosts/stackcut-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stackcut-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/stackcut-io/vendors/stackcut-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stackcut-io-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://stackcut.io/support
- group: company
  title: ''
  type: Newsroom
  url: https://stackcut.io/cancel/news
- group: company
  title: ''
  type: Blog
  url: https://stackcut.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Stackcut
- group: auth
  href: https://artifacts.apis.io/stackcut-io/security/stackcut-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stackcut-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stackcut.io/
- group: company
  title: ''
  type: About
  url: https://stackcut.io/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stackcut.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stackcut.io/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://stackcut.io/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://stackcut.io/about
coverage:
  checked: '2026-11-25'
  detail: The API reference page https://stackcut.io/api returns 404 and no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published.
  evidence:
  - status: 404
    url: https://stackcut.io/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Stackcut provides a free stack audit platform that helps users discover, compare, and reduce costs of SaaS subscriptions. It aggregates pricing data, offers cancellation guides, and suggests cheaper or open‑source alternatives. The service also supplies an MCP server for AI agents to query the catalog without an API key, and it maintains open data sets of recipes and exit guides under CC BY 4.0.
image: https://stackcut.io/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at stackcut.io.
  name: Stackcut MCP Server
  slug: stackcut-io-mcp-yml
modified: '2026-11-25'
name: Stackcut
nav: Providers
network: true
overview: 'Stackcut is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cancel guides, Stack audit, Chrome Extension, and AI Agents.


  Stackcut''s developer surface includes support, engineering blog, pricing, documentation, and 11 more developer resources.'
plans:
- name: Stackcut Plans Pricing
  plan_count: 0
  slug: stackcut-io-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.16
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 60.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stackcut Domain Security
  slug: stackcut-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stackcut-io
tags:
- Cancel guides
- Stack audit
- Chrome Extension
- AI Agents
website: https://stackcut.io/
---
