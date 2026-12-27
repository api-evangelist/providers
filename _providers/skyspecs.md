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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/skyspecs/security/skyspecs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skyspecs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skyspecs.com/
- group: company
  title: ''
  type: Blog
  url: https://skyspecs.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.skyspecs.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skyspecs.com/privacy-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://security.skyspecs.com/
- group: auth
  title: ''
  type: Compliance
  url: https://security.skyspecs.com/
- group: auth
  href: https://artifacts.apis.io/skyspecs/security/skyspecs-trust-center.yml
  title: Trust Center (artifact)
  type: TrustCenter
  url: security/skyspecs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/skyspecs/security/skyspecs-domain-security.yml
  title: Domain Security
  type: DomainSecurity
  url: security/skyspecs-domain-security.yml
- group: other
  href: https://artifacts.apis.io/skyspecs/privacy/skyspecs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/skyspecs-privacy-policy.yml
created: '2026-07-17'
description: SkySpecs is a renewable energy asset management company based in Ann Arbor, Michigan that combines autonomous drone inspections, condition-monitoring hardware, and its cloud-based Horizon software platform to help wind and solar operators manage the health and performance of their assets. Horizon consolidates blade inspection imagery, drivetrain and sensor data, SCADA-based performance analytics, repair-vendor coordination, and financial reporting into one hub, with third-party data ingestion and custom integrations for fleet owners. The company reports assets under contract across six countries and is backed by Goldman Sachs Asset Management. SkySpecs exposes no public developer API, SDK, or self-serve developer portal today; integrations are arranged directly with the Horizon team.
image: https://skyspecs.com/wp-content/uploads/2021/10/SkySpecs_logo_icon.svg
layout: provider
modified: '2026-07-21'
name: SkySpecs
nav: Providers
network: true
overview: 'SkySpecs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Renewable Energy, Wind Energy, Solar Energy, and Asset Management.


  SkySpecs'' developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 13.2
      score: 8.9
      weight: 0.15
    base: 12.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.4
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skyspecs/skyspecs-2026-09-02T155823.png
security:
- kind: domain-security
  name: SkySpecs Domain Security
  slug: skyspecs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SkySpecs Trust Center
  slug: skyspecs-trust-center
  summary_line: ISO 27001, GDPR
slug: skyspecs
tags:
- Company
- Renewable Energy
- Wind Energy
- Solar Energy
- Asset Management
- Condition Monitoring
- Drone Inspection
- Analytics
- Energy
website: https://skyspecs.com/
---
