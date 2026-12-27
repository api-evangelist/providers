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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.skysafe.io/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.skysafe.io/
- group: start
  title: ''
  type: Login
  url: https://app.skysafe.io
- group: company
  title: ''
  type: Blog
  url: https://blog.skysafe.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/skysafe
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skysafe.io/privacy-policy
- group: auth
  href: https://artifacts.apis.io/skysafe/security/skysafe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skysafe-domain-security.yml
- group: other
  href: https://artifacts.apis.io/skysafe/privacy/skysafe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/skysafe-privacy-policy.yml
created: '2026-07-17'
description: SkySafe is a San Diego-based drone-detection and airspace-intelligence company (founded 2015, backed by a16z) whose cloud SaaS platform lets airports, critical infrastructure, law enforcement, universities, correctional facilities, and government customers detect, track, analyze, and act on every drone in their airspace in real time. The platform surfaces precise drone location, altitude, velocity, flight status, launch point, and pilot location, receives and analyzes Remote ID, retains historical flight telemetry for forensic "Prosecutor-Ready" reporting, and pushes instant notifications via SMS, Microsoft Teams, Slack, or CommandCentral Aware. SkySafe advertises integration APIs that push detection, forensics, and analytics into third-party command centers and mitigation workflows, but its developer surface (app.skysafe.io, docs.skysafe.io, api.skysafe.io) sits entirely behind customer authentication — there is no public developer portal, API reference, or OpenAPI specification
  to harvest.
image: https://framerusercontent.com/assets/hFauWGviPo27ihfi7neacjU9qkE.png
layout: provider
modified: '2026-10-06'
name: SkySafe
nav: Providers
network: true
overview: 'SkySafe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drone Detection, Counter-UAS, Airspace Intelligence, and Security.


  SkySafe''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 11.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.09
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skysafe/skysafe-2026-09-02T155816.png
security:
- kind: domain-security
  name: SkySafe Domain Security
  slug: skysafe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skysafe
tags:
- Company
- Drone Detection
- Counter-UAS
- Airspace Intelligence
- Security
- Public Safety
- Remote ID
- Signals Intelligence
website: https://www.skysafe.io/
---
