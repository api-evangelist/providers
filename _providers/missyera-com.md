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
  href: https://artifacts.apis.io/missyera-com/llms/missyera-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/missyera-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/missyera-com/mcp/missyera-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/missyera-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/missyera-com/hosts/missyera-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/missyera-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://missyera.com/terminos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://missyera.com/privacidad/
- group: company
  title: ''
  type: Newsroom
  url: https://missyera.com/press/
- group: company
  title: ''
  type: Blog
  url: https://missyera.com/blog/
- group: auth
  href: https://artifacts.apis.io/missyera-com/security/missyera-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/missyera-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://missyera.com/
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found at known endpoints.
  evidence:
  - status: 404
    url: https://missyera.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Miss Yera is a Peruvian AI consulting firm that helps enterprises adopt artificial intelligence. They offer executive AI programs, consulting, automation agents, in‑company training, speaker engagements, and AI‑powered web solutions. Their services span sectors such as retail, finance, logistics, mining, energy, telecommunications, health, and consumer goods, aiming to deliver measurable ROI within 30 days.
image: https://missyera.com/static/media/paginas/covers/ligeras/home.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at missyera.com.
  name: Miss Yera MCP Server
  slug: missyera-com-mcp-yml
modified: '2026-11-18'
name: Miss Yera
nav: Providers
network: true
overview: 'Miss Yera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Consulting, Peru, Enterprise, and Automation.


  Miss Yera''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 9.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.78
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
    developer_ergonomics: 2.3
    discoverability: 60.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - peru
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Miss Yera Domain Security
  slug: missyera-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: missyera-com
tags:
- Artificial Intelligence
- Consulting
- Peru
- Enterprise
- Automation
website: https://missyera.com/
---
