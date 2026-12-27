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
  type: Blog
  url: https://www.seevividly.com/blog
- group: auth
  href: https://artifacts.apis.io/vivid-vision/security/vivid-vision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vivid-vision-domain-security.yml
- group: design
  href: https://artifacts.apis.io/vivid-vision/conformance/vivid-vision-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vivid-vision-conformance.yml
- group: auth
  href: https://artifacts.apis.io/vivid-vision/conformance/vivid-vision-conformance.yml
  title: ''
  type: Compliance
  url: conformance/vivid-vision-conformance.yml
- group: company
  title: ''
  type: Website
  url: https://www.seevividly.com/
created: '2026-07-17'
description: Vivid Vision is a digital vision care company that builds VR- and software-based tools for diagnosing and treating binocular vision disorders. Its products include a vision training system for amblyopia (lazy eye), strabismus, and convergence insufficiency; Vivid Vision Perimetry (VVP), a VR-based visual field test used as an endpoint in ophthalmology clinical trials for geographic atrophy, AMD, and glaucoma; and EYEBAB VT therapeutic exercises for clinical settings. Founded in 2014, the platform has been used by more than 100,000 patients across 50+ countries through eye-care practices and clinics. Vivid Vision is backed by Uncork Capital. The company is a patient- and clinician-facing vision-care provider and does not publish a public developer API, SDK, or webhook surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vivid-vision.png
layout: provider
modified: '2026-10-06'
name: Vivid Vision
nav: Providers
network: true
overview: 'Vivid Vision is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Vision Care, Health, Virtual Reality, and Ophthalmology.


  Vivid Vision''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 8.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.32
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vivid-vision/vivid-vision-2026-09-02T170135.png
security:
- kind: domain-security
  name: Vivid Vision Domain Security
  slug: vivid-vision-domain-security
  summary_line: TLSv1.2 · DMARC
slug: vivid-vision
tags:
- Company
- Vision Care
- Health
- Virtual Reality
- Ophthalmology
- Vision Therapy
- Clinical Trials
- Medical Technology
website: https://www.seevividly.com/
---
