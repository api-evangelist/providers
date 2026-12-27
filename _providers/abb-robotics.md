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
  score: 14.5
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Robot Web Services is the canonical REST/HTTP(S) API exposed by ABB OmniCore (RobotWare 7) and IRC5 controllers. It provides programmatic access to RAPID program data and execution, IO signals, motion
  name: ABB Robot Web Services (RWS)
  slug: robot-web-services
- description: WebSocket-based subscription service that pushes change events for subscribed RWS resources (IO signals, RAPID symbols, controller state, execution state, e-log, motion system). Clients open a subscri
  name: ABB Robot Web Services Subscriptions
  slug: robot-web-services-subscriptions
- description: The PC SDK is a .NET software development kit that lets system integrators, third parties, and end users build custom PC applications and RobotStudio Add-Ins that communicate with an ABB robot control
  name: ABB PC SDK
  slug: pc-sdk
- description: The RobotStudio SDK enables developers to build custom applications, Add-Ins, and SmartComponents that extend RobotStudio. The current version targets RobotStudio 2026 and is built on .NET 10. Used by
  name: ABB RobotStudio SDK
  slug: robotstudio-sdk
- description: ABB Robotics API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-06); not the provider's own document.
  name: ABB Robotics API
  slug: abb-robotics-api
artifact_total: 27
common:
- group: design
  href: https://artifacts.apis.io/abb-robotics/rules/abb-robotics-rules.yml
  title: ''
  type: Spectral
  url: rules/abb-robotics-rules.yml
- group: design
  href: https://artifacts.apis.io/abb-robotics/json-ld/abb-robotics-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/abb-robotics-context.jsonld
- group: design
  href: https://artifacts.apis.io/abb-robotics/vocabulary/abb-robotics-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/abb-robotics-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/abb-robotics/data-model/abb-robotics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/abb-robotics-data-model.yml
- group: operate
  href: https://artifacts.apis.io/abb-robotics/changelog/abb-robotics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/abb-robotics-changelog.yml
- group: design
  href: https://artifacts.apis.io/abb-robotics/conformance/abb-robotics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/abb-robotics-conformance.yml
- group: agent
  href: https://artifacts.apis.io/abb-robotics/llms/abb-robotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abb-robotics-llms.txt
- group: other
  href: https://artifacts.apis.io/abb-robotics/hosts/abb-robotics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/abb-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/abb-robotics/vendors/abb-robotics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/abb-robotics-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developercenter.robotstudio.com/api/pcsdk/articles/Introduction/GettingStarted.html
- group: auth
  href: https://artifacts.apis.io/abb-robotics/security/abb-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abb-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://global.abb/group/en/
- group: start
  title: ''
  type: Portal
  url: https://new.abb.com/products/robotics
- group: start
  title: ABB Developer Center
  type: Portal
  url: https://developercenter.robotstudio.com/
- group: docs
  title: ABB Developer Center - RWS
  type: Documentation
  url: https://developercenter.robotstudio.com/api/rwsApi/
- group: docs
  title: ABB Developer Center - PC SDK
  type: Documentation
  url: https://developercenter.robotstudio.com/api/pcsdk/
- group: docs
  title: ABB Developer Center - RobotStudio SDK
  type: Documentation
  url: https://developercenter.robotstudio.com/api/robotstudio/index.html
- group: operate
  title: ABB Robotics User Forums
  type: Forums
  url: https://forums.robotstudio.com/
- group: operate
  title: ABB Robotics Community
  type: Forums
  url: https://tech-community.robotics.abb.com/
- group: other
  title: OmniCore Controllers
  type: Product
  url: https://new.abb.com/products/robotics/controllers/omnicore
- group: other
  title: RobotStudio Suite
  type: Product
  url: https://new.abb.com/products/robotics/software-and-digital/robotstudio
- group: other
  title: RobotStudio Cloud
  type: Product
  url: https://new.abb.com/products/robotics/software-and-digital/robotstudio/robotstudio-cloud
- group: other
  title: Industrial Robots
  type: Product
  url: https://new.abb.com/products/robotics/industrial-robots
- group: other
  title: Collaborative Robots
  type: Product
  url: https://new.abb.com/products/robotics/collaborative-robots
- group: other
  title: Autonomous Mobile Robots
  type: Product
  url: https://new.abb.com/products/robotics/autonomous-mobile-robots
- group: other
  title: ''
  type: Downloads
  url: https://www.abb.com/global/en/areas/robotics/downloads
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ABB-Robotics
- group: build
  title: PC SDK
  type: SDKs
  url: https://developercenter.robotstudio.com/api/pcsdk/
- group: build
  title: RobotStudio SDK
  type: SDKs
  url: https://developercenter.robotstudio.com/api/robotstudio/index.html
- group: build
  title: abb_librws (ROS-Industrial C++)
  type: SDKs
  url: https://github.com/ros-industrial/abb_librws
- group: build
  title: abb_libegm (ROS-Industrial C++ EGM)
  type: SDKs
  url: https://github.com/ros-industrial/abb_libegm
- group: build
  title: abb_robot_client (Python)
  type: SDKs
  url: https://abb-robot-client.readthedocs.io/
- group: build
  title: A3br (AR/PLC library for RWS)
  type: SDKs
  url: https://github.com/loupeteam/A3br
- group: docs
  title: OmniCore Application Manual
  type: Documentation
  url: https://search.abb.com/library/Download.aspx?DocumentID=3HAC066554-001&LanguageCode=en&DocumentPartId=&Action=Launch
- group: docs
  title: OmniCore Robot User Documentation (RobotWare 7)
  type: Documentation
  url: https://search.abb.com/library/Download.aspx?DocumentID=3HAC065042-001&LanguageCode=en&DocumentPartId=&Action=Launch
- group: docs
  title: OmniCore Integrator Guide
  type: Documentation
  url: https://www.uzivatelskadokumentace.cz/Controllers/OmniCore/en/3HAC065037-001.pdf
- group: company
  title: ABB News Center
  type: Blog
  url: https://new.abb.com/news
- group: company
  title: ''
  type: Newsroom
  url: https://global.abb/group/en/media
- group: company
  title: ''
  type: Careers
  url: https://global.abb/group/en/careers
- group: company
  title: ''
  type: Investors
  url: https://global.abb/group/en/investors
- group: other
  title: ''
  type: Sustainability
  url: https://global.abb/group/en/sustainability
- group: commercial
  title: ABB Terms of Use
  type: TermsOfService
  url: https://global.abb/group/en/legal/general-terms-of-use
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ABBRobotics
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@ABBRobotics
coverage:
  checked: '2026-12-07'
  detail: Documentation is served as a JavaScript‑rendered site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://developercenter.robotstudio.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-25'
description: ABB Robotics is the robotics and discrete-automation business of ABB Ltd, the Swiss-Swedish multinational headquartered in Zurich, Switzerland. ABB was formed in 1988 from the merger of ASEA (Sweden) and Brown, Boveri & Cie (Switzerland), with ASEA's IRB 6 (1974) considered the world's first microprocessor-controlled industrial robot. ABB Robotics manufactures a broad portfolio of articulated industrial robots, collaborative robots (GoFa, SWIFTI, YuMi), delta robots (FlexPicker / IRB 360), painting and welding robots, and autonomous mobile robots, paired with the OmniCore family of controllers running RobotWare 7 and the RAPID programming language. The developer surface is anchored by Robot Web Services (RWS) — a RESTful HTTP/HTTPS API for IO, RAPID, motion, file service, controller, e-log, subscriptions over WebSockets, and user authentication — plus the PC SDK (.NET) for native controller applications and the RobotStudio SDK (.NET 10 / RobotStudio 2026) for building Add-Ins
  and SmartComponents. RobotStudio Cloud extends offline programming and simulation into a collaborative browser surface. ABB also boosts RobotStudio with NVIDIA Omniverse libraries for AI-driven simulation. The company sells robots, controllers, software licenses, and PowerPac add-ons; RobotStudio Basic is free, RobotStudio Premium is sold by annual subscription via local sales.
features:
- OmniCore controllers (C30, C90XT, V250XT, E10) running RobotWare 7 and RAPID
- IRC5 controllers (legacy installed base) supporting RWS 1.0
- Robot Web Services (RWS) — RESTful HTTP/HTTPS API with XML and JSON (HAL) representations
- RWS Subscriptions delivered over WebSockets for low-latency event streams
- PC SDK (.NET) for custom PC operator interfaces and RobotStudio Add-Ins
- RobotStudio SDK (.NET 10 / RobotStudio 2026) for Add-Ins and SmartComponents
- RobotStudio Cloud — browser-based collaborative offline programming
- NVIDIA Omniverse integration for AI-driven simulation in RobotStudio
- Externally Guided Motion (EGM, 689-1) for real-time external motion control
- PowerPacs for welding, picking, painting, machine tending, palletizing
- Collaborative robot families (GoFa, SWIFTI, YuMi) with integrated safety
- Delta robot IRB 360 FlexPicker for high-speed picking and packing
- Autonomous mobile robot (AMR) portfolio acquired via ASTI Mobile Robotics
- Digest authentication for RWS, with session cookies (ABBCX, http-session)
- Community ROS-Industrial drivers (abb_librws, abb_libegm) and Python (abb_robot_client)
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/abb-robotics.png
json_schemas:
- name: GetProgressProgreidResponse
  property_count: 2
  slug: abb-robotics-get-progress-progreid-response
- name: GetRwIosystemSignalsResponse
  property_count: 1
  slug: abb-robotics-get-rw-iosystem-signals-response
- name: PostCtrlBackupRequest
  property_count: 1
  slug: abb-robotics-post-ctrl-backup-request
- name: PostSubscriptionRequest
  property_count: 3
  slug: abb-robotics-post-subscription-request
jsonld:
- class_count: 7
  name: Abb Robotics Context
  property_count: 28
  slug: abb-robotics-context
layout: provider
modified: '2026-05-25'
name: ABB Robotics
nav: Providers
network: true
overview: 'ABB Robotics is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Industrial Robotics, Industrial Automation, Manufacturing, and Robot Controllers.


  The ABB Robotics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ABB Robotics'' developer surface includes changelog, getting-started guide, developer portal, documentation, engineering blog, YouTube channel, and 38 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: ABB Robotics API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: abb-robotics-rules
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 31.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.61
  coverage:
    artifact_dirs: 22
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 31.8
    contract_quality: 25.6
    developer_ergonomics: 48.8
    discoverability: 71.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 30.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
screenshot: https://apis.io/screenshots/abb-robotics/abb-robotics-2026-06-20T163109.png
security:
- kind: domain-security
  name: ABB Robotics Domain Security
  slug: abb-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: abb-robotics
tags:
- Robotics
- Industrial Robotics
- Industrial Automation
- Manufacturing
- Robot Controllers
- Omni Core
- Robot Studio
- RAPID
- Collaborative Robots
- Cobots
- Welding
- Painting
- Material Handling
- Picking and Packing
- Discrete Automation
- Robot Web Services
- REST
- WebSocket
website: https://global.abb/group/en/
---
