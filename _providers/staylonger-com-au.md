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
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Staylonger provides an MCP server for AI agents to query listings and pricing. Documentation at https://staylonger.com.au/agents
  name: Staylonger API
  slug: staylonger-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/staylonger-com-au/conformance/staylonger-com-au-conformance.yml
  title: ''
  type: Conformance
  url: conformance/staylonger-com-au-conformance.yml
- group: agent
  href: https://artifacts.apis.io/staylonger-com-au/llms/staylonger-com-au-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/staylonger-com-au-llms.txt
- group: agent
  href: https://artifacts.apis.io/staylonger-com-au/mcp/staylonger-com-au-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/staylonger-com-au-mcp.yml
- group: agent
  href: https://artifacts.apis.io/staylonger-com-au/well-known/staylonger-com-au-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/staylonger-com-au-well-known.yml
- group: other
  href: https://artifacts.apis.io/staylonger-com-au/hosts/staylonger-com-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/staylonger-com-au-hosts.yml
- group: other
  href: https://artifacts.apis.io/staylonger-com-au/vendors/staylonger-com-au-vendors.yml
  title: ''
  type: Vendors
  url: vendors/staylonger-com-au-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://staylonger.com.au/host-onboarding
- group: auth
  href: https://artifacts.apis.io/staylonger-com-au/security/staylonger-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/staylonger-com-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://staylonger.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://staylonger.com.au/agents
- group: commercial
  title: ''
  type: TermsOfService
  url: https://staylonger.com.au/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://staylonger.com.au/privacy
coverage:
  checked: '2026-11-25'
  detail: Staylonger only provides an MCP server without a public OpenAPI or other machine‑readable contract.
  evidence:
  - status: 404
    url: https://staylonger.com.au/openapi.json
  - status: 500
    url: https://staylonger.com.au/api/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Staylonger provides extended‑stay rentals across Australia, offering fully furnished homes for stays of 30 nights up to 12 months. It serves people renovating, relocating, on assignment, or digital nomads, delivering 5‑60% cheaper alternatives to hotels with 24‑hour booking, AU‑based support, and AI‑assistant integration via its MCP server.
image: https://staylonger.com.au/images/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at staylonger.com.au.
  name: Staylonger MCP Server
  slug: staylonger-com-au-mcp-yml
modified: '2026-11-25'
name: Staylonger
nav: Providers
network: true
overview: 'Staylonger is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Extended-Stay, Real Estate, Australia, Furnished Homes, and AI Integration.


  Staylonger''s developer surface includes getting-started guide, documentation, and 10 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 16.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.48
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Staylonger Domain Security
  slug: staylonger-com-au-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: staylonger-com-au
tags:
- Extended-Stay
- Real Estate
- Australia
- Furnished Homes
- AI Integration
website: https://staylonger.com.au/
---
