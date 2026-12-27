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
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Oleba MCP provides a JSON-RPC 2.0 interface for accessing Oleba services.
  name: Oleba MCP
  slug: oleba-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/oleba-pl/llms/oleba-pl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oleba-pl-llms.txt
- group: agent
  href: https://artifacts.apis.io/oleba-pl/mcp/oleba-pl-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/oleba-pl-mcp.yml
- group: agent
  href: https://artifacts.apis.io/oleba-pl/well-known/oleba-pl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oleba-pl-well-known.yml
- group: other
  href: https://artifacts.apis.io/oleba-pl/hosts/oleba-pl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oleba-pl-hosts.yml
- group: auth
  href: https://artifacts.apis.io/oleba-pl/security/oleba-pl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oleba-pl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oleba.pl/
- group: operate
  title: ''
  type: Contact
  url: https://oleba.pl/kontakt/
- group: other
  title: ''
  type: Services
  url: https://oleba.pl/
created: '2026-11-19'
description: ABC Remonty Oleba is a Polish renovation company serving Warsaw, Piaseczno and surrounding areas. Since 1998 it offers comprehensive interior finishing services including bathroom remodels, plastering, gypsum board installations, antresoles, and free estimates. The firm emphasizes quality craftsmanship, modern design, and customer satisfaction, positioning itself as a reliable partner for residential and commercial renovation projects.
image: https://oleba.pl/wp-content/uploads/2026/07/Oleba-Kompleksowe-wykonczenia-mieszkan-domow-Warszawa-Piaseczno-najlepsze-firmy-remontowe.webp
layout: provider
mcp_servers:
- description: Remote MCP server at oleba.pl.
  name: ABC Remonty Oleba MCP Server
  slug: oleba-pl-mcp-yml
modified: '2026-11-19'
name: ABC Remonty Oleba
nav: Providers
network: true
overview: ABC Remonty Oleba is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Renovation, Construction, Warsaw, and Piaseczno.
random_paper: 20
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 7.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.83
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 76.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ABC Remonty Oleba Domain Security
  slug: oleba-pl-domain-security
  summary_line: TLSv1.3 · DMARC
slug: oleba-pl
tags:
- Company
- Renovation
- Construction
- Warsaw
- Piaseczno
- Interior Design
website: https://oleba.pl/
---
