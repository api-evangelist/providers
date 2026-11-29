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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.ford.com/blog/
- group: auth
  href: https://artifacts.apis.io/fordpass/security/fordpass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fordpass-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ford.com
- group: start
  title: ''
  type: Portal
  url: https://developer.ford.com/
- group: start
  title: ''
  type: Portal
  url: https://developerportal.ford.com/
- group: other
  title: ''
  type: APIs
  url: https://developer.ford.com/apis
- group: other
  title: ''
  type: Product
  url: https://www.ford.com/technology/connected-services/
- group: other
  title: ''
  type: Product
  url: https://www.ford.com/support/category/ford-app/
- group: other
  title: ''
  type: Product
  url: https://www.ford.com/support/category/fordpass/fordpass-sync-connect/
- group: other
  title: ''
  type: Product
  url: https://www.fordpro.com/en-us/
- group: other
  title: ''
  type: Product
  url: https://www.fordpro.com/en-us/intelligence/
- group: other
  title: ''
  type: Product
  url: https://www.fordpro.com/en-us/intelligence/data-services/
- group: other
  title: ''
  type: Product
  url: https://www.fordpro.com/en-us/telematics/
- group: other
  title: ''
  type: Product
  url: https://www.fordpro.com/en-us/products/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.fordpro.com/en-us/intelligence/release-notes/january-2025/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.fordpro.com/en-us/intelligence/release-notes/december-2025/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fordpro.com/en-us/telematics/
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/us/app/ford/id1095418609
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ford
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Ford
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ford-motor-company
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@ford
- group: company
  title: ''
  type: Newsroom
  url: https://media.ford.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.fordpro.com/en-us/insights/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ford.com/help/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ford.com/help/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.ford.com/support/
- group: operate
  title: ''
  type: Support
  url: https://www.fordpro.com/en-us/support/
created: '2026-05-25'
description: FordPass is Ford Motor Company's consumer connected-vehicle mobile app and service platform for Ford and Lincoln owners, exposing remote start/stop, remote lock/unlock, vehicle status (fuel/charge, tire pressure, oil life, odometer, location), Vehicle Health alerts, BlueCruise hands-free driving, Wi-Fi hotspot, Phone As A Key, scheduled service, and roadside assistance via the embedded FordPass Connect 4G LTE modem. Ford Pro is Ford's commercial fleet brand spanning Ford Pro Telematics, Ford Pro Intelligence, Ford Pro E-Telematics for EVs, Ford Pro Charging, Ford Pro FinSimple, and dealer/upfit services. The Ford Developer Marketplace (developer.ford.com) hosts Ford's partner-facing API program — FordConnect Query API for consumer-vehicle data and remote command access (with vehicle-owner consent via FordPass account OAuth), plus a Ford Pro REST API surface for fleets including Vehicle Status, Vehicle Historical Status, Vehicle Metadata, Vehicle Efficiency (fuel/energy/idle),
  Driver Behavior, Trip Reports, and Vehicle Health. Ford Pro Telematics is integrated with Geotab, Fleetio, Samsara, Motive, Verizon Connect, and other fleet platforms, and Smartcar offers a consumer OAuth bridge to Ford vehicles using FordPass Connect credentials. Access to Ford APIs is gated behind a partner application and credentials issued through the Ford Developer Portal; Ford has periodically restricted individual-developer access. No public OpenAPI specification is published outside the partner portal, so this profile documents the Ford developer surface as an index without a generated machine-readable contract.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fordpass.png
layout: provider
modified: '2026-10-06'
name: FordPass / Ford Pro
nav: Providers
network: true
overview: 'FordPass / Ford Pro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Connected Vehicles, Telematics, Fleet Management, and Vehicle Data.


  FordPass / Ford Pro''s developer surface includes engineering blog, developer portal, changelog, pricing, YouTube channel, support, and 22 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 13.2
      score: 0.0
      weight: 0.15
    base: 12.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.76
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.3
    discoverability: 57.1
    operational_transparency: 19.0
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fordpass/fordpass-2026-06-20T181417.png
security:
- kind: domain-security
  name: FordPass / Ford Pro Domain Security
  slug: fordpass-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fordpass
tags:
- Automotive
- Connected Vehicles
- Telematics
- Fleet Management
- Vehicle Data
- Vehicle Health
- Remote Commands
- OEM
- Mobility
- FordPass
- Ford Pro
- Ford Connect
- Blue Cruise
- Electric Vehicles
- EV Charging
- Phone As A Key
- Sync
website: https://www.ford.com
---
