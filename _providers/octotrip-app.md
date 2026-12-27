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
    agent_skills: verified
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
  score: 11.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/octotrip-app/mcp/octotrip-app-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/octotrip-app-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/octotrip-app/hosts/octotrip-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/octotrip-app-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/octotrip
- group: auth
  href: https://artifacts.apis.io/octotrip-app/security/octotrip-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/octotrip-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://octotrip.app/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/octotrip/rental-cars
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/octotrip/flights
coverage:
  checked: '2026-10-30'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found despite probing known hosts.
  evidence:
  - status: 404
    url: https://api.octotrip.app/openapi.json
  - status: 404
    url: https://octotrip.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: OctoTrip provides free MCP servers for travel search, offering live flight and rental car data without requiring API keys or authentication. The platform enables AI agents and developers to integrate real-time travel intelligence into applications instantly, supporting both web and mobile clients. It emphasizes open access, zero configuration, and supports multiple MCP clients, fostering seamless travel data integration for human users and AI agents alike.
image: https://octotrip.app/assets/images/OctoTrip_Logo.png
layout: provider
modified: '2026-10-30'
name: octotrip-app
nav: Providers
network: true
overview: octotrip-app is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, MCP, Flights, and Rental Cars.
random_paper: 10
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 7.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.79
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 6.3
    discoverability: 51.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.8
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
screenshot: https://apis.io/screenshots/octotrip-app/octotrip-app-2026-11-03T140434.png
security:
- kind: domain-security
  name: octotrip-app Domain Security
  slug: octotrip-app-domain-security
  summary_line: TLSv1.3
slug: octotrip-app
tags:
- Company
- Travel
- MCP
- Flights
- Rental Cars
website: https://octotrip.app/
---
