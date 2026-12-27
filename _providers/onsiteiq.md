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
  href: https://artifacts.apis.io/onsiteiq/security/onsiteiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onsiteiq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onsiteiq.com
- group: other
  title: ''
  type: Product
  url: https://onsiteiq.com/product
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onsiteiq.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onsiteiq.com/privacy
- group: start
  title: ''
  type: Login
  url: https://onsiteiq.com/login
- group: commercial
  href: https://artifacts.apis.io/onsiteiq/terms/onsiteiq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/onsiteiq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/onsiteiq/privacy/onsiteiq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/onsiteiq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/onsiteiq/eligibility/onsiteiq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/onsiteiq-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/onsiteiq/data-license/onsiteiq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/onsiteiq-data-license.yml
created: '2026-07-17'
description: OnsiteIQ is a construction intelligence platform for real estate owners and developers that combines regular on-site 360-degree reality capture with AI-powered computer vision to monitor construction progress across trades and asset classes. The platform documents projects visually week over week, turns the imagery into searchable, measurable records, and surfaces analytics and actionable insights that teams use to verify progress, support payment applications, and make business-critical decisions on projects anywhere in the world. OnsiteIQ is a private company headquartered in New York City and backed by Anthemis and Bullpen Capital. As surfaced through the API Evangelist network, OnsiteIQ publishes a marketing and product website but does not expose a public developer API, documentation portal, or machine-readable API surface at this time; this profile records that honest state alongside the company's identity and public web properties.
image: https://onsiteiq.com/wp-content/uploads/2023/02/oiq-opengraph2.png
layout: provider
modified: '2026-07-20'
name: OnsiteIQ
nav: Providers
network: true
overview: OnsiteIQ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Construction Technology, Reality Capture, and 360 Imaging.
random_paper: 36
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.82
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/onsiteiq/onsiteiq-2026-08-07T190417.png
security:
- kind: domain-security
  name: OnsiteIQ Domain Security
  slug: onsiteiq-domain-security
  summary_line: TLSv1.3 · DMARC
slug: onsiteiq
tags:
- Company
- Construction
- Construction Technology
- Reality Capture
- 360 Imaging
- Computer Vision
- Artificial Intelligence
- Real Estate
- Project Management
- Construction Monitoring
website: https://onsiteiq.com
---
