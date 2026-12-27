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
- description: Public MCP API for Straws Soda.
  name: Straws Soda API
  slug: straws-soda-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/strawssoda-com/llms/strawssoda-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/strawssoda-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/strawssoda-com/mcp/strawssoda-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/strawssoda-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/strawssoda-com/hosts/strawssoda-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/strawssoda-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/strawssoda-com/vendors/strawssoda-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/strawssoda-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.strawssoda.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.strawssoda.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.strawssoda.com/till/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.strawssoda.com/guides
- group: auth
  href: https://artifacts.apis.io/strawssoda-com/security/strawssoda-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strawssoda-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://strawssoda.com/
coverage:
  checked: '2026-11-26'
  detail: Provider only offers a public MCP endpoint without an OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.strawssoda.com/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Straws Soda is a local soda shop in Batesville, Arkansas offering "dirty" sodas made with real flavors, Torani Puremade syrups, and fresh fruit. The shop provides drive‑thru pickup, online ordering, catering, and a rewards program. It serves the community with a variety of soda options, seasonal drinks, and merchandise, emphasizing a friendly, small‑town atmosphere.
image: https://www.strawssoda.com/opengraph-image?d2e05ea27a2dca41
layout: provider
mcp_servers:
- description: Remote MCP server at www.strawssoda.com.
  name: Straws Soda MCP Server
  slug: strawssoda-com-mcp-yml
modified: '2026-11-25'
name: Straws Soda
nav: Providers
network: true
overview: 'Straws Soda is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SODA, Drive-Thru, Catering, Rewards, and Franchise.


  Straws Soda''s developer surface includes documentation and 9 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.08
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 14.1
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
  name: Straws Soda Domain Security
  slug: strawssoda-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: strawssoda-com
tags:
- SODA
- Drive-Thru
- Catering
- Rewards
- Franchise
website: https://strawssoda.com/
---
