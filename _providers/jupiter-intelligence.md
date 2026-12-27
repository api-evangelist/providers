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
api_count: 1
apis:
- description: Enterprise API for Jupiter's ClimateScore Global platform, delivering physical and extreme-weather climate risk metrics across perils, scenarios, and time horizons. Access is gated behind a commercial
  name: Jupiter ClimateScore Global Enterprise API
  slug: jupiter-climatescore-global-enterprise-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/jupiter-intelligence/security/jupiter-intelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jupiter-intelligence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jupiterintel.com/
- group: company
  title: ''
  type: Blog
  url: https://www.jupiterintel.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.jupiterintel.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.jupiterintel.com/request-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jupiterintel.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jupiterintel.com/legal/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.jupiterintel.com/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.jupiterintel.com/security
- group: commercial
  href: https://artifacts.apis.io/jupiter-intelligence/terms/jupiter-intelligence-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jupiter-intelligence-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jupiter-intelligence/privacy/jupiter-intelligence-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jupiter-intelligence-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jupiter-intelligence/compliance/jupiter-intelligence-compliance.yml
  title: ''
  type: Attestations
  url: compliance/jupiter-intelligence-compliance.yml
created: '2026-07-17'
description: Jupiter Intelligence is a climate risk analytics company founded in 2017 and headquartered in San Mateo, California. Built by climate scientists, Jupiter delivers decision-grade physical and extreme-weather risk intelligence to banks, insurers, asset managers, corporates, and public-sector institutions. Its flagship platform, ClimateScore Global, translates physical climate exposure across multiple perils, scenarios, and time horizons out to 2100 into finance-linked, audit-ready metrics that support underwriting, capital planning, portfolio management, and regulatory disclosure. Products include ClimateScore Global, RiskSignal, Adaptation Hub, Entity Modeling, MetricEngine, Compliance Hub, and the MRM Accelerator. Jupiter is delivered as a SaaS application, an enterprise API, and tailored analytics support. It is SOC 2 Type 2 certified and backed by investors including DCVC.
image: https://cdn.prod.website-files.com/63727ffa52be207cf8bb4aca/6998e43ae27a68771ca6b74c_Open%20Graph%20Jupiter%20Logo.png
layout: provider
modified: '2026-07-19'
name: Jupiter Intelligence
nav: Providers
network: true
overview: 'Jupiter Intelligence is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate Risk, Physical Risk Analytics, Climate Data, and Weather Risk.


  Jupiter Intelligence''s developer surface includes engineering blog, support, signup flow, and 9 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 18.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.53
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jupiter-intelligence/jupiter-intelligence-2026-07-25T223332.png
security:
- kind: domain-security
  name: Jupiter Intelligence Domain Security
  slug: jupiter-intelligence-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Jupiter Intelligence Trust Center
  slug: jupiter-intelligence-trust-center
  summary_line: SOC 2 Type 2
slug: jupiter-intelligence
tags:
- Company
- Climate Risk
- Physical Risk Analytics
- Climate Data
- Weather Risk
- Financial Risk
- ESG
- Analytics
- Climate
website: https://www.jupiterintel.com/
---
