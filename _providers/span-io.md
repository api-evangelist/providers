---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 23.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: SPAN Agentic Access
  operation_count: 24
  slug: span-io-agentic-access
  summary_line: 24 operations · 9 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'Publish/subscribe streaming API hosted on SPAN Panel using the Electrification Bus (eBus) integration framework and the Homie Convention. SPAN Panel hosts an MQTT broker accessible over MQTTS (8883), '
  name: SPAN eBus MQTT API
  slug: span-ebus-mqtt-api
- baseURL: http://span-{serial-number}.local/api/v1
  baseurl_source: declared
  description: The Auth API from SPAN — 3 operation(s) for auth.
  name: SPAN Auth API
  slug: span-io-auth-api
- baseURL: http://span-{serial-number}.local/api/v1
  baseurl_source: declared
  description: The Circuits API from SPAN — 2 operation(s) for circuits.
  name: SPAN Circuits API
  slug: span-io-circuits-api
- baseURL: http://span-{serial-number}.local/api/v1
  baseurl_source: declared
  description: The Islanding State API from SPAN — 1 operation(s) for islanding state.
  name: SPAN Islanding State API
  slug: span-io-islanding-state-api
- baseURL: http://span-{serial-number}.local/api/v1
  baseurl_source: declared
  description: The Panel API from SPAN — 5 operation(s) for panel.
  name: SPAN Panel API
  slug: span-io-panel-api
- baseURL: http://span-{serial-number}.local/api/v1
  baseurl_source: declared
  description: The Spaces API from SPAN — 2 operation(s) for spaces.
  name: SPAN Spaces API
  slug: span-io-spaces-api
- baseURL: http://span-{serial-number}.local/api/v1
  baseurl_source: declared
  description: The Status API from SPAN — 1 operation(s) for status.
  name: SPAN Status API
  slug: span-io-status-api
- baseURL: http://span-{serial-number}.local/api/v1
  baseurl_source: declared
  description: The Storage API from SPAN — 2 operation(s) for storage.
  name: SPAN Storage API
  slug: span-io-storage-api
- baseURL: http://span-{serial-number}.local/api/v1
  baseurl_source: declared
  description: The Wifi API from SPAN — 2 operation(s) for wifi.
  name: SPAN Wifi API
  slug: span-io-wifi-api
artifact_total: 47
asyncapis:
- description: Publish/subscribe streaming API hosted directly on SPAN Panel using the Electrification Bus (eBus) integration framework and the Homie Convention for MQTT topic and payload structure. SPAN Panel hosts
  name: SPAN eBus MQTT API
  slug: span-ebus-asyncapi
collections:
- collection_type: open
  name: Span Auth API
  slug: open-span-io-auth-api
- collection_type: open
  name: Span Auth Circuits API
  slug: open-span-io-circuits-api
- collection_type: open
  name: Span Auth Islanding State API
  slug: open-span-io-islanding-state-api
- collection_type: open
  name: Span Auth Panel API
  slug: open-span-io-panel-api
- collection_type: open
  name: Span Auth Spaces API
  slug: open-span-io-spaces-api
- collection_type: open
  name: Span Auth Status API
  slug: open-span-io-status-api
- collection_type: open
  name: Span Auth Storage API
  slug: open-span-io-storage-api
- collection_type: open
  name: Span Auth Wifi API
  slug: open-span-io-wifi-api
- collection_type: open
  name: Span
  slug: open-span-rest-api
common:
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/spanio/SPAN-API-Client-Docs/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/span-io/agentic-access/span-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/span-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/span-io/security/span-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/span-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/span-io/security/span-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/span-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/span-io/authentication/span-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/span-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.span.io
- group: start
  title: ''
  type: Portal
  url: https://www.span.io
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/spanio/SPAN-API-Client-Docs
- group: docs
  title: ''
  type: Documentation
  url: https://opensource.span.io/span-panel/
- group: other
  title: ''
  type: Product
  url: https://www.span.io/smart-panel-product
- group: other
  title: ''
  type: Product
  url: https://www.span.io/products/main-32
- group: other
  title: ''
  type: Product
  url: https://www.span.io/drive
- group: other
  title: ''
  type: Product
  url: https://www.span.io/app
- group: other
  title: ''
  type: Product
  url: https://www.span.io/utilities
- group: company
  title: ''
  type: Blog
  url: https://www.span.io/blog
- group: other
  title: Introducing SPAN API and SPAN Home On-premise (Public Beta)
  type: AnnouncementPost
  url: https://www.span.io/blog/introducing-span-api-and-span-home-on-premise-public-beta
- group: operate
  title: ''
  type: Support
  url: https://support.span.io/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.span.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.span.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spanio
- group: other
  title: SPAN API Client Documentation
  type: Repository
  url: https://github.com/spanio/SPAN-API-Client-Docs
- group: operate
  title: SPAN API GitHub Discussions
  type: Forums
  url: https://github.com/spanio/SPAN-API-Client-Docs/discussions
- group: operate
  title: ''
  type: Issues
  url: https://github.com/spanio/SPAN-API-Client-Docs/issues
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/spanio/SPAN-API-Client-Docs/blob/main/CHANGELOG.md
- group: commercial
  title: MIT-0 (Docs and example code)
  type: License
  url: https://github.com/spanio/SPAN-API-Client-Docs/blob/main/LICENSE
- group: build
  title: span-panel-api (Python, community)
  type: SDKs
  url: https://github.com/SpanPanel/span-panel-api
- group: build
  title: Home Assistant Integration (community)
  type: SDKs
  url: https://github.com/SpanPanel/Span
- group: build
  title: SPAN Panel eBus Simulator (community)
  type: SDKs
  url: https://github.com/SpanPanel/simulator
- group: build
  title: SPAN reference scripts (span-discover, span-auth, span-curl, span-mqtt-pub, span-mqtt-sub, span-mdns-query)
  type: Tools
  url: https://github.com/spanio/SPAN-API-Client-Docs/tree/main/scripts
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/span_io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/span-io
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@span_io
- group: company
  title: ''
  type: Careers
  url: https://www.span.io/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.span.io/contact
- group: commercial
  href: https://artifacts.apis.io/span-io/plans/span-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/span-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/span-io/rate-limits/span-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/span-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/span-io/finops/span-io-finops.yml
  title: ''
  type: FinOps
  url: finops/span-io-finops.yml
- group: commercial
  href: https://artifacts.apis.io/span-io/terms/span-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/span-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/span-io/eligibility/span-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/span-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/span-io/ai-preferences/span-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/span-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/span-io/data-license/span-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/span-io-data-license.yml
created: '2026-05-25'
description: SPAN is a San Francisco-based home energy technology company building smart electrical panels that replace traditional residential breaker boxes with a software-defined, controllable, and metered panel. SPAN Panel provides whole-home real-time power and energy metering, per-circuit monitoring and remote relay control, grid/islanding state management for whole-home backup with solar and energy storage, EV charging coordination via SPAN Drive, and a mobile app for energy management. As of the SPAN Panel firmware r202603 release (Q1 2026), SPAN exposes a public-beta on-premise SPAN API for software integrations between SPAN Panel and other devices on the home Local Area Network. The SPAN API is a real, documented HTTP + MQTT/Homie surface that runs directly on the panel — there is no cloud-hosted developer endpoint. The REST surface provides authentication, system status, Wi-Fi setup, panel state, per-circuit control, panel grid relay, energy storage state-of-energy, and emergency
  reconnect operations. The publish/subscribe surface uses the Electrification Bus (eBus) framework and Homie Convention over MQTT for streaming real-time panel state, per-circuit telemetry, and control of relays. SPAN API is licensed for personal, non-commercial use under MIT-0 for docs and example code; commercial / fleet use requires the separately licensed SPAN Fleet Manager.
features:
- SPAN Panel — software-defined smart electrical panel replacing traditional residential breaker boxes
- Whole-home and per-circuit real-time power and energy metering
- Per-circuit remote relay control with named circuits and priority groups
- Grid / islanding state management for whole-home backup with solar and energy storage
- SPAN Drive — integrated Level 2 EV charging coordinated with the panel
- SPAN Home mobile and on-premise apps for energy management and monitoring
- On-premise SPAN API hosted on the panel — REST + MQTT, LAN-only, no cloud
- HTTP Bearer JWT authentication minted by the panel and bound to a named API client
- REST resources for circuits, panel state, panel grid relay, panel meter and power, islanding state, energy storage SoE and nice-to-have thresholds, Wi-Fi scan/connect, system status, emergency reconnect
- MQTT pub/sub via the Electrification Bus (eBus) framework using the Homie Convention
- mDNS-advertised local discovery (`_span._tcp`, `_span-api._tcp`, `_mqtt._tcp`) for zero-config integration
- JSON Schema for Homie device descriptions and mDNS service records
- Reference shell + Python scripts (span-discover, span-auth, span-curl, span-mqtt-sub, span-mdns-query)
- Public beta — initial firmware r202603 for SPAN Panel MAIN 32, rolling out to MAIN 16 / MLO 24 / MAIN 40 / MLO 48 in H2 2026
- Commercial / fleet integrations served separately via SPAN Fleet Manager licensing
- SPAN Utilities — distributed energy resource (DER) management platform for utility partners
finops:
- has_sources: false
  method: generated
  name: SPAN Finops
  primary_unit: ''
  service_category: ''
  slug: span-io-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/span-io.png
json_schemas:
- name: Span Homie
  property_count: 0
  slug: span-homie
- name: Span Mdns Services
  property_count: 0
  slug: span-mdns-services
jsonld:
- class_count: 18
  name: Span Context
  property_count: 5
  slug: span-context
layout: provider
modified: '2026-05-25'
name: SPAN
nav: Providers
network: true
overview: 'SPAN publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including eBus MQTT API, Auth API, Circuits API, and 6 more. Tagged areas include Energy, Home Energy, Electrification, Smart Panel, and Electrical Panel.


  The SPAN catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  SPAN''s developer surface includes authentication, developer portal, documentation, engineering blog, support, changelog, tooling, and 34 more developer resources.'
plans:
- name: SPAN Plans Pricing
  plan_count: 3
  slug: span-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: SPAN Rate Limits
  slug: span-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: SPAN — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: span-io-asyncapi-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: SPAN API Rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: span-io-rules
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 13.2
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.39
  coverage:
    artifact_dirs: 25
    catalog_earned: 52.9
    catalog_earned_first_party: 0.0
    catalog_gap: 62.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 56.9
    developer_ergonomics: 51.2
    discoverability: 57.1
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 41.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/span-io/span-io-2026-06-20T194242.png
security:
- kind: authentication
  name: SPAN Authentication
  slug: span-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SPAN Domain Security
  slug: span-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: SPAN Vulnerability Disclosure
  slug: span-io-vulnerability-disclosure
  summary_line: no policy recorded
slug: span-io
tags:
- Energy
- Home Energy
- Electrification
- Smart Panel
- Electrical Panel
- Home Automation
- Solar
- Energy Storage
- EV Charging
- Grid
- Islanding
- Backup Power
- Demand Response
- IoT
- MQTT
- Homie
- Electrification Bus
- On-Premises
- Real-Time
website: https://www.span.io
---
