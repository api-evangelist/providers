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
    event_surface_described: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Token-authenticated HTTPS REST API used by individual devices to read and write datastream values, batch update multiple datastreams, retrieve historical data, set widget and datastream properties, tr
  name: Blynk Device HTTPS API
  slug: blynk-device-https-api
- description: Enterprise-tier OAuth2 REST API for full programmatic CRUD across Blynk Cloud tenancy. Resources include devices (create from template, list, search, online status, tags, timeline, update, delete), us
  name: Blynk Platform HTTPS API
  slug: blynk-platform-https-api
- description: Bi-directional low-latency streaming connection protocol used by the Blynk Library and Blynk.Edgent to maintain a persistent link between devices and Blynk.Cloud. Optimized for constrained MCUs (Ardui
  name: Blynk Device Streaming Protocol
  slug: blynk-device-streaming-protocol
artifact_total: 27
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/blynkkk/blynk-library/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/blynkkk/blynk-library/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/blynkkk/blynk-library/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/blynk/security/blynk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blynk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blynk.io
- group: start
  title: ''
  type: Portal
  url: https://docs.blynk.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.blynk.io/en/getting-started/intro
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.blynk.io/en/getting-started
- group: start
  title: ''
  type: Signup
  url: https://blynk.cloud/dashboard/register
- group: start
  title: ''
  type: Login
  url: https://blynk.cloud/dashboard/login
- group: start
  title: Blynk.Console
  type: Console
  url: https://blynk.cloud
- group: other
  title: Blynk.Apps
  type: MobileApp
  url: https://blynk.io/blynk-iot-mobile-app
- group: commercial
  title: ''
  type: Pricing
  url: https://blynk.io/pricing
- group: commercial
  title: ''
  type: Plans
  url: https://blynk.io/pricing
- group: other
  title: ''
  type: Solutions
  url: https://blynk.io/solutions
- group: other
  title: ''
  type: UseCases
  url: https://blynk.io/use-cases
- group: other
  title: ''
  type: CaseStudies
  url: https://blynk.io/case-studies
- group: other
  title: ''
  type: Customers
  url: https://blynk.io/customers
- group: company
  title: ''
  type: Blog
  url: https://blynk.io/resources/blog
- group: other
  title: ''
  type: Resources
  url: https://blynk.io/resources
- group: operate
  title: Blynk Community
  type: Forums
  url: https://community.blynk.cc
- group: operate
  title: ''
  type: Support
  url: https://blynk.io/contact-us
- group: operate
  title: ''
  type: Contact
  url: https://blynk.io/contact-us
- group: company
  title: ''
  type: AboutUs
  url: https://blynk.io/about-us
- group: company
  title: ''
  type: Careers
  url: https://blynk.io/careers
- group: company
  title: ''
  type: Partners
  url: https://blynk.io/partners
- group: auth
  title: ''
  type: Security
  url: https://blynk.io/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blynk.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blynk.io/privacy-policy
- group: auth
  title: OAuth2 Client Credentials
  type: Authentication
  url: https://docs.blynk.io/en/blynk.cloud/platform-https-api
- group: operate
  title: Platform API Rate Limits (10,000/min/org)
  type: RateLimits
  url: https://docs.blynk.io/en/blynk.cloud/platform-https-api
- group: design
  title: ''
  type: Webhooks
  url: https://docs.blynk.io/en/blynk.cloud/platform-https-api/webhooks.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blynkkk
- group: build
  title: blynk-library (Arduino, ESP32, ESP8266, RPi, Particle)
  type: SourceCode
  url: https://github.com/blynkkk/blynk-library
- group: build
  title: Blynk Library (C++)
  type: SDKs
  url: https://github.com/blynkkk/blynk-library
- group: build
  title: Blynk.Edgent — PlatformIO Templates
  type: SDKs
  url: https://github.com/Blynk-Technologies/Edgent-PlatformIO
- group: build
  title: Blynk.NCP Example (Arduino)
  type: CodeExamples
  url: https://github.com/Blynk-Technologies/Blynk-NCP-Example-Arduino
- group: other
  title: Blynk Blueprints
  type: Templates
  url: https://github.com/blynkkk/blueprints
- group: other
  title: Blynk IoT (iOS)
  type: MobileApp
  url: https://apps.apple.com/us/app/blynk-iot/id1559317868
- group: other
  title: Blynk IoT (Android)
  type: MobileApp
  url: https://play.google.com/store/apps/details?id=cloud.blynk
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/blynk_app
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/blynkk
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/blynk
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/blynkapp
- group: other
  href: https://artifacts.apis.io/blynk/privacy/blynk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blynk-privacy-policy.yml
created: '2026-05-25'
description: Blynk is a low-code / no-code IoT software platform that helps companies prototype, deploy, and remotely manage connected devices and applications across consumer and commercial markets. The platform combines four components — Blynk.Console (web dashboard), Blynk.Apps (white-labeled iOS and Android apps), Blynk.Edgent (device-side connection library), and Blynk.Cloud (managed backend) — into a full-stack offering that removes the need to build custom IoT infrastructure. Developers can build interactive mobile and web dashboards with a drag-and-drop builder, connect hardware over Wi-Fi, Cellular, LoRaWAN, Ethernet, or satellite, and operate fleets with provisioning, OTA firmware updates, multi-tenancy, automations, webhooks, and SOC 2 cloud infrastructure. Commercial customers use Blynk for branded consumer products, industrial monitoring, agriculture, energy and HVAC, smart cities, and smart buildings, with more than 5,000 companies and 1M+ developers on the platform. Blynk
  exposes two HTTPS REST APIs — the Device HTTPS API for telemetry and command exchange from individual hardware units, and the Platform HTTPS API (Enterprise plan) for full programmatic CRUD over devices, users, organizations, templates, automations, webhooks, and tags using OAuth2 client-credential authentication.
features:
- Drag-and-drop mobile app builder for iOS and Android (Blynk.Apps)
- Web console for device management, dashboards, and fleet operations (Blynk.Console)
- White-label branded apps for commercial deployments
- Over-the-air (OTA) firmware updates with rollout management
- Device provisioning, claiming, and lifecycle management
- Multi-tenancy with organizations and sub-organizations
- Real-time bi-directional streaming protocol via Blynk Library
- Device HTTPS API for token-authenticated telemetry and commands
- Platform HTTPS API with OAuth2 for full CRUD across devices, users, templates, automations, webhooks, tags
- MQTT support for device connectivity
- Webhooks for outbound integrations
- Automations engine (event-driven rules) and scheduling
- Multi-protocol device connectivity — Wi-Fi, Ethernet, Cellular, LoRaWAN, Satellite
- Pre-integrated with hundreds of MCU boards (Arduino, ESP32, ESP8266, Raspberry Pi, Particle, Nordic)
- Blynk.Edgent — packaged device-side connectivity stack
- Blynk.NCP — network co-processor reference design
- SOC 2 compliant managed cloud infrastructure (Blynk.Cloud)
- On-premise / private-server option for Enterprise customers
- SMS and push notifications, email alerts
- Custom branding, app store publishing for white-label apps
- Data retention from 1 week (Free) to 12 months (Production) to custom (Enterprise)
- Rate limit of 10,000 Platform API requests per minute per organization
- 99.95% uptime SLA on Production plan, 99.99% on Enterprise
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blynk.png
layout: provider
modified: '2026-05-25'
name: Blynk
nav: Providers
network: true
overview: 'Blynk is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include IoT, No-Code, Low-Code, Connected Devices, and Device Management.


  Blynk''s developer surface includes developer portal, documentation, getting-started guide, signup flow, developer console, pricing, engineering blog, and 38 more developer resources.'
random_paper: 24
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.47
      facet: regulatory
      mean: 13.2
      score: 16.3
      weight: 0.15
    - against: base
      contribution: -0.4
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 29.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.11
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 6.4
    developer_ergonomics: 53.5
    discoverability: 69.6
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 25.0
  previous_composite: 29.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blynk/blynk-2026-06-20T173539.png
security:
- kind: domain-security
  name: Blynk Domain Security
  slug: blynk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blynk
tags:
- IoT
- No-Code
- Low-Code
- Connected Devices
- Device Management
- Fleet Management
- Mobile App
- Dashboards
- Telemetry
- Firmware
- Over-the-Air Updates
- White Label
- Embedded
- Smart Home
- Smart Buildings
- Smart Cities
- Industrial
- Agriculture
- Energy
website: https://blynk.io
---
