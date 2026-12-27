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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/trainerconnect-com-br/llms/trainerconnect-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trainerconnect-com-br-llms.txt
- group: agent
  href: https://artifacts.apis.io/trainerconnect-com-br/mcp/trainerconnect-com-br-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trainerconnect-com-br-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trainerconnect-com-br/well-known/trainerconnect-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trainerconnect-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/trainerconnect-com-br/hosts/trainerconnect-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trainerconnect-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/trainerconnect-com-br/vendors/trainerconnect-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trainerconnect-com-br-vendors.yml
- group: auth
  href: https://artifacts.apis.io/trainerconnect-com-br/security/trainerconnect-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trainerconnect-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trainerconnect.com.br/
- group: company
  title: ''
  type: Blog
  url: https://trainerconnect.com.br/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.trainerconnect.com.br/
- group: start
  title: ''
  type: Login
  url: https://app.trainerconnect.com.br/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trainerconnect.com.br/privacidade.html
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found on any discovered host.
  evidence:
  - status: 404
    url: https://api.trainerconnect.com.br/openapi.json
  - status: 404
    url: https://app.trainerconnect.com.br/openapi.json
  - status: 404
    url: https://dev.trainerconnect.com.br/openapi.json
  - status: 200
    url: https://web.trainerconnect.com.br/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Trainer Connect is a Brazilian platform that connects fitness professionals with clients, offering tools for scheduling, client management, payment processing, and virtual training sessions. The service emphasizes data privacy under LGPD, integrates with popular calendars, and provides analytics for trainers to grow their business. It operates across web and mobile applications, supporting both Portuguese and English languages.
image: https://trainerconnect.com.br/assets/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.trainerconnect.com.br.
  name: Trainer Connect MCP Server
  slug: trainerconnect-com-br-mcp-yml
modified: '2026-11-26'
name: Trainer Connect
nav: Providers
network: true
overview: 'Trainer Connect is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Scheduling, Payments, Analytics, and Brazil.


  Trainer Connect''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.35
      facet: regulatory
      mean: 19.5
      score: 10.5
      weight: 0.15
    base: 11.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.62
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trainer Connect Domain Security
  slug: trainerconnect-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trainerconnect-com-br
tags:
- Fitness
- Scheduling
- Payments
- Analytics
- Brazil
website: https://trainerconnect.com.br/
---
