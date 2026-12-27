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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: Real-Time Data Exchange is Universal Robots' synchronous binary TCP protocol on port 30004 that lets external applications stream robot state at the controller's 500 Hz cycle (e-Series) or 125 Hz cycl
  name: Universal Robots Real-Time Data Exchange (RTDE)
  slug: rtde
- description: Plain-text TCP command interface on port 29999 used to power on/off the robot, load and play programs, query safety state, and manage installations. Dashboard Server is the easiest remote-control entr
  name: Universal Robots Dashboard Server
  slug: dashboard-server
- description: Streaming binary interface on ports 30001 (Primary, 10 Hz) and 30002 (Secondary, 10 Hz) that emits robot state and configuration messages and accepts URScript programs and commands. The Primary interf
  name: Universal Robots Primary and Secondary Client Interface
  slug: primary-secondary-client-interface
- description: URScript is Universal Robots' purpose-built scripting language for cobot motion, I/O, and process control. URScript programs can be authored in PolyScope, streamed over the Secondary Client Interface,
  name: URScript
  slug: urscript
- description: The URCap SDK is the Java-based extension framework for PolyScope 5 that powers Universal Robots' UR+ ecosystem. URCaps add program nodes, installation screens, daemons, and driver contributions (grip
  name: URCap SDK (PolyScope 5)
  slug: urcap-sdk
- description: The PolyScope X URCap SDK is the TypeScript/HTML extension framework for Universal Robots' next-generation PolyScope X teach-pendant operating system that ships on UR15/UR20/UR30 and newer cobots. Pol
  name: PolyScope X URCap SDK
  slug: polyscopex-urcap-sdk
- description: Binary state interface on port 30003 emitting robot state at the 125 Hz / 500 Hz controller cycle. Predates RTDE and is still supported for low-latency one-way state streaming; new integrations should
  name: Universal Robots Real-Time Interface
  slug: realtime-interface
artifact_total: 9
common:
- group: company
  title: ''
  type: Blog
  url: https://www.universal-robots.com/blog/
- group: other
  title: Teradyne
  type: ParentCompany
  url: https://apis.io/providers/teradyne/
- group: auth
  href: https://artifacts.apis.io/universal-robots/security/universal-robots-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/universal-robots-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.universal-robots.com/
- group: other
  title: ''
  type: DeveloperSuite
  url: https://www.universal-robots.com/products/ur-developer-suite/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.universal-robots.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/UniversalRobots
- group: operate
  title: ''
  type: Forums
  url: https://forum.universal-robots.com/
- group: other
  title: ''
  type: Marketplace
  url: https://www.universal-robots.com/plus/
- group: learn
  title: ''
  type: Academy
  url: https://academy.universal-robots.com/
- group: start
  title: ''
  type: PartnerPortal
  url: https://partners.universal-robots.com/
- group: operate
  title: ''
  type: Support
  url: https://www.universal-robots.com/support/
- group: other
  title: ''
  type: Downloads
  url: https://www.universal-robots.com/download/
- group: other
  title: ''
  type: Products
  url: https://www.universal-robots.com/products/
- group: company
  title: ''
  type: About
  url: https://www.universal-robots.com/about-universal-robots/
- group: company
  title: ''
  type: Newsroom
  url: https://www.universal-robots.com/news-centre/
- group: company
  title: ''
  type: Careers
  url: https://www.universal-robots.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.universal-robots.com/contact/
- group: other
  title: ''
  type: Parent
  url: https://www.teradyne.com/
- group: other
  title: ''
  type: Sibling
  url: https://www.mobile-industrial-robots.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/universal-robots/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/UniversalRobots
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/universal_robot
created: '2026-05-25'
description: 'Universal Robots is a Danish collaborative-robot (cobot) manufacturer headquartered in Odense, Denmark, founded in 2005 by Esben Østergaard, Kasper Støy, and Kristian Kassow, and acquired by Teradyne in 2015 for USD 285 million. Universal Robots is the market leader in cobots, with more than 100,000 units sold worldwide and a 40–50% share of the global collaborative-robot market. The company ships two product generations — the e-Series (UR3e, UR7e, UR12e, UR16e) and the newer high-payload UR series (UR8 Long, UR15, UR18, UR20, UR30) — running the PolyScope 5 teach-pendant software stack and the next-generation PolyScope X platform. Universal Robots is unusual among industrial-robot vendors in publishing an extensive open developer surface: the C++ Universal_Robots_Client_Library, the Universal_Robots_ROS_Driver and Universal_Robots_ROS2_Driver, the RTDE Python Client Library, the Universal_Robots_Isaac_Driver for NVIDIA Isaac, the URCap SDK (PolyScope 5 Java) and PolyScopeX
  URCap SDK (TypeScript/HTML), and the URScript language. The wire-level protocols — Real-Time Data Exchange (RTDE), Dashboard Server, Primary/Secondary Client Interface, Reverse/Trajectory interfaces, XML-RPC, and the Tool Communication forwarder — are all documented and externally addressable over TCP, making UR cobots first-class citizens in third-party automation stacks, ROS/ROS 2, MoveIt, Isaac Sim, and the UR+ ecosystem (500+ certified end-effectors, vision systems, and URCap software extensions on universal-robots.com/plus). Universal Robots does not publish a public HTTP/REST API or OpenAPI specification — all programmatic access is via the documented socket protocols and SDKs.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/universal-robots.png
jsonld:
- class_count: 6
  name: Universal Robots Context
  property_count: 29
  slug: universal-robots-context
layout: provider
modified: '2026-10-06'
name: Universal Robots
nav: Providers
network: true
overview: 'Universal Robots is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Collaborative Robots, Cobots, Industrial Automation, and Manufacturing.


  The Universal Robots catalog on APIs.io includes 1 JSON-LD context.


  Universal Robots'' developer surface includes engineering blog, documentation, GitHub presence, academy / training, support, YouTube channel, and 17 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 17.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.05
  coverage:
    artifact_dirs: 8
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 17.5
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 17.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/universal-robots/universal-robots-2026-06-20T200111.png
security:
- kind: domain-security
  name: Universal Robots Domain Security
  slug: universal-robots-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: universal-robots
tags:
- Robotics
- Collaborative Robots
- Cobots
- Industrial Automation
- Manufacturing
- Poly Scope
- PolyScopeX
- URCaps
- URScript
- RTDE
- ROS
- ROS 2
- Teradyne
- Danish
- Hardware
website: https://www.universal-robots.com/
---
