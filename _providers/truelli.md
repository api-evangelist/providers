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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/truelli/security/truelli-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truelli-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://truelli.com
- group: company
  title: ''
  type: Blog
  url: https://truelli.com/blogs/blog
created: '2026-07-17'
description: 'Truelli is a health-technology company (a 500 Global portfolio company) behind a non-invasive menstrual health-screening product: a menstrual pad that also functions as a diagnostic device. A user wears the pad, scans a barcode with the Truelli mobile app, and receives instant screening results across general, hormonal, sexual, and metabolic health — spanning indicators such as anemia and fatigue, fertility and perimenopause, STIs and cancer risk, and diabetes and cardiovascular markers. The company emphasizes UKAS lab accreditation, HIPAA compliance, and clinical-trial validation. Truelli is a consumer product with no public developer API, SDK, or developer portal at this time.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/truelli.png
layout: provider
modified: '2026-07-21'
name: Truelli
nav: Providers
network: true
overview: 'Truelli is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Health Tech, Femtech, and Diagnostics.


  Truelli''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.32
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.3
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
screenshot: https://apis.io/screenshots/truelli/truelli-2026-09-02T164353.png
security:
- kind: domain-security
  name: Truelli Domain Security
  slug: truelli-domain-security
  summary_line: TLSv1.3 · HSTS
slug: truelli
tags:
- Company
- Health
- Health Tech
- Femtech
- Diagnostics
- Medical Devices
- Consumer Health
- Menstrual Health
website: https://truelli.com
---
