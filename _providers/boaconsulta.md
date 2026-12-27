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
  type: BlogRSS
  url: https://blog.boaconsulta.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.boaconsulta.com
- group: company
  title: ''
  type: Blog
  url: https://blog.boaconsulta.com/
- group: operate
  title: ''
  type: Support
  url: https://suporte.boaconsulta.com/pt-br/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.boaconsulta.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://profissionais.boaconsulta.com/planos-e-precos/
- group: start
  title: ''
  type: Login
  url: https://gestao.boaconsulta.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gestao.boaconsulta.com/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gestao.boaconsulta.com/politica-de-privacidade
- group: agent
  href: https://artifacts.apis.io/boaconsulta/llms/boaconsulta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boaconsulta-llms.txt
- group: agent
  href: https://artifacts.apis.io/boaconsulta/well-known/boaconsulta-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/boaconsulta-well-known.yml
- group: auth
  href: https://artifacts.apis.io/boaconsulta/security/boaconsulta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boaconsulta-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/boaconsulta/terms/boaconsulta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boaconsulta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boaconsulta/privacy/boaconsulta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boaconsulta-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/boaconsulta/eligibility/boaconsulta-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boaconsulta-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/boaconsulta/data-license/boaconsulta-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/boaconsulta-data-license.yml
created: '2026-07-17'
description: BoaConsulta is a Brazilian digital-health platform, founded in 2012 and part of the Pixeon healthtech group, that connects patients, health professionals, and institutions. It pairs a free B2C marketplace for booking in-person consultations, teleconsultations, exams, and vaccinations with a full B2B/SaaS practice-management system (150+ integrated modules covering smart scheduling, electronic health records, telemedicine, financial management, TISS insurance billing, inventory, and automated reminders). The platform reports more than 58,000 health professionals, 1.7 million registered patients, and over 2 million appointments, with LGPD-compliant end-to-end encryption and daily automated backups. It has no public developer API; this profile is enriched from BoaConsulta's own public surfaces (llms.txt, status page, help center, blog, and legal pages).
image: https://www.boaconsulta.com/img/logo-blue.png
layout: provider
modified: '2026-10-06'
name: BoaConsulta
nav: Providers
network: true
overview: 'BoaConsulta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Appointment Booking, and Marketplace.


  BoaConsulta''s developer surface includes engineering blog, support, pricing, and 13 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 15.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.5
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 13.5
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
screenshot: https://apis.io/screenshots/boaconsulta/boaconsulta-2026-07-25T203518.png
security:
- kind: domain-security
  name: BoaConsulta Domain Security
  slug: boaconsulta-domain-security
  summary_line: TLSv1.3
slug: boaconsulta
tags:
- Company
- Healthcare
- Telehealth
- Appointment Booking
- Marketplace
- Software-as-a-Service
- Practice Management
- Electronic Health Records
- Brazil
- LGPD
website: https://www.boaconsulta.com
---
