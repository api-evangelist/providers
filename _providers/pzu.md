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
- group: other
  href: https://artifacts.apis.io/pzu/hosts/pzu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pzu-hosts.yml
- group: auth
  href: https://artifacts.apis.io/pzu/security/pzu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pzu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pzu.pl/
- group: company
  title: ''
  type: Blog
  url: https://blog.pzu.pl/
- group: start
  title: ''
  type: Login
  url: https://moje.pzu.pl/
- group: operate
  title: ''
  type: Support
  url: https://www.pzu.pl/kontakt-i-pomoc
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pzu.pl/regulaminy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pzu.pl/polityka-prywatnosci
- group: company
  title: ''
  type: Newsroom
  url: https://www.pzu.pl/en/investor-relations/about-the-group/news
- group: other
  title: ''
  type: AccessibilityStatement
  url: https://www.pzu.pl/kontakt-i-pomoc/dostepnosc-cyfrowa
coverage:
  checked: '2026-11-24'
  detail: pzu.pl serves only insurance product, customer-portal and investor pages; api.pzu.pl does not resolve, www.pzu.pl/api and /llms.txt return 410, and preflight contract discovery across 14 pzu.pl hosts found no OpenAPI, AsyncAPI, GraphQL or MCP surface.
  evidence:
  - status: 200
    url: https://www.pzu.pl/
  - status: 410
    url: https://www.pzu.pl/api
  - status: 410
    url: https://www.pzu.pl/llms.txt
  - status: 404
    url: https://www.pzu.pl/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: PZU (Powszechny Zaklad Ubezpieczen SA) is the largest insurance group in Poland and Central and Eastern Europe, offering property, motor, life and health insurance, pensions and investment products to individuals and businesses through pzu.pl, its Moje PZU customer portal and an agent network. It publishes no public developer program, API documentation or machine-readable contract.
image: https://www.pzu.pl/_fileserver/item/1554937
layout: provider
modified: '2026-11-24'
name: PZU
nav: Providers
network: true
overview: 'PZU is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Financial Services, Poland, and Life Insurance.


  PZU''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 11.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.91
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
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
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PZU Domain Security
  slug: pzu-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: pzu
tags:
- Company
- Insurance
- Financial Services
- Poland
- Life Insurance
- Pensions
website: https://www.pzu.pl/
---
