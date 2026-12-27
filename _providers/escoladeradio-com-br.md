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
- description: Programmatic access to courses, teachers, podcasts, blog and radio streaming for Escola de Rádio TV & Web (ER+).
  name: Escola de Rádio API
  slug: escola-de-r-dio-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Security
  url: https://www.escoladeradio.com.br/.well-known/security-policy.txt
- group: agent
  href: https://artifacts.apis.io/escoladeradio-com-br/llms/escoladeradio-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/escoladeradio-com-br-llms.txt
- group: agent
  href: https://artifacts.apis.io/escoladeradio-com-br/mcp/escoladeradio-com-br-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/escoladeradio-com-br-mcp.yml
- group: auth
  href: https://artifacts.apis.io/escoladeradio-com-br/well-known/escoladeradio-com-br-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/escoladeradio-com-br-security.txt
- group: auth
  href: https://artifacts.apis.io/escoladeradio-com-br/well-known/escoladeradio-com-br-escoladeradio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/escoladeradio-com-br-escoladeradio-security.txt
- group: agent
  href: https://artifacts.apis.io/escoladeradio-com-br/well-known/escoladeradio-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/escoladeradio-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/escoladeradio-com-br/hosts/escoladeradio-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/escoladeradio-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/escoladeradio-com-br/vendors/escoladeradio-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/escoladeradio-com-br-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.escoladeradio.com.br/aluno/login
- group: company
  title: ''
  type: Blog
  url: https://www.escoladeradio.com.br/blog
- group: auth
  href: https://artifacts.apis.io/escoladeradio-com-br/security/escoladeradio-com-br-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/escoladeradio-com-br-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/escoladeradio-com-br/security/escoladeradio-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/escoladeradio-com-br-domain-security.yml
- group: agent
  title: ''
  type: mcp
  url: https://www.escoladeradio.com.br/api/mcp
- group: company
  title: ''
  type: Website
  url: https://escoladeradio.com.br/
coverage:
  checked: '2026-11-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found; only an MCP endpoint provides tool listings.
  evidence:
  - status: 404
    url: https://www.escoladeradio.com.br/api
  - status: 200
    url: https://www.escoladeradio.com.br/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Escola de Rádio TV & Web é uma instituição brasileira que oferece cursos de locução, rádio, TV, podcast e comunicação, tanto presenciais quanto a distância (EAD), com certificação DRT no Rio de Janeiro. Fundada por Ruy Jobim, a escola forma profissionais que se tornam referência no mercado de comunicação no Brasil, oferecendo formação prática e conteúdo atualizado.
image: https://www.escoladeradio.com.br/og/home.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.escoladeradio.com.br.
  name: Escola de Rádio TV & Web MCP Server
  slug: escoladeradio-com-br-mcp-yml
modified: '2026-11-07'
name: Escola de Rádio TV & Web
nav: Providers
network: true
overview: 'Escola de Rádio TV & Web is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Media, Broadcasting, Training, and Brazil.


  Escola de Rádio TV & Web''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 18.4
      score: 14.4
      weight: 0.15
    base: 12.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.72
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 85.0
    operational_transparency: 9.5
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
  previous_composite: 11.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Escola de Rádio TV & Web Domain Security
  slug: escoladeradio-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Escola de Rádio TV & Web Vulnerability Disclosure
  slug: escoladeradio-com-br-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: escoladeradio-com-br
tags:
- Education
- Media
- Broadcasting
- Training
- Brazil
- Company
website: https://escoladeradio.com.br/
---
