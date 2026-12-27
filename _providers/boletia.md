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
- group: auth
  href: https://artifacts.apis.io/boletia/security/boletia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boletia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boletia.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/boletia
- group: company
  title: ''
  type: Blog
  url: https://blog.boletia.com/eventos
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.boletia.com/hc/es-419
- group: start
  title: ''
  type: Login
  url: https://organizers.boletia.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://boletia.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://boletia.com/aviso-de-privacidad
- group: commercial
  href: https://artifacts.apis.io/boletia/terms/boletia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boletia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boletia/privacy/boletia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boletia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/boletia/eligibility/boletia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boletia-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/boletia/ai-preferences/boletia-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/boletia-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/boletia/data-license/boletia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/boletia-data-license.yml
created: '2026-07-17'
description: Boletia (Boletia Mexico SA de CV) is a Mexican event ticketing, registration, and access-management platform headquartered in Monterrey, Nuevo Leon. Event organizers use Boletia to create and promote events, sell tickets online, manage attendee registration, assign numbered seating, publish billboards (cartelera) and venue pages, and control event-day access and check-in. The platform spans concerts, comedy and stand-up, sports, expos and congresses, festivals, theater, and workshops across Mexico, and provides the payment and infrastructure backend that powers ticket sales for its event organizers. Boletia is backed by 500 Global.
image: https://avatars.githubusercontent.com/u/5132371?v=4
layout: provider
modified: '2026-07-18'
name: Boletia
nav: Providers
network: true
overview: 'Boletia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ticketing, Event, Event Management, and Registration.


  Boletia''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 15.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.61
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boletia/boletia-2026-10-11T183851.png
security:
- kind: domain-security
  name: Boletia Domain Security
  slug: boletia-domain-security
  summary_line: TLSv1.3 · DMARC
slug: boletia
tags:
- Company
- Ticketing
- Event
- Event Management
- Registration
- Payments
- Access Control
- Entertainment
- Mexico
website: https://boletia.com
---
