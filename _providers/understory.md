---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  url: https://understoryweather.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://understoryweather.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://understoryweather.com/privacy
- group: agent
  href: https://artifacts.apis.io/understory/llms/understory-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/understory-llms.txt
- group: auth
  href: https://artifacts.apis.io/understory/security/understory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/understory-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/understory/terms/understory-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/understory-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/understory/privacy/understory-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/understory-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/understory/eligibility/understory-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/understory-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/understory/data-license/understory-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/understory-data-license.yml
created: '2026-07-17'
description: Understory is an insurtech company headquartered in Madison, Wisconsin (founded 2012) that combines its own network of ground-truth Dot weather sensors with a proprietary weather risk model to underwrite parametric insurance against severe weather, including hail coverage for automotive dealership open lots and agricultural weather risk. Its UnderstoryOS platform covers broker management, pricing and quoting, and automated weather-triggered claims. Understory publishes no public API or developer portal; the platform is offered to insurance partners rather than as a self-service developer product.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/understory.png
layout: provider
modified: '2026-07-21'
name: Understory
nav: Providers
network: true
overview: Understory is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate, Insurance, Insurtech, and Weather.
random_paper: 39
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 16.6
      score: 7.7
      weight: 0.15
    base: 11.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.17
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/understory/understory-2026-09-02T164848.png
security:
- kind: domain-security
  name: Understory Domain Security
  slug: understory-domain-security
  summary_line: TLSv1.3 · DMARC
slug: understory
tags:
- Company
- Climate
- Insurance
- Insurtech
- Weather
- Parametric Insurance
- Sensors
website: https://understoryweather.com/
---
