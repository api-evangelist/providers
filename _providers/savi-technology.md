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
  href: https://artifacts.apis.io/savi-technology/security/savi-technology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/savi-technology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.savi.com
- group: operate
  title: ''
  type: Support
  url: https://www.savi.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.savi.com/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.savi.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/savi-technology/terms/savi-technology-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/savi-technology-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/savi-technology/eligibility/savi-technology-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/savi-technology-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/savi-technology/data-license/savi-technology-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/savi-technology-data-license.yml
created: '2026-07-17'
description: Savi Technology provides Internet of Things (IoT) and active RFID (aRFID) solutions for real-time supply chain visibility, asset tracking, and cargo security. Combining active RFID tags, environmental condition sensors, and machine intelligence, Savi delivers location, condition, and estimated-time- of-arrival data for cargo and high-value assets across government, military (including U.S. Department of Defense in-transit visibility), and commercial supply chains. The company is headquartered in Wilmington, North Carolina. As of this enrichment pass, Savi Technology exposes no public developer portal, OpenAPI/Swagger definition, SDKs, or documented web API; its only authenticated surface is the aRFID-VI customer catalog (savirfidcatalog.net).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/savi-technology.png
layout: provider
modified: '2026-07-21'
name: Savi Technology
nav: Providers
network: true
overview: 'Savi Technology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Supply Chain, Logistics, IoT, and RFID.


  Savi Technology''s developer surface includes support and 7 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.62
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/savi-technology/savi-technology-2026-09-02T154450.png
security:
- kind: domain-security
  name: Savi Technology Domain Security
  slug: savi-technology-domain-security
  summary_line: TLSv1.3
slug: savi-technology
tags:
- Company
- Supply Chain
- Logistics
- IoT
- RFID
- Asset Tracking
- Sensors
- Visibility
website: https://www.savi.com
---
