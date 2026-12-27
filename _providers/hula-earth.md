---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- group: commercial
  title: ''
  type: Pricing
  url: https://hula.earth/plans
- group: commercial
  href: https://artifacts.apis.io/hula-earth/plans/hula-earth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hula-earth-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/hula-earth/security/hula-earth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hula-earth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hula.earth
- group: operate
  title: ''
  type: Support
  url: https://hula.earth/contact
- group: company
  title: ''
  type: Blog
  url: https://hula.earth/resources#articles
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hula.earth/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hula.earth/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hulaearth
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hulaearth
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@hula_earth
- group: commercial
  href: https://artifacts.apis.io/hula-earth/terms/hula-earth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hula-earth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hula-earth/privacy/hula-earth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hula-earth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hula-earth/eligibility/hula-earth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hula-earth-eligibility.yml
created: '2026-07-17'
description: Hula Earth is a Munich-based environmental technology company providing real-time biodiversity monitoring. It combines solar-powered, maintenance-free Hula BioT IoT sensors with AI-powered species detection, satellite-based Earth Observation, and the Hula Platform dashboard so organizations can monitor, manage, and report on biodiversity at landscape scale. Hula Earth serves renewables (solar and wind), agriculture, nature conservation, and urban development, turning environmental uncertainty into operational confidence and compliance-ready reporting.
image: https://hula.earth/og_image.png
layout: provider
modified: '2026-07-19'
name: Hula Earth
nav: Providers
network: true
overview: 'Hula Earth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biodiversity, Environmental Monitoring, IoT, and Satellite Imagery.


  Hula Earth''s developer surface includes pricing, support, engineering blog, YouTube channel, and 10 more developer resources.'
plans:
- name: Hula Earth Plans Pricing
  plan_count: 2
  slug: hula-earth-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 17.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.57
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 16.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hula-earth/hula-earth-2026-07-25T221634.png
security:
- kind: domain-security
  name: Hula Earth Domain Security
  slug: hula-earth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hula-earth
tags:
- Company
- Biodiversity
- Environmental Monitoring
- IoT
- Satellite Imagery
- Artificial Intelligence
- Sustainability
- Conservation
- Earth Observation
- ESG
website: https://hula.earth
---
