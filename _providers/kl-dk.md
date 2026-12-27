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
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/kl-dk/well-known/kl-dk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kl-dk-well-known.yml
- group: other
  href: https://artifacts.apis.io/kl-dk/hosts/kl-dk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kl-dk-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.kl.dk/media/ja4futu2/kommunernes-adresser-og-e-mail.xlsx
- group: auth
  href: https://artifacts.apis.io/kl-dk/security/kl-dk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kl-dk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kl.dk
- group: company
  title: ''
  type: About
  url: https://www.kl.dk/om-kl
- group: operate
  title: ''
  type: Support
  url: https://www.kl.dk/om-kl/kontakt-til-kl
- group: company
  title: ''
  type: Blog
  url: https://www.kl.dk/forsidenyheder
- group: docs
  title: ''
  type: Documentation
  url: https://rammearkitektur.kl.dk/om-rammearkitekturen
coverage:
  checked: '2026-11-10'
  detail: KL (www.kl.dk) is a municipal interest organisation whose only technical surface is the reference-architecture/data-standards site rammearkitektur.kl.dk; api.kl.dk does not resolve and no OpenAPI, GraphQL, MCP or agent card was found on any kl.dk host.
  evidence:
  - status: 200
    url: https://www.kl.dk
  - status: 200
    url: https://rammearkitektur.kl.dk/
  - status: 0
    url: https://api.kl.dk/
  reason: no-developer-program
  state: none
created: '2026-11-10'
description: Kommunernes Landsforening (KL, Local Government Denmark) is the interest organisation and association of Denmark's 98 municipalities. It negotiates the municipal economy with the state, advises municipalities and maintains the Faelleskommunal Rammearkitektur (the joint municipal reference architecture and data standards at rammearkitektur.kl.dk); shared municipal IT systems and integrations are operated by its sister company KOMBIT. KL publishes no developer program or public API of its own.
image: https://www.kl.dk/media/0y3dbrli/kl-huset.jpg?rxy=0.47504674459966856,0.49939566653460965&width=1200&height=630&quality=90&v=1dc9510ac483160
layout: provider
modified: '2026-11-10'
name: Kommunernes Landsforening
nav: Providers
network: true
overview: 'Kommunernes Landsforening is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, Local Government, Denmark, and Municipalities.


  Kommunernes Landsforening''s developer surface includes support, engineering blog, documentation, and 6 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.5
      facet: regulatory
      mean: 13.3
      score: 10.0
      weight: 0.15
    base: 8.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.77
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kl-dk/kl-dk-2026-12-08T222933.png
security:
- kind: domain-security
  name: Kommunernes Landsforening Domain Security
  slug: kl-dk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kl-dk
tags:
- Company
- Government
- Local Government
- Denmark
- Municipalities
- Data Standards
- Reference Architecture
website: https://www.kl.dk
---
