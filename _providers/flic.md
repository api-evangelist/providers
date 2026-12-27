---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
asyncapis:
- description: ''
  name: Flic Cloud Buttons Webhooks
  slug: flic-cloud-buttons-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://flic.io/feed
- group: company
  title: ''
  type: Website
  url: https://flic.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://flic.io/flic-hub-sdk
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/50ButtonsEach/flic2-documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://flic.io/start
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/50ButtonsEach
- group: operate
  title: ''
  type: Support
  url: https://community.flic.io/
- group: company
  title: ''
  type: Blog
  url: https://flic.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://flic.io/shop
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flic.io/privacy-policy
- group: build
  href: https://artifacts.apis.io/flic/packages/flic-packages.yml
  title: ''
  type: Packages
  url: packages/flic-packages.yml
- group: build
  href: https://artifacts.apis.io/flic/packages/flic-packages.yml
  title: ''
  type: SDKs
  url: packages/flic-packages.yml
- group: design
  href: https://artifacts.apis.io/flic/asyncapi/flic-cloud-buttons-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/flic-cloud-buttons-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/flic/authentication/flic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flic-authentication.yml
- group: design
  href: https://artifacts.apis.io/flic/conformance/flic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flic-conformance.yml
- group: auth
  href: https://artifacts.apis.io/flic/security/flic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flic-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/flic/llms/flic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flic-llms.txt
- group: other
  href: https://artifacts.apis.io/flic/privacy/flic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flic-privacy-policy.yml
created: '2026-07-17'
description: 'Flic (Shortcut Labs) makes wireless smart buttons and dials — the Flic Button, Flic Twist, Flic Duo, and the Flic Hub — that let people control smart-home devices, lights, music, and cloud services with a single press. Its developer surface is SDK- and protocol-centric rather than a REST API: first-party flic2lib SDKs for iOS, Android, C, Linux, and Windows implement the open Flic 2 Bluetooth protocol, the Flic Hub SDK runs JavaScript modules (MQTT, OSC) on the hub, and "Cloud Buttons" deliver physical button presses to any HTTP endpoint as a signed-JWT webhook. Flic is backed by 500 Global and lists 1,000+ compatible devices and services across smart home, healthcare, retail, hospitality, and logistics.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flic.png
layout: provider
modified: '2026-10-06'
name: Flic
nav: Providers
network: true
overview: 'Flic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Buttons, IoT, Smart Home, and Bluetooth.


  The Flic catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Flic''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, authentication, and 12 more developer resources.'
random_paper: 14
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 32.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.95
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 32.9
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flic/flic-2026-07-25T214752.png
security:
- kind: authentication
  name: Flic Authentication
  slug: flic-authentication
  summary_line: jwt-signed-webhook/ble-pairing · 2 schemes
- kind: domain-security
  name: Flic Domain Security
  slug: flic-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flic
tags:
- Company
- Smart Buttons
- IoT
- Smart Home
- Bluetooth
- Webhook
- SDK
- Hardware
website: https://flic.io
---
