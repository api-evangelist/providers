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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/team-wildfire/security/team-wildfire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/team-wildfire-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/team-wildfire/well-known/team-wildfire-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/team-wildfire-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://teamwildfire.com/
- group: operate
  title: ''
  type: Support
  url: https://www.teamwildfire.com/contact-us
created: '2026-07-17'
description: Team Wildfire develops jet engine-enabled fire suppression technology built to prevent catastrophic wildfire losses. Its mobile units, the "Hurricane" and "Storm Cell", apply fire retardant at scale to deny ground to advancing wildfires. The company offers fireground services, evacuation route hardening, asset protection, prescribed fire containment, and military base protection. Team Wildfire is a physical hardware and services company backed by Techstars; it publishes a marketing and services website but no public API, developer portal, SDKs, or developer documentation. This API Evangelist profile was surfaced as a Techstars portfolio lead and enriched with the identity and domain-security signals available for a non-API company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/team-wildfire.png
layout: provider
modified: '2026-07-21'
name: Team Wildfire
nav: Providers
network: true
overview: 'Team Wildfire is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wildfire, Fire Suppression, Hardware, and Public Safety.


  Team Wildfire''s developer surface includes support and 3 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.77
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/team-wildfire/team-wildfire-2026-09-02T162656.png
security:
- kind: domain-security
  name: Team Wildfire Domain Security
  slug: team-wildfire-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: team-wildfire
tags:
- Company
- Wildfire
- Fire Suppression
- Hardware
- Public Safety
- Emergency Response
- Techstars
website: https://teamwildfire.com/
---
