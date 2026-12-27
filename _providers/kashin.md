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
  href: https://artifacts.apis.io/kashin/hosts/kashin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kashin-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kashin.app/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kashin.app/privacidad
- group: company
  title: ''
  type: Blog
  url: https://kashin.app/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kashin.app/
- group: auth
  href: https://artifacts.apis.io/kashin/security/kashin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kashin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kashin.app/
coverage:
  checked: '2026-12-18'
  detail: Kashin provides a mobile loan service with no public API documented; attempts to fetch OpenAPI specs returned 404.
  evidence:
  - status: 404
    url: https://api.kashin.app/openapi.json
  reason: tenant-only
  state: none
created: '2026-12-17'
description: Kashin is a Peruvian fintech company offering fast, short‑term micro‑loans through its mobile app. It provides loans from S/50 to S/800 with approval in under an hour, targeting individuals and small businesses. The service is regulated by the Superintendencia de Banca, Seguros y AFP and operates under Trustek S.A.C. Kashin emphasizes transparent terms, no hidden fees, and a digital wallet powered by GMoney S.A. The platform includes a help center, blog, and transparent privacy and terms pages.
image: https://kashin.app/banner.jpg
layout: provider
modified: '2026-12-17'
name: Kashin
nav: Providers
network: true
overview: 'Kashin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Loans, Peru, and Mobile App.


  Kashin''s developer surface includes engineering blog, documentation, and 5 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.39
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
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - peru
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 9.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kashin Domain Security
  slug: kashin-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: kashin
tags:
- Company
- Fintech
- Loans
- Peru
- Mobile App
website: https://kashin.app/
---
