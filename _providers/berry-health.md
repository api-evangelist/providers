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
  href: https://artifacts.apis.io/berry-health/security/berry-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/berry-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ourberry.com/
- group: other
  title: ''
  type: Application
  url: https://app.ourberry.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/berry-health
- group: company
  title: ''
  type: Twitter
  url: https://x.com/theberryhealth
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/theberryhealth/
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/berry-health
- group: agent
  href: https://artifacts.apis.io/berry-health/llms/berry-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/berry-health-llms.txt
created: '2026-07-17'
description: Berry Health is a consumer digital-health company founded in 2023 by British-Ghanaian physician Dr. Fredua Akosa, headquartered in Accra, Ghana, that delivers online medical consultations, prescriptions and nationwide medication delivery for stigmatized and underserved conditions — sexual health, mental health and therapy, dermatology and skincare, and hair loss. Patients consult licensed doctors and clinical psychologists remotely, receive a personalized treatment regimen, and have medication delivered discreetly to their door. The company is licensed by Ghana's Health Facility Regulatory Agency and the Data Protection Commission. In June 2023 it raised a $1.6M pre-seed round co-led by Lightspeed Venture Partners — Lightspeed's first investment in Africa — and General Catalyst, with angels including Reddit COO Jen Wong, Thirty Madison co-founders Demetri Karagas and Steven Gutentag, and former US Surgeon General Regina Benjamin. Berry Health is a direct-to-consumer telehealth
  service; as of this enrichment pass it publishes no public API, developer portal, or SDK, and its consumer web properties (ourberry.com, app.ourberry.com, ourberry.io) are offline or parked.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/berry-health.png
layout: provider
modified: '2026-07-20'
name: Berry Health
nav: Providers
network: true
overview: Berry Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Telehealth, and Consumer Health.
random_paper: 23
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.73
  coverage:
    artifact_dirs: 5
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
    - ghana
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/berry-health/berry-health-2026-10-11T182808.png
security:
- kind: domain-security
  name: Berry Health Domain Security
  slug: berry-health-domain-security
  summary_line: TLSv1.3
slug: berry-health
tags:
- Company
- Healthcare
- Digital Health
- Telehealth
- Consumer Health
- Mental Health
- Dermatology
- Pharmacy Delivery
- Africa
- Ghana
- General Catalyst
- Lightspeed Venture Partners
website: https://ourberry.com/
---
