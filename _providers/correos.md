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
- group: agent
  href: https://artifacts.apis.io/correos/well-known/correos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/correos-well-known.yml
- group: other
  href: https://artifacts.apis.io/correos/hosts/correos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/correos-hosts.yml
- group: other
  href: https://artifacts.apis.io/correos/vendors/correos-vendors.yml
  title: ''
  type: Vendors
  url: vendors/correos-vendors.yml
- group: auth
  href: https://artifacts.apis.io/correos/security/correos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/correos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.correos.es
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.correos.es/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.correos.es/s/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.correos.es/s/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.correos.es/s/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.correos.es/s/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developers.correos.es/s/privacidad-web
- group: commercial
  href: https://artifacts.apis.io/correos/terms/correos-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/correos-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/correos/privacy/correos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/correos-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/correos/eligibility/correos-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/correos-eligibility.yml
coverage:
  checked: '2026-10-13'
  detail: Developer portal pages are rendered via JavaScript and provide no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://developers.correos.es/s/?language=es
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-13'
description: Correos is the national postal service of Spain, offering a wide range of mailing, parcel, and logistics solutions. Its digital platform provides APIs for tracking shipments, locating offices, managing Citypaq lockers, and accessing e‑commerce services. The company also runs a developer portal with documentation, sandbox environments, and support resources for integrating its services into applications.
image: https://www.correos.es/content/dam/correos/imagenes/iconos/CORREOS-1000x1000.png
layout: provider
modified: '2026-10-13'
name: Correos
nav: Providers
network: true
overview: 'Correos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Postal, Logistics, and Spain.


  Correos'' developer surface includes documentation, API reference, getting-started guide, and 11 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    base: 16.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.21
  coverage:
    artifact_dirs: 12
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 39.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 17.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/correos/correos-2026-11-03T125357.png
security:
- kind: domain-security
  name: Correos Domain Security
  slug: correos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: correos
tags:
- Company
- Postal
- Logistics
- Spain
website: https://www.correos.es
---
