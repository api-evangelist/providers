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
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/perfboarddesigner-com/mcp/perfboarddesigner-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/perfboarddesigner-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/perfboarddesigner-com/hosts/perfboarddesigner-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/perfboarddesigner-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/perfboarddesigner-com/vendors/perfboarddesigner-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/perfboarddesigner-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/perfboarddesigner-com/security/perfboarddesigner-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perfboarddesigner-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perfboarddesigner.com/
- group: docs
  title: ''
  type: Documentation
  url: https://perfboarddesigner.com/guide/
- group: docs
  title: ''
  type: APIReference
  url: https://perfboarddesigner.com/mcp-server/
- group: start
  title: ''
  type: GettingStarted
  url: https://perfboarddesigner.com/guide/
- group: operate
  title: ''
  type: Support
  url: https://perfboarddesigner.com/learn/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MaurerKrisztian
- group: other
  title: ''
  type: Contributors
  url: https://perfboarddesigner.com/contributors/
coverage:
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://perfboarddesigner.com/mcp-server/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: Perfboard Designer is a free, open‑source online layout tool for planning perfboard (protoboard) and stripboard (Veroboard) projects. It runs entirely in the browser, requires no sign‑up, and lets makers place components, route wires, view 3‑D renders, and export designs as PNG, SVG or project files. The service also offers an MCP server for AI agents to generate layouts via natural‑language prompts.
image: https://perfboarddesigner.com/images/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.perfboarddesigner.com.
  name: Perfboard Designer MCP Server
  slug: perfboarddesigner-com-mcp-yml
modified: '2026-11-20'
name: Perfboard Designer
nav: Providers
network: true
overview: 'Perfboard Designer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include perfboard, stripboard, Open Source, Online Tool, and Hobbyist.


  Perfboard Designer''s developer surface includes documentation, API reference, getting-started guide, support, and 7 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 12.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.05
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 51.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance:
    mcp: first-party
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
security:
- kind: domain-security
  name: Perfboard Designer Domain Security
  slug: perfboarddesigner-com-domain-security
  summary_line: TLSv1.3
slug: perfboarddesigner-com
tags:
- perfboard
- stripboard
- Open Source
- Online Tool
- Hobbyist
website: https://perfboarddesigner.com/
---
