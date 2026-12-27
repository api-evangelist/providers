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
  href: https://artifacts.apis.io/swell-energy/security/swell-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swell-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.swellenergy.com
- group: company
  title: ''
  type: Blog
  url: https://www.swellenergy.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.swellenergy.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.swellenergy.com/faq
- group: start
  title: ''
  type: Login
  url: https://compass.swellenergy.com/
- group: company
  title: ''
  type: Partners
  url: https://www.swellenergy.com/partners
created: '2026-07-17'
description: Swell Energy is a residential clean-energy company that designs, finances, installs, and operates home solar, battery storage, and virtual power plant (VPP) systems for homeowners, businesses, and utilities. Its Swell Compass platform connects to home energy devices to monitor, report, and optimize energy use, and coordinates aggregated distributed batteries into grid services (GridRevenue programs) in partnership with utilities. Backed by SoftBank Vision Fund, the company operates a consumer web and mobile experience (Compass) rather than a public developer API; no developer portal, OpenAPI, SDKs, or documented public API surface was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/swell-energy.png
layout: provider
modified: '2026-07-21'
name: Swell Energy
nav: Providers
network: true
overview: 'Swell Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontier Tech, Energy, Solar, and Battery Storage.


  Swell Energy''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 13.2
      score: 4.3
      weight: 0.15
    base: 10.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.71
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/swell-energy/swell-energy-2026-09-02T161347.png
security:
- kind: domain-security
  name: Swell Energy Domain Security
  slug: swell-energy-domain-security
  summary_line: DMARC
slug: swell-energy
tags:
- Company
- Frontier Tech
- Energy
- Solar
- Battery Storage
- Virtual Power Plant
- Clean Energy
- Home Energy
website: https://www.swellenergy.com
---
