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
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/travel-art/llms/travel-art-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/travel-art-llms.txt
- group: agent
  href: https://artifacts.apis.io/travel-art/mcp/travel-art-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/travel-art-mcp.yml
- group: other
  href: https://artifacts.apis.io/travel-art/hosts/travel-art-hosts.yml
  title: ''
  type: Hosts
  url: hosts/travel-art-hosts.yml
- group: other
  href: https://artifacts.apis.io/travel-art/vendors/travel-art-vendors.yml
  title: ''
  type: Vendors
  url: vendors/travel-art-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://travel.art/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://travel.art/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://travel.art/news/
- group: auth
  href: https://artifacts.apis.io/travel-art/security/travel-art-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/travel-art-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://travel.art/
coverage:
  checked: '2026-11-27'
  detail: travel.art provides no public developer documentation or API specifications.
  evidence:
  - status: 200
    url: https://travel.art/
  reason: no-developer-program
  state: none
created: '2026-11-26'
description: travel.art is an online platform that curates art‑led travel experiences. It offers museum routes, layover itineraries, city guides, and a calendar of art fairs and biennales worldwide. Users can plan trips around exhibitions, discover timed routes through major museums, and receive curated recommendations for art‑focused journeys. The service aggregates event data, provides detailed guides for airports and cities, and integrates affiliate links for bookings, aiming to blend cultural exploration with travel planning.
image: https://travel.art/social/home-1a178890125f.png
layout: provider
mcp_servers:
- description: Remote MCP server at travel.art.
  name: travel.art MCP Server
  slug: travel-art-mcp-yml
modified: '2026-11-26'
name: travel.art
nav: Providers
network: true
overview: travel.art is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Art, Guides, and Event.
random_paper: 26
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.74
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
    developer_ergonomics: 0.0
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: travel.art Domain Security
  slug: travel-art-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: travel-art
tags:
- Company
- Travel
- Art
- Guides
- Event
website: https://travel.art/
---
