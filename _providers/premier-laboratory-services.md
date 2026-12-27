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
  href: https://artifacts.apis.io/premier-laboratory-services/security/premier-laboratory-services-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/premier-laboratory-services-domain-security.yml
- group: company
  title: Website
  type: Website
  url: https://yourpremierlab.com
- group: start
  title: Patient Portal
  type: Portal
  url: https://premierv2.safemedicaldata.com
created: '2026-07-17'
description: Premier Laboratory Services is a locally-owned clinical diagnostics laboratory based in Scott, Louisiana, providing testing services to healthcare facilities and providers. Its menu includes LCMS-MS drug testing, PCR testing (respiratory, UTI, STD, women's health, and wound), and blood/clinical chemistry testing, with more than 200 tests available and an advertised 24-hour average turnaround. The company emphasizes local representatives and personalized service, and offers a patient results portal. It is surfaced in the API Evangelist network as a portfolio company of Canaan Partners. As of this profile the company publishes no public developer program, API, or documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/premier-laboratory-services.png
layout: provider
modified: '2026-07-20'
name: Premier Laboratory Services
nav: Providers
network: true
overview: 'Premier Laboratory Services is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clinical Laboratory, Diagnostics, Healthcare, and Medical Testing.


  Premier Laboratory Services'' developer surface includes developer portal and 2 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 6.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.14
  coverage:
    artifact_dirs: 3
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
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/premier-laboratory-services/premier-laboratory-services-2026-09-02T151929.png
security:
- kind: domain-security
  name: Premier Laboratory Services Domain Security
  slug: premier-laboratory-services-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: premier-laboratory-services
tags:
- Company
- Clinical Laboratory
- Diagnostics
- Healthcare
- Medical Testing
- Louisiana
website: https://yourpremierlab.com
---
