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
  score: 3.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation is provided via a JavaScript‑rendered guide page without a machine‑readable OpenAPI/GraphQL/AsyncAPI contract.
  name: TravelerLocal API
  slug: travelerlocal-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/travelerlocal-ai/llms/travelerlocal-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/travelerlocal-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/travelerlocal-ai/mcp/travelerlocal-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/travelerlocal-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/travelerlocal-ai/hosts/travelerlocal-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/travelerlocal-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/travelerlocal-ai/vendors/travelerlocal-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/travelerlocal-ai-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.travelerlocal.ai/team
- group: auth
  href: https://artifacts.apis.io/travelerlocal-ai/security/travelerlocal-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/travelerlocal-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://travelerlocal.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.travelerlocal.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.travelerlocal.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.travelerlocal.ai/terms
created: '2026-11-26'
description: TravelerLocal.ai provides an English‑language reference for the administrative side of travelling in mainland China as a foreigner. It details which attractions require advance real‑name reservations tied to passports, ticket release dates, foreign passport acceptance, hotel foreign‑guest registration rules, payment methods, visa‑free entry and transit policies. Covering over 200 destinations and hundreds of attractions, the site publishes guides, datasets and real‑time verification status, helping travelers navigate the complex bureaucracy without reseller links.
image: https://www.travelerlocal.ai/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.travelerlocal.ai.
  name: TravelerLocal.ai MCP Server
  slug: travelerlocal-ai-mcp-yml
modified: '2026-11-26'
name: TravelerLocal.ai
nav: Providers
network: true
overview: 'TravelerLocal.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, China, Reservations, and Guides.


  TravelerLocal.ai''s developer surface includes documentation and 9 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.44
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 9.3
    discoverability: 60.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
    mcp: unknown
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
  name: TravelerLocal.ai Domain Security
  slug: travelerlocal-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: travelerlocal-ai
tags:
- Travel
- China
- Reservations
- Guides
website: https://travelerlocal.ai/
---
