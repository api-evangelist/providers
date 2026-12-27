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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/eucalyptus/security/eucalyptus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eucalyptus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eucalyptus.health/
- group: company
  title: ''
  type: Blog
  url: https://www.eucalyptus.health/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eucalyptus.health/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.eucalyptus.health/contact-us
- group: company
  title: ''
  type: Careers
  url: https://www.eucalyptus.health/careers
- group: other
  title: ''
  type: Research
  url: https://www.eucalyptus.health/research
- group: auth
  href: https://artifacts.apis.io/eucalyptus/security/eucalyptus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eucalyptus-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.eucalyptus.health/vulnerability-disclosure
- group: other
  href: https://artifacts.apis.io/eucalyptus/privacy/eucalyptus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eucalyptus-privacy-policy.yml
created: '2026-07-17'
description: 'Eucalyptus (eucalyptus.health) is a global digital healthcare company founded in 2019 and headquartered in Sydney, Australia, that builds and operates patient-first telehealth clinics. It runs four consumer digital-health brands — Juniper (women''s weight management and menopause), Pilot (men''s health, hair loss, sexual health and weight), Software (clinical-grade skincare and dermatology) and Kin (reproductive, fertility and postpartum care) — across Australia, the United Kingdom, Germany, Japan and Canada, pairing licensed practitioners with technology and connected-care tooling. Eucalyptus was acquired by Hims & Hers Health in June 2026. This profile is a consumer-facing healthtech company: it publishes no public developer API, developer portal, or OpenAPI at this time, so enrichment is limited to verified corporate identity, published website properties, a responsible-disclosure program, and probed domain-security posture.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eucalyptus.png
layout: provider
modified: '2026-07-19'
name: Eucalyptus
nav: Providers
network: true
overview: 'Eucalyptus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Telehealth, Digital Health, and Weight Management.


  Eucalyptus'' developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.11
      facet: regulatory
      mean: 12.1
      score: 12.8
      weight: 0.15
    base: 10.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.12
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eucalyptus/eucalyptus-2026-07-25T213704.png
security:
- kind: domain-security
  name: Eucalyptus Domain Security
  slug: eucalyptus-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Eucalyptus Vulnerability Disclosure
  slug: eucalyptus-vulnerability-disclosure
  summary_line: contact published
slug: eucalyptus
tags:
- Company
- Health Tech
- Telehealth
- Digital Health
- Weight Management
- Women's Health
- Men's Health
- Dermatology
- Reproductive Health
- Australia
website: https://www.eucalyptus.health/
---
