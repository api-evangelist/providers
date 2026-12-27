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
  type: Website
  url: https://humatics.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/humatics-stock
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Humatics
- group: company
  title: ''
  type: Careers
  url: https://humatics.breezy.hr/
- group: operate
  title: ''
  type: Contact
  url: https://humatics.com/contact/
- group: company
  title: ''
  type: About
  url: https://humatics.com/about/
- group: other
  title: MILO — automation and robotics positioning
  type: Product
  url: https://humatics.com/milo/
- group: other
  title: Mobility — rail and transit positioning
  type: Product
  url: https://humatics.com/mobility/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://humatics.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://humatics.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/humatics-corporation/
- group: agent
  href: https://artifacts.apis.io/humatics/llms/humatics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/humatics-llms.txt
- group: auth
  href: https://artifacts.apis.io/humatics/security/humatics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humatics-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/humatics/terms/humatics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/humatics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/humatics/privacy/humatics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/humatics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/humatics/eligibility/humatics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/humatics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/humatics/data-license/humatics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/humatics-data-license.yml
created: '2026-08-04'
description: 'Humatics Corporation is a Waltham, Massachusetts microlocation company founded in 2015 by MIT professor David Mindell and led by CEO James Kinsey. It builds radio-frequency positioning systems — ultra-wideband beacons, RF-pulse ranging, radar and inertial sensors fused in software — that locate people, vehicles and robots at centimeter- to millimeter-scale precision. Two product lines are on sale today: MILO, a sub-millimeter positioning system for industrial automation and in-motion robotics, advertised as compatible with Yaskawa, Mitsubishi Electric, FANUC, Universal Robots and KUKA; and Mobility, a rail and transit portfolio covering the FOCUS track-geometry monitoring kit and the Humatics Rail Navigation System (HRNS), used on New York City MTA subway signalling projects. Humatics publishes no developer portal, no API documentation and no machine-readable description of any product API. Two rounds of probing humatics.com returned HTTP 404 for every /.well-known/ path, /llms.txt,
  /openapi.json, /openapi.yaml, /swagger.json, /api-docs and /graphql; *.humatics.com is a DNS wildcard onto one retired address, so api., docs., developer., portal. and status. resolve but time out on connect. The only machine-readable HTTP interface on any Humatics host is the WordPress REST API of the marketing site itself at humatics.com/wp-json/ — 375 routes across 19 stock core and commercial-plugin namespaces, exposing pages and posts rather than positioning, and so recorded as evidence rather than catalogued as a Humatics API. The GitHub organization github.com/Humatics is real and public, but 31 of its 33 repositories are forks of third-party embedded and robotics open source (Fast-RTPS, Fast-CDR, FreeRTOS, Orange Pi BSP, Yocto meta-layers, EIPScanner, donkeycar); the two non-forks are internal tools. There is no first-party SDK, client library or specification, and no package named humatics exists on npm or PyPI. Marketing material for the earlier KinetIQ OS / Spatial Intelligence
  Platform referenced an "extensible API", but no public interface for it was ever documented, and the news host that carried those announcements (now.humatics.com) no longer answers.'
image: https://humatics.com/wp-content/uploads/2025/04/humatics.png
layout: provider
modified: '2026-08-04'
name: Humatics
nav: Providers
network: true
overview: Humatics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Positioning, Microlocation, Ultra-Wideband, and Sensors.
random_paper: 22
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.74
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 10.7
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
screenshot: https://apis.io/screenshots/humatics/humatics-2026-08-07T170400.png
security:
- kind: domain-security
  name: Humatics Domain Security
  slug: humatics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: humatics
tags:
- Company
- Positioning
- Microlocation
- Ultra-Wideband
- Sensors
- Navigation
- Robotics
- Industrial Automation
- Rail
- Transit
- Manufacturing
- Hardware
website: https://humatics.com/
---
