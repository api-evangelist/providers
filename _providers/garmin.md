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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 18
apis:
- description: 'Connect IQ is Garmin''s open platform for building wearable apps that run on Garmin watches and cycling computers. Developers write apps in Monkey C — Garmin''s purpose-built object-oriented language — '
  name: Garmin Connect IQ Platform
  slug: garmin-connect-iq
- description: Inbound cloud API for receiving all-day health summary metrics from Garmin wearables — daily summaries, epoch summaries, sleep data, heart rate, steps, stress, Body Battery, pulse ox, respiration, use
  name: Garmin Connect Health API
  slug: garmin-connect-health-api
- description: Inbound cloud API providing comprehensive workout and activity data across 30+ activity categories — GPS tracks, FIT file fetch, manually entered activities, lap details, and detailed metrics per acti
  name: Garmin Connect Activity API
  slug: garmin-connect-activity-api
- description: Inbound cloud API exposing menstrual cycle tracking and pregnancy data captured in the Garmin Connect mobile app. Partner-only access requiring approval; user permissions are granted via OAuth scope.
  name: Garmin Connect Women's Health API
  slug: garmin-connect-womens-health-api
- description: Outbound cloud API for pushing structured workouts and training plans from partner platforms to a user's Garmin device. Supports the full Garmin workout step model (warmup, intervals, repeats, cool do
  name: Garmin Connect Training API
  slug: garmin-connect-training-api
- description: Outbound cloud API for pushing GPS courses and routes from partner platforms (Komoot, Strava, Ride with GPS, etc. pattern) to a user's Garmin wearable or Edge cycling computer for automatic sync.
  name: Garmin Connect Courses API
  slug: garmin-connect-courses-api
- description: Mobile SDKs for iOS and Android that pair directly with Garmin wearables over BLE and stream raw real-time sensor data — accelerometer, heart rate, pulse ox, respiration, stress, calories, steps, Body
  name: Garmin Health SDK
  slug: garmin-health-sdk
- description: 'The Flexible and Interoperable Data Transfer (FIT) protocol is Garmin''s compact binary file format for sport, fitness, and health data — activities, courses, workouts, monitoring files, settings, and '
  name: Garmin FIT SDK
  slug: garmin-fit-sdk
- description: 'Premium partner API exposing data from the Garmin Golf app — scorecard data (par, strokes per hole, fairway hits, putts), Garmin launch monitor metrics (ball and club data from Approach R10/R50), and '
  name: Garmin Golf API
  slug: garmin-golf-api
- description: Web API and iOS/Android mobile SDK for embedding Navionics marine cartography — HD contour depth data, spot soundings, detailed shorelines, navigational objects, and SonarChart Live — into apps and we
  name: Garmin Navionics Marine Charts and Maps
  slug: garmin-navionics-marine-api
- description: Enterprise API for organizations to integrate inReach satellite communicator data — two-way messaging, location tracking, MapShare, SOS events — into their own dispatch, fleet, or safety platforms via
  name: Garmin inReach Portal Connect
  slug: garmin-inreach-portal-connect
- description: Garmin (via dynastream) operates the ANT and ANT+ ultra-low-power 2.4GHz wireless protocol used across cycling, running, fitness, and health sensors industry-wide. ANT+ device profiles define standard
  name: Garmin ANT Wireless Network
  slug: garmin-ant-wireless
- description: 'Communication protocol documentation for controlling Tacx smart trainers (NEO, Flux, Boost line) over ANT+ FE-C and Bluetooth FTMS for indoor cycling and virtual-ride apps (Zwift, TrainerRoad, Rouvy, '
  name: Garmin Tacx Trainer Communication
  slug: garmin-tacx-trainer-api
- description: BLE GATT service that allows third-party head units, smartphones, and cycling-safety apps to receive vehicle-approach data from Garmin Varia rearview radars (RTL515, RCT715) — vehicle count, distance,
  name: Garmin Radar Data BLE Program
  slug: garmin-radar-data-ble
- description: Aviation API for accessing flight data logs (FDL/FDM) generated by Garmin avionics — G1000/G3000/G5000 integrated flight decks and G500/G600 TXi displays — for fleet operators, training organizations,
  name: Garmin Aviation Flight Data Log API
  slug: garmin-flight-data-log-api
- description: Developer integration for Garmin Fleet purpose-built truck and commercial vehicle navigators, enabling dispatch, route, message, and stop integration between Garmin Fleet devices and third-party fleet
  name: Garmin Fleet Management Platform
  slug: garmin-fleet-management
- description: Specification for creating KMZ-based custom maps that load on Garmin outdoor handhelds and fitness watches — used by parks, search-and-rescue teams, race organizers, and event operators to deliver pur
  name: Garmin Custom Maps API
  slug: garmin-custom-maps
- baseURL: https://personal.connectapi.garmin.com
  baseurl_source: declared
  description: Garmin API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-09); not the provider's own document.
  name: Garmin API
  slug: garmin-api
artifact_total: 42
common:
- group: design
  href: https://artifacts.apis.io/garmin/rules/garmin-rules.yml
  title: ''
  type: Spectral
  url: rules/garmin-rules.yml
- group: design
  href: https://artifacts.apis.io/garmin/vocabulary/garmin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/garmin-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/garmin/conformance/garmin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/garmin-conformance.yml
- group: build
  href: https://artifacts.apis.io/garmin/packages/garmin-packages.yml
  title: ''
  type: Packages
  url: packages/garmin-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.garmin.com/en-US/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.garmin.com/en-US/legal/terms-of-use
- group: other
  href: https://artifacts.apis.io/garmin/hosts/garmin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/garmin-hosts.yml
- group: build
  href: https://artifacts.apis.io/garmin/integrations/garmin-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/garmin-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/garmin/vendors/garmin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/garmin-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.garmin.com/en-US/legal/security
- group: start
  title: ''
  type: Login
  url: https://dealers.garmin.com/drc/login
- group: company
  title: ''
  type: Website
  url: https://www.garmin.com/
- group: auth
  href: https://artifacts.apis.io/garmin/security/garmin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/garmin-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.garmin.com
- group: start
  title: Garmin Developer Portal
  type: Portal
  url: https://developer.garmin.com/
- group: docs
  title: Connect IQ Documentation
  type: Documentation
  url: https://developer.garmin.com/connect-iq/overview/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/garmin
- group: operate
  title: Garmin Developer Forums
  type: Forums
  url: https://forums.garmin.com/developer/
- group: start
  title: Garmin Connect Developer Program Application
  type: Signup
  url: https://developer.garmin.com/gc-developer-program/overview/
- group: other
  title: Connect IQ Store
  type: AppMarketplace
  url: https://apps.garmin.com/
- group: operate
  title: Garmin Connect Status
  type: StatusPage
  url: https://connect.garmin.com/status/
- group: build
  title: Connect IQ Apps (Monkey C samples)
  type: SDKs
  url: https://github.com/garmin/connectiq-apps
- group: build
  title: Connect IQ Android SDK
  type: SDKs
  url: https://github.com/garmin/connectiq-android-sdk
- group: build
  title: Connect IQ iOS Companion SDK
  type: SDKs
  url: https://github.com/garmin/connectiq-companion-app-sdk-ios
- group: build
  title: FIT Python SDK
  type: SDKs
  url: https://github.com/garmin/fit-python-sdk
- group: build
  title: FIT JavaScript SDK
  type: SDKs
  url: https://github.com/garmin/fit-javascript-sdk
- group: build
  title: FIT Java SDK
  type: SDKs
  url: https://github.com/garmin/fit-java-sdk
- group: build
  title: FIT C SDK
  type: SDKs
  url: https://github.com/garmin/fit-c-sdk
- group: build
  title: FIT C++ SDK
  type: SDKs
  url: https://github.com/garmin/fit-cpp-sdk
- group: build
  title: FIT C# SDK
  type: SDKs
  url: https://github.com/garmin/fit-csharp-sdk
- group: build
  title: FIT Swift SDK
  type: SDKs
  url: https://github.com/garmin/fit-swift-sdk
- group: build
  title: FIT Objective-C SDK
  type: SDKs
  url: https://github.com/garmin/fit-objective-c-sdk
- group: build
  title: FIT SDK Tools
  type: Tools
  url: https://github.com/garmin/fit-sdk-tools
- group: build
  title: LIDAR-Lite Arduino Library
  type: Tools
  url: https://github.com/garmin/LIDARLite_Arduino_Library
- group: commercial
  title: Garmin Connect Privacy Policy
  type: PrivacyPolicy
  url: https://www.garmin.com/en-US/privacy/connect/
- group: company
  title: Garmin Blog
  type: Blog
  url: https://www.garmin.com/en-US/blog/
- group: company
  title: Garmin Newsroom
  type: Press
  url: https://www.garmin.com/en-US/newsroom/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/garmin-international
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Garmin
coverage:
  checked: '2026-12-09'
  detail: Developer documentation pages are HTML without machine‑readable OpenAPI/AsyncAPI specs.
  evidence:
  - status: 200
    url: https://developer.garmin.com/connect-iq/api-docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-25T00:00:00.000Z'
description: Garmin is the global leader in GPS-enabled wearables, cycling computers, outdoor handhelds, marine electronics, aviation avionics, and automotive navigation. Garmin's developer surface spans the Connect IQ wearable app platform (Monkey C, watch faces, data fields, widgets, device apps), the Garmin Connect Developer Program cloud APIs (Health, Activity, Women's Health, Training, Courses), the Health SDK for direct BLE streaming from wearables, the FIT SDK that defines the industry's de-facto endurance data interchange format, Navionics marine cartography, inReach satellite messaging, the ANT/ANT+ wireless protocol, and specialized APIs for golf, aviation flight data, fleet telematics, and custom outdoor maps.
features:
- Connect IQ wearable application platform with Monkey C, device simulators, and VS Code extension (SDK 9.1.0)
- Five Connect IQ app types — watch faces, data fields, widgets, device apps, audio content providers
- Connect IQ Store at apps.garmin.com for app distribution and monetization
- Connect IQ Android SDK (Maven Central) and iOS Companion SDK for phone-to-watch communication
- Garmin Connect Developer Program cloud APIs — Health, Activity, Women's Health, Training, Courses
- Inbound APIs (Health, Activity, Women's Health) for receiving user data into partner platforms
- Outbound APIs (Training, Courses) for pushing workouts and routes onto user devices
- Garmin Health SDK — Standard (HIPAA-compliant) and Companion variants for iOS/Android
- Real-time BLE streaming of accelerometer, heart rate, pulse ox, respiration, stress, Body Battery
- FIT SDK in eight languages (C, C++, C#, Java, JavaScript, Objective-C, Python, Swift) — the industry interchange format for endurance sport data
- FIT SDK Tools — FitCSVTool, FitGen, FitToolsUI for binary file inspection and profile customization
- Navionics marine cartography Web API and iOS/Android mobile SDK
- inReach Portal Connect for satellite-messaging and tracking integrations over Iridium
- ANT and ANT+ ultra-low-power 2.4GHz wireless protocol with standardized device profiles
- Garmin Golf API for scorecards, launch monitor metrics, and per-shot GPS data
- Tacx smart trainer ANT+ FE-C and BLE FTMS communication protocols
- Varia cycling radar BLE GATT service for third-party head units
- Garmin Aviation Flight Data Log API for G1000/G3000/G5000 fleet operators
- Garmin Fleet integration APIs for commercial vehicle telematics
- KMZ Custom Maps specification for outdoor handhelds and fitness watches
- LIDAR-Lite Arduino library for the LIDAR-Lite v3/v4 optical distance sensors
- Active developer forums at forums.garmin.com/developer
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/garmin.png
layout: provider
modified: '2026-05-30'
name: Garmin
nav: Providers
network: true
overview: 'Garmin is listed with 18 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include GPS, Fitness, Wearables, Outdoor, and Connect IQ.


  The Garmin catalog on APIs.io includes 1 Spectral governance ruleset.


  Garmin''s developer surface includes support, developer portal, documentation, signup flow, tooling, engineering blog, and 33 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Garmin API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: garmin-rules
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 12.1
      score: 13.0
      weight: 0.15
    base: 28.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.5
  coverage:
    artifact_dirs: 17
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 28.6
  previous_composite: 28.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/garmin/garmin-2026-06-20T181648.png
security:
- kind: domain-security
  name: Garmin Domain Security
  slug: garmin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: garmin
tags:
- GPS
- Fitness
- Wearables
- Outdoor
- Connect IQ
- Health
- Cycling
- Marine
- Aviation
- Automotive
- FIT
- ANT
- Wellness
website: https://www.garmin.com/
---
