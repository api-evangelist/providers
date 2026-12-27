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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documented at the developer portal but no machine‑readable contract found.
  name: Umtri API
  slug: umtri-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/umtri-io/mcp/umtri-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/umtri-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/umtri-io/hosts/umtri-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/umtri-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/umtri-io/security/umtri-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/umtri-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://umtri.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.umtri.io/en/introduction/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.umtri.io/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.umtri.io/en/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://umtri.io/privacy/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://umtri.io/privacy/
created: '2026-11-27'
description: Umtri provides an AI‑powered platform that visualizes software projects as interactive trees, mapping code, data, and team structures. Users can connect their repositories, generate API tokens, and explore project growth, dependencies, and changes through a web interface. The service emphasizes privacy, offering clear policies and no code ingestion, and supports multiple AI assistants via MCP.
image: https://umtri.io/og.png?v=0a30b9fa5a
layout: provider
mcp_servers:
- description: Remote MCP server at api.umtri.io.
  name: Umtri MCP Server
  slug: umtri-io-mcp-yml
modified: '2026-11-27'
name: Umtri
nav: Providers
network: true
overview: 'Umtri is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Project-Visualization, Developer Tools, Collaboration, and Privacy.


  Umtri''s developer surface includes documentation, getting-started guide, support, and 6 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 14.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.24
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 34.9
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Umtri Domain Security
  slug: umtri-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: umtri-io
tags:
- Artificial Intelligence
- Project-Visualization
- Developer Tools
- Collaboration
- Privacy
website: https://umtri.io/
---
