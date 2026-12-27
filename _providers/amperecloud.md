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
  url: https://www.amperecloud.com/news
- group: auth
  href: https://artifacts.apis.io/amperecloud/security/amperecloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amperecloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.amperecloud.com/
- group: start
  title: ''
  type: Login
  url: https://app.ampere.cloud/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.amperecloud.com/de/prices
- group: operate
  title: ''
  type: Support
  url: https://knowledge.ampere.cloud/de
- group: operate
  title: ''
  type: HelpCenter
  url: https://knowledge.ampere.cloud/de
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amperecloud.com/de/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amperecloud.com/de/imprint
- group: commercial
  href: https://artifacts.apis.io/amperecloud/terms/amperecloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amperecloud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amperecloud/privacy/amperecloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amperecloud-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/amperecloud/data-license/amperecloud-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amperecloud-data-license.yml
created: '2026-07-17'
description: Amperecloud (Amperecloud GmbH) is a German renewable-energy management software company whose cloud platform provides an operating system for monitoring, operating, and commercially managing solar, wind, and other renewable-energy assets at scale. The platform brings asset performance monitoring, maintenance and ticket management, commercial and technical asset management, and virtual power plant (VPP) capabilities into a single system, supported by migration, consulting, and custom-integration services. It is used by more than 300 customers worldwide managing over 8,000 installations and 10+ GWp of capacity. Added to the API Evangelist network as a point-nine portfolio company; no public developer API, OpenAPI, or developer portal is currently published, so this profile captures verified company identity and a domain-security probe pending any future public API surface.
image: https://app.ampere.cloud/assets/favicon-32x32.png
layout: provider
modified: '2026-10-06'
name: Amperecloud
nav: Providers
network: true
overview: 'Amperecloud is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Renewable Energy, Energy, Solar, and Wind.


  Amperecloud''s developer surface includes engineering blog, pricing, support, and 9 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 13.2
      score: 7.2
      weight: 0.15
    base: 16.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.4
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 15.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amperecloud/amperecloud-2026-07-25T200117.png
security:
- kind: domain-security
  name: Amperecloud Domain Security
  slug: amperecloud-domain-security
  summary_line: TLSv1.3 · DMARC
slug: amperecloud
tags:
- Company
- Renewable Energy
- Energy
- Solar
- Wind
- Asset Management
- Virtual Power Plant
- Monitoring
- Cloud Platform
- Germany
website: https://www.amperecloud.com/
---
