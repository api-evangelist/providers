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
- group: company
  title: ''
  type: Website
  url: https://reliv.la
- group: operate
  title: ''
  type: Support
  url: https://reliv.la/contacto-reliv/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reliv.la/wp-content/uploads/2026/05/2026-01Ene-07-Aviso-Legal-WebInformativa-Reliv-vnp.pdf
- group: auth
  href: https://artifacts.apis.io/reliv/security/reliv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reliv-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/reliv/terms/reliv-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reliv-terms-of-service.yml
created: '2026-07-17'
description: Reliv is a digital medical ecosystem operating in Ecuador and Mexico that aims to simplify healthcare management for clinics, hospitals, doctors, and patients. Its platform combines a Hospital Information System (HIS) for hospital and clinic operations, an Electronic Health Record (EHR) offering digital clinical histories with online scheduling and electronic prescriptions, and a patient-facing Pacientes mobile app for appointments, digital prescriptions, and offers. Reliv positions itself as the first integrated digital medical ecosystem of Ecuador and runs a Reliv Academy training platform. Surfaced as a 500 Global portfolio company and added to the API Evangelist network as a lead; no public API, developer portal, or documentation surface was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reliv.png
layout: provider
modified: '2026-07-21'
name: Reliv
nav: Providers
network: true
overview: 'Reliv is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Electronic Health Records, Hospital Information System, and Digital Health.


  Reliv''s developer surface includes support and 4 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.0
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ecuador
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reliv/reliv-2026-09-02T153322.png
security:
- kind: domain-security
  name: Reliv Domain Security
  slug: reliv-domain-security
  summary_line: TLSv1.3 · DMARC
slug: reliv
tags:
- Company
- Healthcare
- Electronic Health Records
- Hospital Information System
- Digital Health
- Medical Software
- Ecuador
- Mexico
website: https://reliv.la
---
