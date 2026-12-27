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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.aeonindustrial.com/
- group: company
  title: ''
  type: About
  url: https://www.aeonindustrial.com/who-we-are
- group: company
  title: ''
  type: Blog
  url: https://www.aeonindustrial.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.aeonindustrial.com/contact
- group: start
  title: ''
  type: Login
  url: https://www.aeonindustrial.com/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aeoninc/
- group: agent
  href: https://artifacts.apis.io/aeon-industrial/well-known/aeon-industrial-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aeon-industrial-well-known.yml
- group: auth
  href: https://artifacts.apis.io/aeon-industrial/security/aeon-industrial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aeon-industrial-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/aeon-industrial/llms/aeon-industrial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aeon-industrial-llms.txt
coverage:
  checked: '2026-09-10'
  detail: Aeon Industrial builds precision tactical missile hardware and its embedded ODIN targeting software as a delivered defense product, with no developer program of any kind — the marketing site links only to /portal and /login, its ODIN page advertises an "open architecture" but publishes no interface contract for it, and the only machine-readable documents served anywhere are the WorkOS AuthKit OIDC and OAuth discovery files behind its partner-portal SSO.
  evidence:
  - status: 200
    url: https://www.aeonindustrial.com/
  - status: 200
    url: https://www.aeonindustrial.com/what-we-do/odin
  - status: 404
    url: https://www.aeonindustrial.com/openapi.json
  - status: 404
    url: https://www.aeonindustrial.com/.well-known/agent-card.json
  - status: 307
    url: https://www.aeonindustrial.com/llms.txt
  - status: 200
    url: https://auth.aeonindustrial.com/.well-known/openid-configuration
  reason: no-developer-program
  state: none
created: '2026-09-10'
description: Aeon Industrial is an American defense technology company, founded in 2023 and headquartered in the Austin, Texas area, that designs and manufactures affordable precision tactical weapon systems. Its two named products are ODIN, an autonomous precision targeting software package that observes, detects, interrogates and neutralizes threats and is advertised as an open architecture installable on third-party hardware, and Zeus, a modular software-defined tactical missile system powered by ODIN. The company is vertically integrated, building in-house from commercially available American-made components, and sells to U.S. and allied defense customers. Aeon publishes no public developer program, API, SDK or machine-readable specification; its only public machine-readable documents are the OpenID Connect and OAuth 2.0 discovery files served by its own WorkOS AuthKit identity host for its login-gated partner portal.
image: https://www.aeonindustrial.com/images/og-image.png
layout: provider
modified: '2026-09-10'
name: Aeon Industrial
nav: Providers
network: true
overview: 'Aeon Industrial is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defense, Defense Technology, Aerospace, and Weapon Systems.


  Aeon Industrial''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 13.3
      score: 7.8
      weight: 0.15
    base: 7.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aeon-industrial/aeon-industrial-2026-10-11T092920.png
security:
- kind: domain-security
  name: Aeon Industrial Domain Security
  slug: aeon-industrial-domain-security
  summary_line: TLSv1.3 · HSTS
slug: aeon-industrial
tags:
- Company
- Defense
- Defense Technology
- Aerospace
- Weapon Systems
- Manufacturing
- Autonomous Systems
- Targeting Software
- Hardware
- Government
website: https://www.aeonindustrial.com/
---
