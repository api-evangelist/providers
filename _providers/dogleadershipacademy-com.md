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
- description: API for Dog Leadership Academy's platform, accessed via MCP endpoints.
  name: Dog Leadership Academy API
  slug: dog-leadership-academy-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/dogleadershipacademy-com/llms/dogleadershipacademy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dogleadershipacademy-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/dogleadershipacademy-com/mcp/dogleadershipacademy-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dogleadershipacademy-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/dogleadershipacademy-com/hosts/dogleadershipacademy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dogleadershipacademy-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://dogleadershipacademy.com/login/
- group: auth
  href: https://artifacts.apis.io/dogleadershipacademy-com/security/dogleadershipacademy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dogleadershipacademy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dogleadershipacademy.com/
coverage:
  checked: '2026-11-05'
  detail: Provider only offers MCP endpoints without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://dogleadershipacademy.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-05'
description: Dog Leadership Academy offers online dog training led by Sydney behaviourist George Tran. Their personalised, opinionated, progress‑tracked programs help owners improve canine behaviour. Visitors can start with a free 2‑minute behaviour assessment and access courses covering obedience, confidence building, and problem solving, all delivered through an interactive web platform.
image: https://www.dogleadershipacademy.com/assets/og-home.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at dogleadershipacademy.com.
  name: Dog Leadership Academy MCP Server
  slug: dogleadershipacademy-com-mcp-yml
modified: '2026-11-05'
name: Dog Leadership Academy
nav: Providers
network: true
overview: Dog Leadership Academy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Dog Training, Online Education, Behavioural Science, Pets, and Australia.
random_paper: 19
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 8.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.2
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 6.2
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
  name: Dog Leadership Academy Domain Security
  slug: dogleadershipacademy-com-domain-security
  summary_line: TLSv1.3
slug: dogleadershipacademy-com
tags:
- Dog Training
- Online Education
- Behavioural Science
- Pets
- Australia
website: https://dogleadershipacademy.com/
---
