---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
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
    event_surface_described: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 99
  human_in_the_loop: 0
  name: flespi Agentic Access
  operation_count: 180
  slug: flespi-agentic-access
  summary_line: 180 operations · 99 acting
api_count: 1
apis:
- baseURL: https://flespi.io/gw
  baseurl_source: declared
  description: Assets are virtual entities in flespi that represent physical objects or resources that can be monitored by different tracking devices over time. An asset maintains a historical record of its associat
  name: flespi Assets API
  slug: flespi-assets-api
- baseURL: https://flespi.io/gw
  baseurl_source: declared
  description: 'API for [flespi analytics](https://flespi.com/kb/analytics-reports-and-events-engine) management. The API allows you to define the rules for how to split messages stored by devices into intervals and '
  name: flespi Calculators API
  slug: flespi-calculators-api
- baseURL: https://flespi.io/gw
  baseurl_source: declared
  description: Changelog posts of the flespi telematics hub system and related applications. To stay current with telematics hub updates, subscribe to 'flespi/message/gw/changelog' MQTT topic delivering any new post
  name: flespi Changelog API
  slug: flespi-changelog-api
- baseURL: https://flespi.io/gw
  baseurl_source: declared
  description: '[Channel](https://flespi.com/kb/channel-entry-point-to-gateway) is a protocol-specific entry point for tracking devices to the [flespi telematics hub](https://flespi.com). Configured channel starts to'
  name: flespi Channels API
  slug: flespi-channels-api
- baseURL: https://flespi.io/gw
  baseurl_source: declared
  description: '[Registered device](https://flespi.com/kb/device-virtual-instance-of-real-tracker) represents an IoT or telematics tracking equipment capable of sending messages to the [channel](https://flespi.com/kb'
  name: flespi Devices API
  slug: flespi-devices-api
- baseURL: https://flespi.io/gw
  baseurl_source: declared
  description: Geofences allow you to enhance your telematics solution by incorporating geocoding functionality. A geofence is an independent entity characterized by **id, name, geometry (which can be a polygon, cir
  name: flespi Geofences API
  slug: flespi-geofences-api
- baseURL: https://flespi.io/gw
  baseurl_source: declared
  description: '[Groups](https://flespi.com/kb/groups-organize-devices-and-simplify-mass-assignments) help to organize of [flespi devices](https://flespi.com/kb/device-virtual-instance-of-real-tracker) and provide au'
  name: flespi Groups API
  slug: flespi-groups-api
- baseURL: https://flespi.io/gw
  baseurl_source: declared
  description: API to manage modems. [Modem](https://flespi.com/kb/modem-instance-to-send-sms) can be used to send commands as SMS messages to devices. Depending on the modem type some modems require ICCID to be spe
  name: flespi Modems API
  slug: flespi-modems-api
- baseURL: https://flespi.io/gw
  baseurl_source: declared
  description: '[Plugins](https://flespi.com/kb/plugins-functionality-extensions-for-flespi-devices) are the key instance in flespi responsible for the transformation of the message received by the device during its '
  name: flespi Plugins API
  slug: flespi-plugins-api
- baseURL: https://flespi.io/gw
  baseurl_source: declared
  description: 'Full [list of available channel protocols](https://flespi.com/protocols) you can find by the link. A [channel](https://flespi.com/kb/channel-entry-point-to-gateway) protocol defines the way a channel '
  name: flespi Protocols API
  slug: flespi-protocols-api
- baseURL: https://flespi.io/gw
  baseurl_source: declared
  description: '[Streams](https://flespi.com/kb/stream-forward-data-from-gateway) push messages into third-party platforms via different protocols. It is possible to subscribe a stream to incoming [messages](https://'
  name: flespi Streams API
  slug: flespi-streams-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/flespi/capabilities/flespi-capability-edges.yml
  title: flespi Business Capability Map
  type: CapabilityMap
  url: capabilities/flespi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/flespi/agentic-access/flespi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flespi-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/flespi/plans/flespi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flespi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flespi/rules/flespi-rules.yml
  title: ''
  type: Spectral
  url: rules/flespi-rules.yml
- group: design
  href: https://artifacts.apis.io/flespi/vocabulary/flespi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flespi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flespi/data-model/flespi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flespi-data-model.yml
- group: design
  href: https://artifacts.apis.io/flespi/errors/flespi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flespi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flespi/conformance/flespi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flespi-conformance.yml
- group: other
  href: https://artifacts.apis.io/flespi/hosts/flespi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flespi-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flespi.com/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://flespi.com/status
- group: start
  title: ''
  type: SignUp
  url: https://flespi.com/blog/register-telemetry-data-from-iridium-device
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flespi-software
- group: auth
  href: https://artifacts.apis.io/flespi/authentication/flespi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flespi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flespi/security/flespi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flespi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flespi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://flespi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://flespi.com/rest-api
- group: commercial
  title: ''
  type: Pricing
  url: https://flespi.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flespi.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://flespi.com/blog
- group: operate
  title: ''
  type: Support
  url: https://flespi.com/support
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/flespi-software/skills
created: '2026-11-15'
description: flespi, part of Gurtam, provides a universal telematics gateway, parser and API platform for IoT and vehicle data. It offers raw data ingestion, transformation, real‑time analytics, video telematics, device management, MQTT broker, and a comprehensive REST API for developers to integrate and scale connected solutions.
image: https://flespi.com/images/icons/fl.png
layout: provider
modified: '2026-11-15'
name: flespi
nav: Providers
network: true
overview: 'flespi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Assets API, Calculators API, Changelog API, and 8 more. Tagged areas include Telematics, IoT, Data Ingestion, and Real-Time Analytics.


  The flespi catalog on APIs.io includes 1 Spectral governance ruleset.


  flespi''s developer surface includes signup flow, authentication, documentation, API reference, pricing, engineering blog, support, and 16 more developer resources.'
plans:
- name: flespi Plans Pricing
  plan_count: 5
  slug: flespi-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: flespi API Rules
  rule_count: 34
  severity_counts:
    error: 24
    hint: 0
    info: 2
    warn: 8
  slug: flespi-rules
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.5
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.4
    developer_ergonomics: 41.2
    discoverability: 57.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flespi/flespi-2026-12-08T205855.png
security:
- kind: authentication
  name: flespi Authentication
  slug: flespi-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: flespi Domain Security
  slug: flespi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flespi
tags:
- Telematics
- IoT
- Data Ingestion
- Real-Time Analytics
website: https://flespi.com/
---
