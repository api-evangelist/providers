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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 6.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The ANELLO device interface: an ASCII sentence protocol (#APIMU, #APIM1, #APGPS, #APHDG, #APINS, #APAHRS output; #APCFG, #APVEH, #APODO, #APPNG, #APECH, #APRST input) plus an RTCM 10403 binary framing'
  name: ANELLO Device Messaging Protocol
  slug: anello-device-messaging-protocol
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.anellophotonics.com/blog?format=rss
- group: auth
  href: https://artifacts.apis.io/anello-photonics/security/anello-photonics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anello-photonics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.anellophotonics.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs-a1.readthedocs.io/en/latest/
- group: docs
  title: ''
  type: Documentation
  url: https://docs-a1.readthedocs.io/en/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://docs-a1.readthedocs.io/en/latest/communication_messaging.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs-a1.readthedocs.io/en/latest/getting_started_quick.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Anello-Photonics
- group: company
  title: ''
  type: Blog
  url: https://www.anellophotonics.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.anellophotonics.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anellophotonics.com/privacy-policy
- group: other
  title: ''
  type: Downloads
  url: https://www.anellophotonics.com/downloads
- group: agent
  href: https://artifacts.apis.io/anello-photonics/llms/anello-photonics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anello-photonics-llms.txt
- group: build
  href: https://artifacts.apis.io/anello-photonics/packages/anello-photonics-packages.yml
  title: ''
  type: Packages
  url: packages/anello-photonics-packages.yml
- group: build
  href: https://artifacts.apis.io/anello-photonics/packages/anello-photonics-packages.yml
  title: ''
  type: SDKs
  url: packages/anello-photonics-packages.yml
- group: build
  href: https://artifacts.apis.io/anello-photonics/cli/anello-photonics-cli.yml
  title: ''
  type: CLI
  url: cli/anello-photonics-cli.yml
- group: design
  href: https://artifacts.apis.io/anello-photonics/conventions/anello-photonics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anello-photonics-conventions.yml
- group: design
  href: https://artifacts.apis.io/anello-photonics/errors/anello-photonics-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/anello-photonics-error-codes.yml
- group: design
  href: https://artifacts.apis.io/anello-photonics/data-model/anello-photonics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anello-photonics-data-model.yml
- group: design
  href: https://artifacts.apis.io/anello-photonics/conformance/anello-photonics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anello-photonics-conformance.yml
- group: design
  href: https://artifacts.apis.io/anello-photonics/lifecycle/anello-photonics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/anello-photonics-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/anello-photonics/changelog/anello-photonics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/anello-photonics-changelog.yml
- group: other
  href: https://artifacts.apis.io/anello-photonics/ros/anello-photonics-ros-interfaces.yml
  title: ''
  type: ROSInterface
  url: ros/anello-photonics-ros-interfaces.yml
- group: other
  href: https://artifacts.apis.io/anello-photonics/privacy/anello-photonics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anello-photonics-privacy-policy.yml
created: '2026-08-06'
description: 'ANELLO Photonics is a Santa Clara, California company building solid-state, high-precision inertial navigation and sensing products for positioning, navigation and orientation when GNSS is jammed, spoofed, blocked or otherwise unavailable. Its products are powered by SiPhOG (Silicon Photonics Optical Gyroscope), a chip-scale optical gyroscope built on standard semiconductor processes. The developer surface is an embedded one rather than a web API: ANELLO Ground INS, Ground IMU, Maritime INS, Aerial INS, X3 IMU and the Evaluation Kit expose a documented ASCII and RTCM-binary message protocol over RS-232 serial, USB-C and UDP/Ethernet, with a public developer manual, a first-party Python configuration and logging tool, a ROS/ROS2 driver that publishes machine-readable .msg/.srv interface definitions, and PX4/ArduPilot and MAVLink integrations.'
image: https://static1.squarespace.com/static/60404157b68a5453a865f98e/t/6a2742eefb5f0723d0178a9c/1624159401076/social.png?format=1500w
layout: provider
modified: '2026-10-06'
name: ANELLO Photonics
nav: Providers
network: true
overview: 'ANELLO Photonics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Inertial Navigation, Optical Gyroscope, Silicon Photonics, and GNSS.


  ANELLO Photonics'' developer surface includes documentation, API reference, getting-started guide, engineering blog, support, CLI, changelog, and 17 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 25.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.07
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 25.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anello-photonics/anello-photonics-2026-08-07T161404.png
security:
- kind: domain-security
  name: ANELLO Photonics Domain Security
  slug: anello-photonics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: anello-photonics
tags:
- Company
- Inertial Navigation
- Optical Gyroscope
- Silicon Photonics
- GNSS
- GPS-Denied Navigation
- Sensors
- Robotics
- Defense
- Autonomous Vehicles
- Embedded Systems
- IMU
website: https://www.anellophotonics.com/
---
