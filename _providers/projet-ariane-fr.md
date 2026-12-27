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
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference page not found; no machine-readable contract discovered.
  name: Projet Ariane API
  slug: projet-ariane-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/projet-ariane-fr/llms/projet-ariane-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/projet-ariane-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/projet-ariane-fr/well-known/projet-ariane-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/projet-ariane-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/projet-ariane-fr/hosts/projet-ariane-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/projet-ariane-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/projet-ariane-fr/vendors/projet-ariane-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/projet-ariane-fr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/projet-ariane-fr/security/projet-ariane-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/projet-ariane-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://projet-ariane.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://www.projet-ariane.fr/mcp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.projet-ariane.fr/mentions-legales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.projet-ariane.fr/confidentialite
- group: operate
  title: ''
  type: Support
  url: https://www.projet-ariane.fr/contact
coverage:
  checked: '2026-11-22'
  detail: Documentation page exists but no OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 404
    url: https://www.projet-ariane.fr/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Projet Ariane is a French public service platform offering orientation guidance for students and professionals. It provides tools for career exploration, test orientation, school and university information, rankings of lycées and collèges, job listings, apprenticeships, and financial aid resources. The service aggregates official open data from ONISEP, France Travail, Parcoursup, MESR, RNCP, and DARES to keep information up‑to‑date.
image: https://www.projet-ariane.fr/opengraph-image
layout: provider
modified: '2026-11-21'
name: Projet Ariane
nav: Providers
network: true
overview: 'Projet Ariane is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Career Guidance, French Government, Open Data, and Student Services.


  Projet Ariane''s developer surface includes documentation, support, and 8 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 18.4
      score: 15.2
      weight: 0.15
    base: 12.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Projet Ariane Domain Security
  slug: projet-ariane-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: projet-ariane-fr
tags:
- Education
- Career Guidance
- French Government
- Open Data
- Student Services
website: https://projet-ariane.fr/
---
