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
- group: company
  title: ''
  type: Blog
  url: https://www.sliprobotics.com/resources/articles
- group: auth
  href: https://artifacts.apis.io/slip-robotics/security/slip-robotics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/slip-robotics-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/slip-robotics/well-known/slip-robotics-security.txt
  title: ''
  type: Security
  url: well-known/slip-robotics-security.txt
- group: auth
  href: https://artifacts.apis.io/slip-robotics/security/slip-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slip-robotics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/slip-robotics/well-known/slip-robotics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slip-robotics-well-known.yml
- group: auth
  href: https://artifacts.apis.io/slip-robotics/well-known/slip-robotics-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slip-robotics-security.txt
- group: company
  title: ''
  type: Website
  url: https://www.sliprobotics.com/
- group: company
  title: ''
  type: About
  url: https://www.sliprobotics.com/about
created: '2026-07-17'
description: Slip Robotics is an Atlanta, Georgia-based robotics company that builds SlipBots, autonomous omnidirectional Automated Loading Robots (ALRs) that load and unload any truck trailer in about five minutes without a forklift ever entering the trailer. Each SlipBot carries up to eight pallets and roughly six tons, cutting driver dwell time from around ninety minutes to five while reducing material-handling damage and loading-dock accidents. The company also offers SlipLift, a platform that extends autonomous trailer loading and unloading to heavier freight and regional and last-mile routes. Slip Robotics markets its robots-as-a-service offering as requiring no IT integration, is backed by DCVC, and won Best New Innovation in supply chain technology at MODEX 2024. It is tracked in the API Evangelist network as a company profile; no public developer API surface was found during enrichment.
image: https://www.sliprobotics.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Slip Robotics
nav: Providers
network: true
overview: 'Slip Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Logistics, Supply Chain, and Automation.


  Slip Robotics'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.41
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
    operational_transparency: 9.5
  previous_composite: 6.4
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
screenshot: https://apis.io/screenshots/slip-robotics/slip-robotics-2026-09-02T155852.png
security:
- kind: domain-security
  name: Slip Robotics Domain Security
  slug: slip-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Slip Robotics Vulnerability Disclosure
  slug: slip-robotics-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: slip-robotics
tags:
- Company
- Robotics
- Logistics
- Supply Chain
- Automation
- Warehouse
- Material Handling
- Autonomous Robots
- Trailer Loading
website: https://www.sliprobotics.com/
---
