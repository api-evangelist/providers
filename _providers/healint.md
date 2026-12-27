---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://healint.com/'', ''status'': 307, ''note'': ''declared website redirects to https://aptardigitalhealth.com/ — a different registrable domain (healint.com -> aptardigitalhealth.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  url: https://healint.com/
- group: company
  title: ''
  type: Blog
  url: https://aptardigitalhealth.com/about-us/news/
- group: operate
  title: ''
  type: Support
  url: https://aptardigitalhealth.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aptardigitalhealth.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aptardigitalhealth.com/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://aptardigitalhealth.com/about-us/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aptardigitalhealth
- group: other
  title: ''
  type: Product
  url: https://migrainebuddy.com/
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/migraine-buddy-track-headache/id975074413
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.healint.migraineapp
- group: auth
  href: https://artifacts.apis.io/healint/security/healint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healint-domain-security.yml
created: '2026-07-17'
description: Healint is a Singapore-headquartered digital health company best known for Migraine Buddy, the world's largest migraine and headache tracking and research platform, used by more than three million people to log attacks, symptoms, triggers, medications, and treatment outcomes. The company applies machine learning, mobile sensor technologies, and analytics to help people manage migraine and other neurological conditions, and to generate real-world evidence for clinicians, researchers, and pharmaceutical partners. Healint and Migraine Buddy are now part of Aptar Digital Health, whose regulated companion apps, patient-support software, and drug-delivery platforms operate across more than 120 countries on HIPAA-compliant infrastructure. Healint does not currently publish a public developer API, SDK, or developer portal; this profile tracks its identity and public web surface in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/healint.png
layout: provider
modified: '2026-07-19'
name: Healint
nav: Providers
network: true
overview: 'Healint is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Migraine, and Neurology.


  Healint''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.49
      facet: regulatory
      mean: 12.1
      score: 8.8
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.13
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/healint/healint-2026-07-25T220833.png
security:
- kind: domain-security
  name: Healint Domain Security
  slug: healint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: healint
tags:
- Company
- Healthcare
- Digital Health
- Migraine
- Neurology
- Mobile App
- Patient Engagement
- Real-World Evidence
- Machine Learning
website: https://healint.com/
---
