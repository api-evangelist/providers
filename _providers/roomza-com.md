---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/roomza-com/plans/roomza-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roomza-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/roomza-com/llms/roomza-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roomza-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/roomza-com/mcp/roomza-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/roomza-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/roomza-com/well-known/roomza-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roomza-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/roomza-com/hosts/roomza-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roomza-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/roomza-com/vendors/roomza-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roomza-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.roomza.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.roomza.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.roomza.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.roomza.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.roomza.com/for-hotels/help/plans
- group: start
  title: ''
  type: Login
  url: https://www.roomza.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.roomza.com/blog
- group: auth
  href: https://artifacts.apis.io/roomza-com/security/roomza-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roomza-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.roomza.com/
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found despite probing known endpoints.
  evidence:
  - status: error
    url: https://api.roomza.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Roomza provides a data-driven hospitality platform that scores hotel rooms based on verified guest stays, offering travelers up to 20% off the hotel’s own price. The service includes structured data for AI assistants, room-level truth layers, and intelligence tools for hotels, backed by a Love Your Room Guarantee.
image: https://www.roomza.com/og-default.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.roomza.com.
  name: Roomza MCP Server
  slug: roomza-com-mcp-yml
modified: '2026-11-23'
name: Roomza
nav: Providers
network: true
overview: 'Roomza is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hospitality, Hotels, Data, Artificial Intelligence, and Travel.


  Roomza''s developer surface includes support, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Roomza Plans Pricing
  plan_count: 2
  slug: roomza-com-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    base: 19.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.96
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 20.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Roomza Domain Security
  slug: roomza-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: roomza-com
tags:
- Hospitality
- Hotels
- Data
- Artificial Intelligence
- Travel
website: https://www.roomza.com/
---
