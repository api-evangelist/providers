---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://dayamedikapratama.com/
- group: company
  title: ''
  type: About
  url: https://dayamedikapratama.com/about-us/
- group: other
  title: ''
  type: ProductPage
  url: https://afyabetter.com/
- group: other
  title: ''
  type: KnowledgeBase
  url: https://afyabetter.com/documentation/
- group: company
  title: ''
  type: Careers
  url: https://dayamedikapratama.com/careers/
- group: operate
  title: ''
  type: ContactForm
  url: https://dayamedikapratama.com/contact-us/
- group: agent
  href: https://artifacts.apis.io/daya-medika-pratama/llms/daya-medika-pratama-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/daya-medika-pratama-llms.txt
- group: commercial
  href: https://artifacts.apis.io/daya-medika-pratama/plans/daya-medika-pratama-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/daya-medika-pratama-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/daya-medika-pratama/rate-limits/daya-medika-pratama-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/daya-medika-pratama-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/daya-medika-pratama/security/daya-medika-pratama-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/daya-medika-pratama-domain-security.yml
coverage:
  checked: '2026-09-02'
  detail: Daya Medika Pratama ships AFYA Better HIS and AFYA Insurance as installed end-user hospital software sold through a "Talk To Us" form, and the only documentation it publishes is an Indonesian end-user knowledge base at afyabetter.com/documentation/ whose one substantive article is an Excel-template data import walkthrough — no developer portal, no API reference, no api./developer./docs. subdomain in DNS, and /openapi.json, /graphql, /apis.json and every /.well-known/ path 404 on both the corporate and product hosts.
  evidence:
  - status: 200
    url: https://afyabetter.com/documentation/
  - status: 200
    url: https://afyabetter.com/docs/afya-office/import-data/
  - status: 404
    url: https://dayamedikapratama.com/openapi.json
  - status: 404
    url: https://dayamedikapratama.com/.well-known/api-catalog
  - status: 200
    url: https://dayamedikapratama.com/wp-sitemap-posts-page-1.xml
  reason: no-developer-program
  state: none
created: '2026-09-02'
description: PT Daya Medika Pratama (DMP) is an Indonesian healthcare IT company in Central Jakarta that builds and implements hospital information systems and insurance core systems. It has worked in IT since 2007 — first as a systems integrator building data-acquisition systems for textile production machinery, later as a Microsoft Business Solution Partner in healthcare and education — and today sells AFYA Better HIS (a hospital information system with an openEHR-based clinical data repository, stated as connected to BPJS Kesehatan, Kemenkes/SATUSEHAT, FHIR and Better, and in use at more than 40 Indonesian hospitals), AFYA Insurance (policy and claims management), implementation of the Better digital health platform, and Microsoft Dynamics 365 as hospital back office. It is an openEHR industry partner and a Better (better.care) partner for the Indonesian market, and runs AFYA Better Academy, an openEHR and FHIR training programme for hospital IT staff. Its positioning line is "One Patient
  One Record for Better Health". DMP publishes no public API, developer portal, SDK or machine-readable contract; the standards it names are national platforms its products consume on a hospital's behalf, not APIs it ships.
image: https://dayamedikapratama.com/wp-content/uploads/2024/10/cropped-Colored.png
layout: provider
modified: '2026-09-02'
name: Daya Medika Pratama
nav: Providers
network: true
overview: Daya Medika Pratama is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Information System, Electronic Health Records, and openEHR.
plans:
- name: Daya Medika Pratama Plans Pricing
  plan_count: 0
  slug: daya-medika-pratama-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Daya Medika Pratama Rate Limits
  slug: daya-medika-pratama-rate-limits
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.0
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/daya-medika-pratama/daya-medika-pratama-2026-10-11T103624.png
security:
- kind: domain-security
  name: Daya Medika Pratama Domain Security
  slug: daya-medika-pratama-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: daya-medika-pratama
tags:
- Company
- Healthcare
- Health Information System
- Electronic Health Records
- openEHR
- FHIR
- Hospitals
- Insurance
- Systems Integrator
- Microsoft Dynamics 365
- Indonesia
website: https://dayamedikapratama.com/
---
