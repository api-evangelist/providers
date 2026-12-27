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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Trove productivity tool, documented at the MCP docs page.
  name: Trove API
  slug: trove-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/troving-app/mcp/troving-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/troving-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/troving-app/well-known/troving-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/troving-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/troving-app/hosts/troving-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/troving-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/troving-app/vendors/troving-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/troving-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://troving.app/terms
- group: operate
  title: ''
  type: Support
  url: https://troving.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://troving.app/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://troving.app/docs/mcp
- group: auth
  href: https://artifacts.apis.io/troving-app/security/troving-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/troving-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://troving.app/
coverage:
  checked: '2026-11-27'
  detail: MCP documentation page renders via JavaScript, no machine‑readable OpenAPI spec found.
  evidence:
  - status: 200
    url: https://troving.app/docs/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Trove is a productivity tool designed for ADHD founders and creators who struggle with managing numerous ongoing projects. It consolidates scattered ideas and tasks into a single, prioritized list, helping users focus on what matters most. The platform offers a free tier with core features and a Pro subscription for unlimited circles, advanced insights, and collaboration capabilities, all accessible via web and iPhone apps.
image: https://troving.app/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.troving.app.
  name: Trove MCP Server
  slug: troving-app-mcp-yml
modified: '2026-11-27'
name: Trove
nav: Providers
network: true
overview: 'Trove is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Productivity, ADHD, Task Management, and AI Assistant.


  Trove''s developer surface includes support, documentation, and 8 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 17.9
      score: 8.5
      weight: 0.15
    base: 11.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 10.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trove Domain Security
  slug: troving-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: troving-app
tags:
- Productivity
- ADHD
- Task Management
- AI Assistant
website: https://troving.app/
---
