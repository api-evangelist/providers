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
- group: auth
  href: https://artifacts.apis.io/uniaffitti-com/security/uniaffitti-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uniaffitti-com-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/uniaffitti-com/mcp/uniaffitti-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/uniaffitti-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/uniaffitti-com/hosts/uniaffitti-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uniaffitti-com-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.uniaffitti.com/en/guides/renting-to-students
- group: company
  title: ''
  type: Website
  url: https://uniaffitti.com/
coverage:
  checked: '2026-11-27'
  detail: Provider only offers a JSON MCP endpoint and HTML guides, no OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://www.uniaffitti.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: UniAffitti is an online platform that connects university students with available housing near their campuses across the world. It aggregates moderated rental listings, enabling direct communication between students and property owners. The service emphasizes transparent information, allowing users to filter by location, price, and university, and provides a chat feature for direct inquiries. UniAffitti aims to simplify the search for student accommodation while ensuring listings are verified for quality and relevance.
image: https://www.uniaffitti.com/assets/hero-university-student-home.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.uniaffitti.com.
  name: UniAffitti MCP Server
  slug: uniaffitti-com-mcp-yml
modified: '2026-11-27'
name: UniAffitti
nav: Providers
network: true
overview: 'UniAffitti is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Housing, Students, Real Estate, and Marketplace.


  UniAffitti''s developer surface includes documentation and 4 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 7.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.44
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
    developer_ergonomics: 9.3
    discoverability: 51.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UniAffitti Domain Security
  slug: uniaffitti-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: uniaffitti-com
tags:
- Company
- Housing
- Students
- Real Estate
- Marketplace
website: https://uniaffitti.com/
---
