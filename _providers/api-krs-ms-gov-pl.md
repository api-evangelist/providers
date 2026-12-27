---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Keyless RESTful JSON API from the Polish Ministry of Justice returning current (OdpisAktualny) and full (OdpisPelny) National Court Register extracts by KRS number, plus daily and hourly change bullet
  name: Open KRS API (Otwarte API KRS)
  slug: open-krs-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/api-krs-ms-gov-pl/authentication/api-krs-ms-gov-pl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/api-krs-ms-gov-pl-authentication.yml
- group: design
  href: https://artifacts.apis.io/api-krs-ms-gov-pl/conventions/api-krs-ms-gov-pl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/api-krs-ms-gov-pl-conventions.yml
- group: design
  href: https://artifacts.apis.io/api-krs-ms-gov-pl/errors/api-krs-ms-gov-pl-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/api-krs-ms-gov-pl-error-codes.yml
- group: other
  href: https://artifacts.apis.io/api-krs-ms-gov-pl/hosts/api-krs-ms-gov-pl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/api-krs-ms-gov-pl-hosts.yml
- group: auth
  href: https://artifacts.apis.io/api-krs-ms-gov-pl/security/api-krs-ms-gov-pl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/api-krs-ms-gov-pl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prs.ms.gov.pl/
- group: docs
  title: ''
  type: Documentation
  url: https://prs.ms.gov.pl/krs/openApi
- group: start
  title: ''
  type: Portal
  url: https://www.gov.pl/web/sprawiedliwosc/krajowy-rejestr-sadowy
coverage:
  checked: '2026-11-11'
  detail: The Ministry of Justice documents four keyless GET services (OdpisAktualny, OdpisPelny, Biuletyn, BiuletynGodzinowy) only as prose on the Portal Rejestrów Sądowych page; api-krs.ms.gov.pl serves no OpenAPI/Swagger and the docs-to-contract generator could not parse the prose layout.
  evidence:
  - status: 200
    url: https://prs.ms.gov.pl/krs/openApi
  - status: 404
    url: https://api-krs.ms.gov.pl/swagger/v1/swagger.json
  - status: 404
    url: https://api-krs.ms.gov.pl/openapi.json
  - status: 200
    url: https://api-krs.ms.gov.pl/api/krs/OdpisAktualny/0000019193?rodzaj=aktualny&format=json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: The Krajowy Rejestr Sądowy (KRS, National Court Register) is Poland's court-kept register of businesses, associations and other legal entities, operated by the Ministry of Justice (Ministerstwo Sprawiedliwości). Through the Portal Rejestrów Sądowych it publishes the Open KRS API (Otwarte API KRS), a keyless RESTful JSON API that returns current and full register extracts for an entity by its KRS number and daily and hourly bulletins of changes entered into the register.
layout: provider
modified: '2026-11-11'
name: Krajowy Rejestr Sądowy (National Court Register), Poland
nav: Providers
network: true
overview: 'Krajowy Rejestr Sądowy (National Court Register), Poland is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, Business Registry, Open Data, and Poland.


  Krajowy Rejestr Sądowy (National Court Register), Poland''s developer surface includes authentication, documentation, developer portal, and 5 more developer resources.'
plans:
- name: Krajowy Rejestr Sądowy (National Court Register), Poland Plans Pricing
  plan_count: 0
  slug: api-krs-ms-gov-pl-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Krajowy Rejestr Sądowy (National Court Register), Poland Rate Limits
  slug: api-krs-ms-gov-pl-rate-limits
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 13.3
      score: 7.8
      weight: 0.15
    base: 10.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.61
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 62.5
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
  previous_composite: 9.6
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
screenshot: https://apis.io/screenshots/api-krs-ms-gov-pl/api-krs-ms-gov-pl-2026-12-08T192404.png
security:
- kind: authentication
  name: Krajowy Rejestr Sądowy (National Court Register), Poland Authentication
  slug: api-krs-ms-gov-pl-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Krajowy Rejestr Sądowy (National Court Register), Poland Domain Security
  slug: api-krs-ms-gov-pl-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: api-krs-ms-gov-pl
tags:
- Company
- Government
- Business Registry
- Open Data
- Poland
- Legal Entities
- Europe
website: https://prs.ms.gov.pl/
---
