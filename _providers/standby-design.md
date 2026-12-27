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
  score: 0.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/standby-design/llms/standby-design-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/standby-design-llms.txt
- group: agent
  href: https://artifacts.apis.io/standby-design/mcp/standby-design-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/standby-design-mcp.yml
- group: other
  href: https://artifacts.apis.io/standby-design/hosts/standby-design-hosts.yml
  title: ''
  type: Hosts
  url: hosts/standby-design-hosts.yml
- group: build
  href: https://artifacts.apis.io/standby-design/packages/standby-design-packages.yml
  title: ''
  type: SDKs
  url: packages/standby-design-packages.yml
- group: build
  href: https://artifacts.apis.io/standby-design/packages/standby-design-packages.yml
  title: ''
  type: Packages
  url: packages/standby-design-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://standby.design/privacy.html
- group: auth
  href: https://artifacts.apis.io/standby-design/security/standby-design-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/standby-design-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://standby.design/
- group: docs
  title: ''
  type: Documentation
  url: https://standby.design/docs/mcp
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://standby.design/openapi.json
  - status: 0
    url: https://api.standby.design/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Standby.design provides design tools for systems thinkers, offering AI‑assisted generation of color palettes, typography scales, shape tokens, icons, spacing, interaction roles, motion tokens, and full design systems. The platform combines mathematical rigor with human perception, delivering exportable CSS custom properties and integrations for frameworks like shadcn/ui. It also hosts an MCP server for system generation, design linting, and research resources, all available under an open‑source MIT license.
image: https://standby.design/og-image?tool=github
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.standby.design.
  name: standby.design MCP Server
  slug: standby-design-mcp-yml
modified: '2026-11-25'
name: standby.design
nav: Providers
network: true
overview: 'standby.design is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Design, Tools, Artificial Intelligence, Systems Thinking, and Open Source.


  standby.design''s developer surface includes documentation and 8 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 10.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.2
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: standby.design Domain Security
  slug: standby-design-domain-security
  summary_line: TLSv1.3
slug: standby-design
tags:
- Design
- Tools
- Artificial Intelligence
- Systems Thinking
- Open Source
website: https://standby.design/
---
