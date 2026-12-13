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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: FamilyWell – The family organizer for the people you live with
  name: FamilyWell API
  slug: familywell-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/familywell/mcp/familywell-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/familywell-mcp.yml
- group: agent
  href: https://artifacts.apis.io/familywell/well-known/familywell-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/familywell-well-known.yml
- group: other
  href: https://artifacts.apis.io/familywell/hosts/familywell-hosts.yml
  title: ''
  type: Hosts
  url: hosts/familywell-hosts.yml
- group: other
  href: https://artifacts.apis.io/familywell/vendors/familywell-vendors.yml
  title: ''
  type: Vendors
  url: vendors/familywell-vendors.yml
- group: auth
  href: https://artifacts.apis.io/familywell/security/familywell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/familywell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI or other machine‑readable contract found on familywell.org despite probing common spec endpoints and developer pages.
  evidence:
  - status: 404
    url: https://familywell.org/openapi.json
  - status: 404
    url: https://familywell.org/openapi.yaml
  - status: 404
    url: https://familywell.org/swagger.json
  - status: 404
    url: https://familywell.org/v1/openapi.json
  - status: 404
    url: https://familywell.org/api-docs
  - status: 404
    url: https://familywell.org/docs
  - status: 404
    url: https://familywell.org/redoc
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: 'FamilyWell is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.familywell.co requiring OAuth.
  name: FamilyWell MCP Server
  slug: familywell-mcp-yml
modified: '2026-12-01'
name: FamilyWell
nav: Providers
network: true
overview: FamilyWell is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 14
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.62
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 3.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FamilyWell Domain Security
  slug: familywell-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: familywell
tags:
- Company
website: https://www.nasdaqprivatemarket.com/
---
