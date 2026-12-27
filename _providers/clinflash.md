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
  url: https://www.clinflash.com
- group: start
  title: ''
  type: Login
  url: https://cloud.clinflash.com/
- group: operate
  title: ''
  type: Support
  url: https://www.clinflash.com/contact.html
- group: company
  title: ''
  type: Blog
  url: https://www.clinflash.com/news.html
- group: auth
  href: https://artifacts.apis.io/clinflash/security/clinflash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clinflash-domain-security.yml
created: '2026-07-17'
description: Clinflash (易迪希医药科技 / Clinflash Healthcare Technology) is a Chinese clinical-research technology company founded in 2014 that provides a cloud-based clinical trial information platform for pharmaceutical sponsors, CROs, and research sites. Its self-developed suite spans more than ten systems, including Clinflash EDC (electronic data capture), IRT/IWRS (randomization and trial supply management), eCOA/ePRO (electronic clinical outcome and patient-reported outcomes), Safety/PV (pharmacovigilance and drug-safety alerting), CTMS (clinical trial management), eTMF (electronic trial master file), eCTD, eConsent, eSign, Coder (medical coding), and ePAY (subject payment). Clinflash has supported thousands of clinical trial projects for over a thousand pharmaceutical, generic, medical-device, and IVD organizations, including pivotal Phase III and international multi-center studies. The platform is delivered as a login-gated SaaS at cloud.clinflash.com and, as of this profile, publishes
  no public developer/API program, OpenAPI, SDKs, or GitHub organization.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clinflash.png
layout: provider
modified: '2026-07-18'
name: Clinflash
nav: Providers
network: true
overview: 'Clinflash is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clinical Trials, Clinical Research, Healthcare, and Life Sciences.


  Clinflash''s developer surface includes support, engineering blog, and 3 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 12.1
      score: 2.2
      weight: 0.15
    base: 7.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.18
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clinflash/clinflash-2026-07-25T205634.png
security:
- kind: domain-security
  name: Clinflash Domain Security
  slug: clinflash-domain-security
  summary_line: DNSSEC
slug: clinflash
tags:
- Company
- Clinical Trials
- Clinical Research
- Healthcare
- Life Sciences
- EDC
- Pharmacovigilance
- Software-as-a-Service
- Pharmaceuticals
website: https://www.clinflash.com
---
