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
    auth_clarity: false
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
  score: 16.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: OASIS Standard publish/subscribe messaging protocol for IoT and M2M communication. MQTT v5.0 defines the wire format and behavior of CONNECT, PUBLISH, SUBSCRIBE, UNSUBSCRIBE, PINGREQ, DISCONNECT and o
  name: MQTT Version 5.0 Protocol
  slug: protocol-v5
- description: Previous OASIS Standard version of MQTT, still widely deployed across IoT brokers, devices, and cloud platforms. MQTT 3.1.1 defines the publish/subscribe messaging semantics, QoS levels 0/1/2, retaine
  name: MQTT Version 3.1.1 Protocol
  slug: protocol-v3-1-1
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/mqtt/security/mqtt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mqtt-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mqtt
- group: company
  title: ''
  type: Website
  url: https://mqtt.org
- group: docs
  title: ''
  type: Specification
  url: https://mqtt.org/mqtt-specification/
- group: other
  title: ''
  type: OASIS Technical Committee
  url: https://www.oasis-open.org/committees/tc_home.php?wg_abbrev=mqtt
- group: other
  title: ''
  type: Software Listings
  url: https://mqtt.org/software/
- group: company
  title: ''
  type: Blog
  url: https://www.oasis-open.org/feed/
created: '2026-05-11'
description: 'MQTT (Message Queuing Telemetry Transport) is an OASIS-standard, lightweight publish/subscribe messaging transport protocol designed for constrained devices and low-bandwidth, high-latency, or unreliable networks, making it the de-facto messaging protocol for IoT and machine-to-machine (M2M) communication. MQTT is a protocol specification rather than a hosted API: clients connect over TCP/TLS (typically port 1883 or 8883) or WebSocket (8080/8081) to an MQTT broker (such as Mosquitto, HiveMQ, EMQX, or AWS IoT Core) and exchange CONNECT, PUBLISH, SUBSCRIBE, and other control packets defined by the standard. The current standard is MQTT Version 5.0 (OASIS Standard, 7 March 2019); MQTT 3.1.1 remains widely deployed.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mqtt.png
layout: provider
modified: '2026-09-16'
name: MQTT
nav: Providers
network: true
overview: 'MQTT is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Version 5.0 Protocol, and 1 more. Tagged areas include MQTT, Messaging, Publish Subscribe, IoT, and M2M.


  MQTT''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 14.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.58
  coverage:
    artifact_dirs: 5
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mqtt/mqtt-2026-06-20T185839.png
security:
- kind: domain-security
  name: MQTT Domain Security
  slug: mqtt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mqtt
tags:
- MQTT
- Messaging
- Publish Subscribe
- IoT
- M2M
- Protocol
- OASIS Standard
- Telemetry
- Machine-to-Machine
website: https://mqtt.org
---
