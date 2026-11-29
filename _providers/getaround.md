---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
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
api_count: 2
apis:
- description: Historical partner/owner REST API used by fleet-management integrators (CarSync, FleetWire, Kitts) to sync bookings onto external calendars, block vehicle availability, generate invoices for professio
  name: Getaround Owner API
  provenance: modeled
  slug: getaround-owner-api
- description: Native iOS (Objective-C) SDK for the Getaround Connect smart-lock hardware fitted to shared vehicles - discovers nearby Connect devices over Bluetooth LE and issues lock/unlock commands via BlueforceC
  name: Getaround Connect Blueforce SDK
  provenance: modeled
  slug: getaround-connect-blueforce-sdk
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/getaround/security/getaround-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getaround-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getaround/security/getaround-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getaround-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Getaround
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getaround
- group: company
  title: ''
  type: Website
  url: https://getaround.com
- group: docs
  title: ''
  type: Documentation
  url: https://getaround.com/docs/api/owner/v1
- group: company
  title: ''
  type: Blog
  url: https://getaround.com/blog/feed
- group: other
  title: ''
  type: Company
  url: https://getaround.com/about-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.getaround.com
- group: other
  title: ''
  type: Business
  url: https://getaround.com/business
- group: other
  title: ''
  type: OwnerProgram
  url: https://getaround.com/share-your-car
- group: other
  title: ''
  type: ConnectTechnology
  url: https://getaround.com/connect
- group: company
  title: ''
  type: Press
  url: https://getaround.com/press
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.getaround.com
- group: company
  title: ''
  type: Careers
  url: https://getaround.com/careers
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Getaround
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Getaround
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Getaround
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/getaround
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Getaround
created: '2026-07-03'
description: Getaround was a peer-to-peer and connected car-sharing marketplace (merged with France's Drivy in 2019) that let owners list personal or fleet vehicles fitted with Getaround Connect - a BLE/telematics smart-lock kit - for keyless, app-based rental. Getaround historically ran a documented Owner API and webhook program for fleet-management partners (CarSync, FleetWire, Invers Fleet Hawk) plus a native Connect Blueforce BLE SDK for lock/unlock. OPERATING STATUS (as of 2026-07-03) - the company is winding down - it shut down U.S. operations (including its HyreCar subsidiary) in February 2025, sold its European car-sharing business to Denmark's GoMore ApS effective April 30, 2026, and Getaround Inc.'s board voted June 5, 2026 to pursue formal Delaware dissolution and liquidation (stockholder vote July 29, 2026, no distribution expected). The api.getaround.com API host no longer resolves and its owner API documentation page is now empty, so the API described here is historical/discontinued
  rather than currently operable.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/getaround.png
layout: provider
modified: '2026-08-08'
name: Getaround
nav: Providers
network: true
overview: 'Getaround is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Car Sharing, Mobility, Connected Vehicles, Fleet Management, and Peer-to-Peer.


  Getaround''s developer surface includes documentation, engineering blog, and 18 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getaround/getaround-2026-07-25T215717.png
security:
- kind: domain-security
  name: Getaround Domain Security
  slug: getaround-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Getaround Vulnerability Disclosure
  slug: getaround-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: getaround
tags:
- Car Sharing
- Mobility
- Connected Vehicles
- Fleet Management
- Peer-to-Peer
- Discontinued
- Defunct
website: https://getaround.com
---
