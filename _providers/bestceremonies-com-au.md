---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 11.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Machine-readable MCP endpoint providing tool list and capabilities for Best Ceremonies.
  name: Best Ceremonies MCP
  slug: best-ceremonies-mcp
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/bestceremonies-com-au/llms/bestceremonies-com-au-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bestceremonies-com-au-llms.txt
- group: agent
  href: https://artifacts.apis.io/bestceremonies-com-au/mcp/bestceremonies-com-au-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bestceremonies-com-au-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bestceremonies-com-au/well-known/bestceremonies-com-au-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bestceremonies-com-au-well-known.yml
- group: other
  href: https://artifacts.apis.io/bestceremonies-com-au/hosts/bestceremonies-com-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bestceremonies-com-au-hosts.yml
- group: other
  href: https://artifacts.apis.io/bestceremonies-com-au/vendors/bestceremonies-com-au-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bestceremonies-com-au-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bestceremonies.com.au/privacy/
- group: auth
  href: https://artifacts.apis.io/bestceremonies-com-au/security/bestceremonies-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bestceremonies-com-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bestceremonies.com.au/
- group: other
  href: https://artifacts.apis.io/bestceremonies-com-au/privacy/bestceremonies-com-au-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bestceremonies-com-au-privacy-policy.yml
coverage:
  checked: '2026-11-02'
  detail: Only an MCP endpoint is available, no OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://bestceremonies.com.au/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: Best Ceremonies is a registered marriage celebrant service based in Murwillumbah, NSW, offering weddings, elopements, namings and funerals across the Tweed, Byron and Gold Coast regions. Prices are published and the business is founded in 2026, with a focus on personalized ceremonies and professional service.
image: https://bestceremonies.com.au/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at bestceremonies.com.au.
  name: Best Ceremonies MCP Server
  slug: bestceremonies-com-au-mcp-yml
modified: '2026-11-02'
name: Best Ceremonies
nav: Providers
network: true
overview: Best Ceremonies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marriage, Celebrant, Weddings, and Elopements.
plans:
- name: Best Ceremonies Plans Pricing
  plan_count: 0
  slug: bestceremonies-com-au-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Best Ceremonies Rate Limits
  slug: bestceremonies-com-au-rate-limits
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 9.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.02
  coverage:
    artifact_dirs: 21
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Best Ceremonies Authentication
  slug: bestceremonies-com-au-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Best Ceremonies Domain Security
  slug: bestceremonies-com-au-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: bestceremonies-com-au
tags:
- Company
- Marriage
- Celebrant
- Weddings
- Elopements
- Funerals
website: https://bestceremonies.com.au/
---
