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
  href: https://artifacts.apis.io/rsi-video-technologies/security/rsi-video-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rsi-video-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://videofied.com/
coverage:
  checked: '2026-08-17'
  detail: videofied.com is no longer a company site - it is a bare Azure App Service redirector (serving the Azure wildcard *.azurewebsites.net certificate, which does not even match the hostname) that 301s the brand's old marketing paths into resideo.com and honeywellhome.com and 404s everything else, while www.videofied.com and rsivideotech.com return NXDOMAIN and rsivideo.com is a parked lander; Honeywell bought RSI Video Technologies in March 2016 and the Videofied line now belongs to Resideo, so there is no RSI-operated developer surface left to read.
  evidence:
  - status: 200
    url: https://videofied.com/
  - status: 404
    url: https://videofied.com/.well-known/security.txt
  - status: 404
    url: https://videofied.com/openapi.json
  - status: 200
    url: https://videofied.com/us/frontel-receiver-software/
  - status: 200
    url: https://rsivideo.com/
  reason: defunct
  state: none
created: '2026-08-17'
description: 'RSI Video Technologies was a St. Paul, Minnesota maker of wireless, battery-powered intrusion detection devices with built-in cameras, sold worldwide under the Videofied brand, together with the Frontel receiver software that delivered alarm events and short video clips to professional central monitoring stations. Honeywell acquired the company for approximately USD 123 million in March 2016, and the Videofied product line moved to Resideo Technologies when Honeywell spun out its Homes business in 2018. RSI Video Technologies no longer operates as an independent company: its own domains either do not resolve or redirect into Resideo and Honeywell Home marketing pages, and it publishes no developer program, documentation or machine-readable API contract of its own. Any current developer surface for Videofied hardware belongs to Resideo and is profiled separately in the API Evangelist network as resideo-technologies.'
layout: provider
modified: '2026-08-17'
name: RSI Video Technologies
nav: Providers
network: true
overview: RSI Video Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Intrusion Detection, Video Verification, and Alarm Monitoring.
random_paper: 3
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.53
  coverage:
    artifact_dirs: 4
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 2.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rsi-video-technologies/rsi-video-technologies-2026-09-02T154154.png
security:
- kind: domain-security
  name: RSI Video Technologies Domain Security
  slug: rsi-video-technologies-domain-security
  summary_line: DMARC
slug: rsi-video-technologies
tags:
- Company
- Security
- Intrusion Detection
- Video Verification
- Alarm Monitoring
- Central Station Monitoring
- Hardware
- Acquired
website: https://videofied.com/
---
