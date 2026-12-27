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
- description: API for Globestudio visualizations and map generation
  name: Globestudio API
  slug: globestudio-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/globestudio-app/changelog/globestudio-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/globestudio-app-changelog.yml
- group: agent
  href: https://artifacts.apis.io/globestudio-app/llms/globestudio-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/globestudio-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/globestudio-app/mcp/globestudio-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/globestudio-app-mcp.yml
- group: other
  href: https://artifacts.apis.io/globestudio-app/hosts/globestudio-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/globestudio-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/globestudio-app/vendors/globestudio-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/globestudio-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/globestudio-app/packages/globestudio-app-packages.yml
  title: ''
  type: SDKs
  url: packages/globestudio-app-packages.yml
- group: build
  href: https://artifacts.apis.io/globestudio-app/packages/globestudio-app-packages.yml
  title: ''
  type: Packages
  url: packages/globestudio-app-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://globestudio.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://globestudio.app/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://globestudio.app/changelog
- group: auth
  href: https://artifacts.apis.io/globestudio-app/security/globestudio-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/globestudio-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://globestudio.app/
- group: docs
  title: ''
  type: Documentation
  url: https://globestudio.app/docs
coverage:
  checked: '2026-11-10'
  detail: Documentation page is a JavaScript‑rendered HTML site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://globestudio.app/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: Globestudio provides open-source dotted maps and animated 3D globes. Users can pick a country and one of 21 visual styles, then export the result as PNG, SVG, GLB, WebM, MP4, GIF, JSON, or embed it. The platform emphasizes customizable cartography, halftone aesthetics, and easy integration for developers seeking geographic visualizations.
image: https://globestudio.app/og/default.png?v=4
layout: provider
mcp_servers:
- description: Remote MCP server at globestudio.app.
  name: Globestudio MCP Server
  slug: globestudio-app-mcp-yml
modified: '2026-11-10'
name: Globestudio
nav: Providers
network: true
overview: 'Globestudio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mapping, Visualization, Open Source, Cartography, and 3D.


  Globestudio''s developer surface includes changelog, documentation, and 11 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.36
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.4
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
  name: Globestudio Domain Security
  slug: globestudio-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: globestudio-app
tags:
- Mapping
- Visualization
- Open Source
- Cartography
- 3D
website: https://globestudio.app/
---
