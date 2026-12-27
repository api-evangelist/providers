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
  url: https://www.datacor.com/resources?resourceTypes=Blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.datacor.com/resources/rss.xml
- group: company
  title: ''
  type: Website
  url: https://datacor.com
- group: company
  title: ''
  type: Blog
  url: https://www.datacor.com/blog
- group: operate
  title: ''
  type: Support
  url: https://datacorinc.my.site.com/datacorhub/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.datacor.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datacor.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/datacor/security/datacor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datacor-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/datacor/terms/datacor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/datacor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/datacor/privacy/datacor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/datacor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/datacor/eligibility/datacor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/datacor-eligibility.yml
created: '2026-07-17'
description: Datacor is an enterprise software company founded in 1981 and headquartered in Florham Park, New Jersey, that builds industry-specific business management and engineering software for process manufacturers, chemical distributors, and animal-nutrition producers. Its business-automation suite spans ERP, CRM, MES, WMS, formulation management, BLISS LIMS, regulatory and nutrition labeling, and TrackAbout asset tracking, while its engineering line delivers chemical process simulation and flow-modeling tools including CHEMCAD, Fathom, Arrow, Impulse, and xStream. Datacor serves the petrochemical, refinery, energy, feed, and specialty-chemical sectors, and has begun layering AI-driven capabilities across its products. The company is backed by Norwest Venture Partners. Datacor does not currently publish a public developer portal, API reference, or API specifications; this profile captures its verified public identity while the API surface (if any) remains behind its customer support
  portal.
image: https://www.datacor.com/hubfs/2025%20NEW%20Website%20Images/Industry%20Pages/Petrochemical/Petrochemical-5.jpg
layout: provider
modified: '2026-10-06'
name: Datacor
nav: Providers
network: true
overview: 'Datacor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise Software, ERP, Process Manufacturing, and Chemical Distribution.


  Datacor''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.1
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/datacor/datacor-2026-07-25T211309.png
security:
- kind: domain-security
  name: Datacor Domain Security
  slug: datacor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datacor
tags:
- Company
- Enterprise Software
- ERP
- Process Manufacturing
- Chemical Distribution
- Chemical Process Simulation
- Formulation Management
- LIMS
- Animal Nutrition
- Manufacturing
website: https://datacor.com
---
