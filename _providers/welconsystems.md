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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Servo drive control library ("Servo Drive API - Serial, CAN, TCP/IP, Modbus TCP") distributed as downloadable x86/x64 packages (WCS_API_20250709.zip, WCS_API_20250709_x64.zip) with a PDF manual (WCS_A
  name: Welcon Systems WCS Drive API
  slug: welcon-systems-wcs-drive-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/welconsystems/hosts/welconsystems-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/welconsystems-hosts.yml
- group: build
  href: https://artifacts.apis.io/welconsystems/packages/welconsystems-packages.yml
  title: ''
  type: SDKs
  url: packages/welconsystems-packages.yml
- group: build
  href: https://artifacts.apis.io/welconsystems/packages/welconsystems-packages.yml
  title: ''
  type: Packages
  url: packages/welconsystems-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.welconsystems.com/bbs/register.php
- group: auth
  href: https://artifacts.apis.io/welconsystems/security/welconsystems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/welconsystems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.welconsystems.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.welconsystems.com/support/manuals/
- group: operate
  title: ''
  type: Support
  url: https://www.welconsystems.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.welconsystems.com/pr/information/
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/welconsystems
coverage:
  checked: '2026-12-25'
  detail: The only API Welcon publishes is the WCS Drive API, a native Serial/CAN/TCP-IP/Modbus TCP servo-drive library shipped as ZIP downloads with a PDF manual on its support library page; no OpenAPI, AsyncAPI, GraphQL, WSDL or .proto contract is published on www.welconsystems.com or partners.welconsystems.com.
  evidence:
  - status: 200
    url: https://www.welconsystems.com/support/manuals/4/?lang=en
  - status: 200
    url: https://www.welconsystems.com/support/manuals/?lang=en
  - status: 200
    url: https://www.welconsystems.com/
  reason: pdf-only-docs
  state: unreadable
created: '2026-12-25'
description: 'Welcon Systems Inc. (주식회사 웰콘시스템즈) is a South Korean manufacturer, headquartered in Ansan, Gyeonggi-do, that designs and produces DC servo drives for semiconductor equipment, robotics and industrial automation. Its product lines (Falcon, Kestrel, Swallow, Pixie, Merlin, Osprey, Eagle and Orbis series) cover multi-axis, single-axis, high-voltage, AGV/AMR wheel-drive and robot-joint-integrated drives, plus cables, accessories and custom circuit, mechanical and firmware design. Its support library distributes the WELSS configuration software, API manuals, EtherCAT ESI files, catalogs and technical documents. The company was surfaced via the API Evangelist harvest backlog (source: secondary-market).'
image: https://www.welconsystems.com/theme/basic/img/img_toplogo.png
layout: provider
modified: '2026-12-25'
name: Welcon Systems
nav: Providers
network: true
overview: 'Welcon Systems is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Servo Drives, Motion Control, Robotics, and Semiconductor Equipment.


  Welcon Systems'' developer surface includes signup flow, documentation, support, engineering blog, and 6 more developer resources.'
plans:
- name: Welcon Systems Plans Pricing
  plan_count: 0
  slug: welconsystems-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Welcon Systems Rate Limits
  slug: welconsystems-rate-limits
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 12.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.39
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Welcon Systems Domain Security
  slug: welconsystems-domain-security
  summary_line: TLSv1.3
slug: welconsystems
tags:
- Company
- Servo Drives
- Motion Control
- Robotics
- Semiconductor Equipment
- Industrial Automation
- South Korea
website: https://www.welconsystems.com/
---
