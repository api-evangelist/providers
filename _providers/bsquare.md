---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://bsquare.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.kontron.com/en/products-solutions/windows-iot-licensing — a different registrable domain (bsquare.com -> kontron.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: company
  title: ''
  type: Blog
  url: https://www.kontron.com/en/products-solutions/windows-iot-licensing/news
- group: auth
  href: https://artifacts.apis.io/bsquare/security/bsquare-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bsquare-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.bsquare.com/vulnerability-reporting
- group: auth
  href: https://artifacts.apis.io/bsquare/security/bsquare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bsquare-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bsquare/well-known/bsquare-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bsquare-security.txt
- group: agent
  href: https://artifacts.apis.io/bsquare/well-known/bsquare-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bsquare-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://bsquare.com
created: '2026-07-17'
description: Bsquare is an IoT and edge-software company known for Windows IoT device licensing, OS consulting (Windows, Linux, Android), device management, and its DataV IoT analytics and SquareOne data platform. Bsquare was acquired by Kontron; the bsquare.com domain now 301-redirects to www.kontron-americas.com, and the Bsquare brand operates as part of Kontron's connected-device software portfolio serving healthcare, avionics, energy, manufacturing, logistics, transportation, and hospitality. No independent public developer API or documentation surface is currently published; this profile carries the honest enrichment of the domain's live security and DNS posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bsquare.png
layout: provider
modified: '2026-10-06'
name: Bsquare
nav: Providers
network: true
overview: 'Bsquare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IoT, Edge Computing, Device Management, and Windows IoT.


  Bsquare''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.18
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bsquare/bsquare-2026-07-25T204012.png
security:
- kind: domain-security
  name: Bsquare Domain Security
  slug: bsquare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bsquare Vulnerability Disclosure
  slug: bsquare-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bsquare
tags:
- Company
- IoT
- Edge Computing
- Device Management
- Windows IoT
- IoT Analytics
- Kontron
website: https://bsquare.com
---
