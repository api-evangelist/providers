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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blog.insee.fr/mentions-legales/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blog.insee.fr/donnees-personnelles/
- group: other
  href: https://artifacts.apis.io/insee/hosts/insee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/insee-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.insee.fr/
- group: auth
  href: https://artifacts.apis.io/insee/security/insee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.insee.fr
coverage:
  checked: '2026-10-14'
  detail: No public API documentation or machine‑readable contract was found after probing the API host.
  evidence:
  - status: 0
    url: https://api.insee.fr
  reason: no-developer-program
  state: none
created: '2026-10-14'
description: INSEE (Institut national de la statistique et des études économiques) is France's national institute for statistics and economic studies. It provides official statistical data, analyses, and publications covering demographics, economy, society, and geography. The institute offers open data portals, APIs, and documentation for developers to access datasets on population, employment, inflation, and more, supporting research, policy making, and public information.
layout: provider
modified: '2026-10-14'
name: INSEE
nav: Providers
network: true
overview: 'INSEE is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Statistics, Government, Data, France, and Economics.


  INSEE''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 13.3
      score: 11.9
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.11
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 8.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/insee/insee-2026-11-03T133834.png
security:
- kind: domain-security
  name: INSEE Domain Security
  slug: insee-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: insee
tags:
- Statistics
- Government
- Data
- France
- Economics
website: https://www.insee.fr
---
