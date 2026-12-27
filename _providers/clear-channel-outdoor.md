---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    auth_clarity: bearer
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
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://direct.cco.io
  baseurl_source: declared
  description: 'REST API for the CCO.IO Automated Direct platform at direct.cco.io. Supports search, retrieval and management of displays, networks, markets, products, orders, bookings, campaigns, creatives, photos, '
  name: Clear Channel Outdoor Automated Direct API
  slug: clear-channel-outdoor-direct
- description: Programmatic digital out-of-home (pDOOH) supply made available through 20+ DSP partners that transact CCO inventory via OpenRTB 2.6 with the DOOH object extension (with imp.qty support and the OpenOOH
  name: Clear Channel Outdoor pDOOH RTB Supply
  slug: pdooh-rtb-supply
- description: 'RADAR is CCO''s first-party audience-planning, attribution and measurement suite built on aggregated and/or anonymous mobile location data licensed from business partners. The suite includes RADARView '
  name: Clear Channel Outdoor RADAR Data Suite
  slug: radar
artifact_total: 39
common:
- group: auth
  href: https://artifacts.apis.io/clear-channel-outdoor/security/clear-channel-outdoor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clear-channel-outdoor-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://clearchanneloutdoor.com/company-news/
- group: company
  title: ''
  type: Website
  url: https://clearchanneloutdoor.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.cco.io
- group: start
  title: ''
  type: Portal
  url: https://developer.cco.io
- group: other
  title: ''
  type: ProgrammaticAdvertising
  url: https://clearchanneloutdoor.com/programmatic-advertising/
- group: other
  title: ''
  type: DataSolutions
  url: https://clearchanneloutdoor.com/radar-data-solutions/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/ClearChannelOutdoor
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ClearChannelOutdoor
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clear-channel-outdoor
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.clearchannel.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clearchanneloutdoor.com/privacy-policy/
- group: design
  href: https://artifacts.apis.io/clear-channel-outdoor/json-ld/clear-channel-outdoor-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clear-channel-outdoor-context.jsonld
- group: design
  href: https://artifacts.apis.io/clear-channel-outdoor/vocabulary/clear-channel-outdoor-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clear-channel-outdoor-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/clear-channel-outdoor/plans/clear-channel-outdoor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clear-channel-outdoor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/clear-channel-outdoor/rate-limits/clear-channel-outdoor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clear-channel-outdoor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clear-channel-outdoor/finops/clear-channel-outdoor-finops.yml
  title: ''
  type: FinOps
  url: finops/clear-channel-outdoor-finops.yml
- group: build
  title: ''
  type: SDKs
  url: https://github.com/ClearChannelOutdoor/io-sdk-golang
- group: other
  title: ''
  type: Standards
  url: https://github.com/ClearChannelOutdoor/ooh_open_direct
- group: other
  title: ''
  type: Products
  url: https://clearchanneloutdoor.com
created: '2026-05-22'
description: 'Clear Channel Outdoor (NYSE: CCO) is one of the largest out-of-home (OOH) advertising companies in the world, operating billboards, street furniture, transit, airport, and digital out-of-home (DOOH) displays across 65+ U.S. markets and 55+ commercial airports, reaching "130 million Americans weekly." The CCO developer surface spans three layers: the CCO.IO Automated Direct REST API at direct.cco.io for programmatic-direct buying of inventory (OAuth 2.0 client credentials, open-source Go SDK at github.com/ClearChannelOutdoor/io-sdk-golang), programmatic digital out-of-home (pDOOH) buying through 20+ DSP partners using OpenRTB 2.6 with the DOOH object extension, and RADAR — CCO''s first-party audience and attribution data suite (RADARView, RADARProof, RADARConnect, RADARSync, Inflight Insights) built on aggregated and anonymous mobile location data. CCO maintains a public fork of the IAB Tech Lab OpenDirect-OOH specification at github.com/ClearChannelOutdoor/ooh_open_direct.'
examples:
- key_count: 2
  name: Clear Channel Outdoor Direct Create Order Example
  slug: clear-channel-outdoor-direct-create-order-example
- key_count: 2
  name: Clear Channel Outdoor Direct Search Displays Example
  slug: clear-channel-outdoor-direct-search-displays-example
- key_count: 7
  name: Clear Channel Outdoor Openrtb Dooh Bid Request Example
  slug: clear-channel-outdoor-openrtb-dooh-bid-request-example
finops:
- has_sources: false
  method: generated
  name: Clear Channel Outdoor Finops
  primary_unit: ''
  service_category: API
  slug: clear-channel-outdoor-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clear-channel-outdoor.png
integrations:
- description: pDOOH buying via Adelphic DSP integration.
  name: Adelphic
- description: pDOOH buying via Adform DSP integration.
  name: Adform
- description: pDOOH buying via Adomni DSP integration.
  name: Adomni
- description: pDOOH buying via AdQuick DSP integration.
  name: AdQuick
- description: pDOOH buying via Campsite DSP integration.
  name: Campsite
- description: pDOOH buying via Displayce DSP integration.
  name: Displayce
- description: pDOOH buying via Google Display & Video 360 DSP integration.
  name: Google DV360
- description: pDOOH buying via Hivestack DSP/SSP integration.
  name: Hivestack
- description: pDOOH buying via Nexxen DSP integration.
  name: Nexxen
- description: pDOOH buying via OneView (Roku) DSP integration.
  name: OneView
- description: pDOOH buying via OutMoove DSP integration.
  name: OutMoove
- description: pDOOH buying via Pulsepoint DSP integration.
  name: Pulsepoint
- description: pDOOH buying via Quotient DSP integration.
  name: Quotient
- description: pDOOH buying via Simplifi DSP integration.
  name: Simplifi
- description: pDOOH buying via Sito DSP integration.
  name: Sito
- description: pDOOH buying via StackAdapt DSP integration.
  name: StackAdapt
- description: pDOOH buying via The Trade Desk DSP integration.
  name: The Trade Desk
- description: pDOOH buying via Vistar Media DSP/SSP integration.
  name: Vistar Media
- description: pDOOH buying via Xandr DSP integration.
  name: Xandr
- description: pDOOH buying via Yahoo DSP integration.
  name: Yahoo
- description: pDOOH buying via Zeta DSP integration.
  name: Zeta
json_schemas:
- name: DOOH Display
  property_count: 12
  slug: clear-channel-outdoor-display
- name: DSP Integration
  property_count: 10
  slug: clear-channel-outdoor-dsp-integration
- name: OpenRTB DOOH Bid Request (CCO Profile)
  property_count: 8
  slug: clear-channel-outdoor-openrtb-dooh
- name: OOH Order
  property_count: 14
  slug: clear-channel-outdoor-order
json_structures:
- name: Clear Channel Outdoor Pdooh Supply Chain Structure
  property_count: 0
  slug: clear-channel-outdoor-pdooh-supply-chain-structure
jsonld:
- class_count: 31
  name: Clear Channel Outdoor Context
  property_count: 23
  slug: clear-channel-outdoor-context
layout: provider
modified: '2026-05-23'
name: Clear Channel Outdoor
nav: Providers
network: true
overview: 'Clear Channel Outdoor is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Automated Direct API, and 2 more. Tagged areas include Advertising, Out-of-Home, Programmatic, Digital Out Of Home, and pDOOH.


  The Clear Channel Outdoor catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Clear Channel Outdoor''s developer surface includes engineering blog, developer portal, GitHub presence, and 17 more developer resources.'
plans:
- name: Clear Channel Outdoor Plans Pricing
  plan_count: 1
  slug: clear-channel-outdoor-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: Clear Channel Outdoor Rate Limits
  slug: clear-channel-outdoor-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 7
  extends:
  - '@stoplight/spectral-rulesets/oas'
  name: Clear Channel Outdoor — direct rules
  rule_count: 7
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 2
  slug: clear-channel-outdoor-direct-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Clear Channel Outdoor — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: clear-channel-outdoor-jsonschema-spectral-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 38.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.17
  coverage:
    artifact_dirs: 16
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 23.5
    contract_quality: 75.2
    developer_ergonomics: 39.5
    discoverability: 69.6
    operational_transparency: 9.5
  previous_composite: 38.2
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clear-channel-outdoor/clear-channel-outdoor-2026-06-20T174453.png
security:
- kind: domain-security
  name: Clear Channel Outdoor Domain Security
  slug: clear-channel-outdoor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clear-channel-outdoor
tags:
- Advertising
- Out-of-Home
- Programmatic
- Digital Out Of Home
- pDOOH
- OpenRTB
- Open Direct
- Billboards
- Transit Advertising
- Airport Advertising
- Audience Measurement
- Location Data
website: https://clearchanneloutdoor.com
---
