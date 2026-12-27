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
- group: auth
  href: https://artifacts.apis.io/haas-alert/security/haas-alert-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/haas-alert-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://haasalert.com/trust-center
- group: auth
  href: https://artifacts.apis.io/haas-alert/security/haas-alert-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/haas-alert-domain-security.yml
- group: build
  title: ''
  type: Integrations
  url: https://haasalert.com/integrations
- group: operate
  title: ''
  type: Support
  url: https://support.haasalert.com/help
- group: commercial
  title: ''
  type: Pricing
  url: https://haasalert.com/pricing-public-safety
- group: start
  title: ''
  type: Login
  url: https://safetycloud.haasalert.com
- group: company
  title: ''
  type: Blog
  url: https://haasalert.com/news
- group: company
  title: ''
  type: Website
  url: https://haasalert.com/
- group: other
  href: https://artifacts.apis.io/haas-alert/compliance/haas-alert-compliance.yml
  title: ''
  type: Attestations
  url: compliance/haas-alert-compliance.yml
created: '2026-07-17'
description: HAAS Alert operates Safety Cloud, a connected-vehicle safety platform that delivers real-time digital alerts to nearby motorists about active emergency responses, roadside hazards, work zones, stopped vehicles, and slow-moving equipment. Using vehicle-to-everything (V2X) and cellular messaging, Safety Cloud gives drivers up to roughly 30 seconds of advance warning to help reduce collisions with first responders, tow operators, and roadway workers. HAAS Alert integrates with telematics platforms, fleet manufacturers, OEM vehicles, in-car navigation (including Waze), and roadway infrastructure to form a large connected-vehicle alerting ecosystem. The company is a Techstars portfolio company. This profile was enriched from HAAS Alert's public web surface; no public developer API, OpenAPI specification, or SDKs were found at the time of enrichment.
image: https://cdn.prod.website-files.com/65ba9670d732a9fcbfe647cf/65c816a67168deba63445df5_haas-favicon.png
layout: provider
modified: '2026-07-19'
name: HAAS Alert
nav: Providers
network: true
overview: 'HAAS Alert is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Connected Vehicles, Road Safety, Emergency Response, and Fleet Telematics.


  HAAS Alert''s developer surface includes support, pricing, engineering blog, and 7 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 14.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.12
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/haas-alert/haas-alert-2026-07-25T220503.png
security:
- kind: domain-security
  name: HAAS Alert Domain Security
  slug: haas-alert-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: HAAS Alert Trust Center
  slug: haas-alert-trust-center
  summary_line: SOC 2 Type 1, SOC 2 Type 2, SOC 3, ISO/IEC 27001, ISO 9001, GDPR, TX-RAMP, Cyber Essentials
slug: haas-alert
tags:
- Company
- Connected Vehicles
- Road Safety
- Emergency Response
- Fleet Telematics
- V2X
- Automotive
- Public Safety
- Telematics
website: https://haasalert.com/
---
