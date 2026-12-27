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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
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
  score: 8.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference page discovered at https://kodvena.hu/api (404 page, no contract)
  name: Kodvena API
  slug: api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/kodvena-hu/llms/kodvena-hu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kodvena-hu-llms.txt
- group: agent
  href: https://artifacts.apis.io/kodvena-hu/mcp/kodvena-hu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kodvena-hu-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kodvena-hu/well-known/kodvena-hu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kodvena-hu-well-known.yml
- group: other
  href: https://artifacts.apis.io/kodvena-hu/hosts/kodvena-hu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kodvena-hu-hosts.yml
- group: other
  href: https://artifacts.apis.io/kodvena-hu/vendors/kodvena-hu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kodvena-hu-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://kodvena.hu/szojegyzek/webhook
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kodvena
- group: auth
  href: https://artifacts.apis.io/kodvena-hu/security/kodvena-hu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kodvena-hu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kodvena.hu/
- group: docs
  title: ''
  type: Documentation
  url: https://kodvena.hu/api-dokumentacio
- group: company
  title: ''
  type: Blog
  url: https://kodvena.hu/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://kodvena.hu/rolunk
coverage:
  checked: '2026-11-14'
  detail: API reference page https://kodvena.hu/api returns 404 and no machine‑readable spec was found.
  evidence:
  - status: 404
    url: https://kodvena.hu/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Kódvéna is a Hungarian web development service founded in 2006, offering website, webshop, custom software, and system integration solutions. They provide AI‑assisted development, rapid prototyping, and modernization of existing sites. With over twenty years of experience, they serve businesses across commerce, healthcare, education, and more, emphasizing fast, affordable, and quality web solutions.
image: https://kodvena.hu/og/kodvena-1200x630.png
layout: provider
mcp_servers:
- description: Remote MCP server at kodvena.hu.
  name: Kódvéna MCP Server
  slug: kodvena-hu-mcp-yml
modified: '2026-11-13'
name: Kódvéna
nav: Providers
network: true
overview: 'Kódvéna is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Web Development, AI Assistant, Custom Software, E-Commerce, and Hungary.


  Kódvéna''s developer surface includes documentation, engineering blog, getting-started guide, and 9 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.36
      facet: regulatory
      mean: 17.9
      score: 2.2
      weight: 0.15
    base: 12.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.7
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - hungary
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kodvena-hu/kodvena-hu-2026-12-08T223227.png
security:
- kind: domain-security
  name: Kódvéna Domain Security
  slug: kodvena-hu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kodvena-hu
tags:
- Web Development
- AI Assistant
- Custom Software
- E-Commerce
- Hungary
website: https://kodvena.hu/
---
