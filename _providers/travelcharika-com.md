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
  href: https://artifacts.apis.io/travelcharika-com/llms/travelcharika-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/travelcharika-com-llms.txt
- group: build
  href: https://artifacts.apis.io/travelcharika-com/mcp/travelcharika-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/travelcharika-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/travelcharika-com/mcp/travelcharika-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/travelcharika-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/travelcharika-com/hosts/travelcharika-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/travelcharika-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/travelcharika-com/vendors/travelcharika-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/travelcharika-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://travelcharika.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://travelcharika.com/privacy/
- group: auth
  href: https://artifacts.apis.io/travelcharika-com/security/travelcharika-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/travelcharika-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://travelcharika.com/
coverage:
  checked: '2026-11-27'
  detail: TravelCharika provides travel recommendation content but does not expose a public API.
  evidence:
  - status: 200
    url: https://travelcharika.com/
  reason: not-a-software-company
  state: none
created: '2026-11-26'
description: TravelCharika is a travel recommendation service operated by PrimeKamp LLC. It provides curated weekly newsletters, destination guides, holiday suggestions, flight and accommodation links, and AI‑assisted travel planning. The site aggregates weather data, travel insurance options, car‑hire services, and mobile data eSIMs, earning commissions from bookings while offering free content to users. It aims to inspire travelers with personalized suggestions and up‑to‑date travel information.
layout: provider
mcp_servers:
- description: Remote MCP server at travelcharika.com.
  name: TravelCharika MCP Server
  slug: travelcharika-com-mcp-yml
modified: '2026-11-26'
name: TravelCharika
nav: Providers
network: true
overview: TravelCharika is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Recommendations, Newsletters, Artificial Intelligence, and Tourism.
random_paper: 21
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 8.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.99
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TravelCharika Domain Security
  slug: travelcharika-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: travelcharika-com
tags:
- Travel
- Recommendations
- Newsletters
- Artificial Intelligence
- Tourism
website: https://travelcharika.com/
---
