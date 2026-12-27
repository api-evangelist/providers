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
  href: https://artifacts.apis.io/atlas5d/security/atlas5d-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlas5d-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atlas5d.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/atlas5d
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atlas5d.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atlas5d.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/atlas5d/terms/atlas5d-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atlas5d-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atlas5d/privacy/atlas5d-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atlas5d-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atlas5d/eligibility/atlas5d-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atlas5d-eligibility.yml
created: '2026-07-17'
description: Atlas5D is a healthcare technology company that develops an Ambient Measurement System (AMS) for assessing health and wellness through motion in any environment. Its passive, privacy-preserving sensor platform recognizes specific individuals, characterizes and quantifies their movement, and interprets daily routines to predict trends and assess risk of adverse events such as falls, without wearables, without transmitting video, and without storing images. Atlas5D serves individuals monitoring aging loved ones, assisted-living and other institutional care settings, and healthcare and clinical-trial teams that need clinical-grade, real-world evidence of patient movement wherever people live. Backed by Techstars.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/atlas5d.png
layout: provider
modified: '2026-07-18'
name: Atlas5D
nav: Providers
network: true
overview: Atlas5D is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Tech, Remote Patient Monitoring, and Ambient Computing.
random_paper: 6
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 10.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.2
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atlas5d/atlas5d-2026-07-25T201543.png
security:
- kind: domain-security
  name: Atlas5D Domain Security
  slug: atlas5d-domain-security
  summary_line: TLSv1.3
slug: atlas5d
tags:
- Company
- Healthcare
- Health Tech
- Remote Patient Monitoring
- Ambient Computing
- Sensors
- Aging in Place
- Clinical Trials
- Digital Health
website: https://atlas5d.com/
---
