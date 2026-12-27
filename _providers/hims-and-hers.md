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
- group: company
  title: ''
  type: Blog
  url: https://www.hims.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.hims.com/blog/feed
- group: auth
  href: https://artifacts.apis.io/hims-and-hers/security/hims-and-hers-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hims-and-hers-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hims-and-hers/security/hims-and-hers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hims-and-hers-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hims.com/
- group: other
  title: ''
  type: ForHers
  url: https://www.forhers.com/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.hims.com/
- group: company
  title: ''
  type: Press
  url: https://investors.hims.com/news-events/press-releases
- group: company
  title: ''
  type: Careers
  url: https://www.hims.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hims.com/privacy
- group: commercial
  title: ''
  type: Terms
  url: https://www.hims.com/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hims-inc/
created: '2026-05-23'
description: 'Hims & Hers Health, Inc. (NYSE: HIMS) is a direct-to-consumer telehealth platform headquartered in San Francisco that connects consumers with licensed providers and ships personalized treatments across men''s and women''s health categories. Hims serves men with offerings spanning sexual health, hair loss, mental health, dermatology, and weight loss; Hers serves women with birth control, hair, skin, mental health, and weight management; both brands include compounded GLP-1 weight-loss programs. International expansion has been driven by the acquisitions of ZAVA (Europe, 2025) and Eucalyptus Health (Australia, 2026). Hims & Hers is primarily a consumer D2C product; no public developer API has been identified, and B2B and partner integrations are gated. This entry catalogs the company surface for the API Evangelist index.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hims-and-hers.png
layout: provider
modified: '2026-10-06'
name: Hims & Hers Health
nav: Providers
network: true
overview: 'Hims & Hers Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Telehealth, Direct to Consumer, GLP-1, Weight Loss, and Mental Health.


  Hims & Hers Health''s developer surface includes engineering blog, terms of service, and 10 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 12.1
      score: 12.5
      weight: 0.15
    base: 6.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.94
  coverage:
    artifact_dirs: 5
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hims & Hers Health Domain Security
  slug: hims-and-hers-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hims & Hers Health Vulnerability Disclosure
  slug: hims-and-hers-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hims-and-hers
tags:
- Telehealth
- Direct to Consumer
- GLP-1
- Weight Loss
- Mental Health
- Sexual Health
- Dermatology
- Hair Loss
- Women's Health
- Men's Health
- Publicly Traded
website: https://www.hims.com/
---
