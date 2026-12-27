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
api_count: 2
apis:
- description: Zebra Data Services provides cloud REST APIs for managing Zebra devices, printers, and scanners enrolled in the Zebra cloud. The API covers asset ownership service (AOS), cloud print via SendFileToPri
  name: Zebra Data Services API
  slug: zebra-data-services-api
- description: The Zebra IoT Connector (ZIOTC) provides a local deployment REST API for managing RFID reader configuration, tag data collection, and event streaming on Zebra fixed RFID readers. Enables integration o
  name: Zebra RFID IoT Connector REST API
  slug: zebra-rfid-iot-connector-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/zebra-technologies/security/zebra-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zebra-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zebra.com
- group: start
  title: ''
  type: Portal
  url: https://developer.zebra.com
- group: docs
  title: ''
  type: Documentation
  url: https://techdocs.zebra.com/
- group: company
  title: ''
  type: Blog
  url: https://www.zebra.com/us/en/blog.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ZebraDevs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zebra-technologies
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@ZebraTechnologies
- group: start
  title: ''
  type: Signup
  url: https://developer.zebra.com/
- group: company
  title: ''
  type: About
  url: https://www.zebra.com/us/en/about-zebra.html
- group: operate
  title: ''
  type: Support
  url: https://www.zebra.com/us/en/support-downloads.html
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/ZebraDevs/SWS-API_Linting_Ruleset/blob/7c42468b9859f2f1b160e9b589090b52f259bc58/.spectral.yml
created: '2026-06-05'
description: Zebra Technologies is a global leader in barcode printing, RFID, mobile computing, and machine vision solutions for manufacturing, warehousing, healthcare, and retail. The Zebra Developer Portal and TechDocs expose cloud REST APIs for printing, device management, barcode generation, RFID IoT connectivity, asset tracking, and label design, enabling integration of Zebra hardware into enterprise workflows and manufacturing operations systems.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zebra-technologies.png
jsonld:
- class_count: 36
  name: Zebra Technologies Context
  property_count: 8
  slug: zebra-technologies-context
layout: provider
modified: '2026-06-05'
name: Zebra Technologies
nav: Providers
network: true
overview: 'Zebra Technologies is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Manufacturing, RFID, Barcodes, Warehouse Automation, and IoT.


  The Zebra Technologies catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zebra Technologies'' developer surface includes developer portal, documentation, engineering blog, YouTube channel, signup flow, support, and 6 more developer resources.'
random_paper: 21
rules:
- authorship: provider
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Zebra Technologies — sws api linting ruleset rules
  rule_count: 24
  severity_counts:
    error: 25
    hint: 0
    info: 0
    warn: 6
  slug: zebra-technologies-sws-api-linting-ruleset-spectral-rules
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 26.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.91
  coverage:
    artifact_dirs: 9
    catalog_earned: 60.0
    catalog_earned_first_party: 15.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 45.5
    contract_quality: 12.7
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 24.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zebra-technologies/zebra-technologies-2026-06-20T201804.png
security:
- kind: domain-security
  name: Zebra Technologies Domain Security
  slug: zebra-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zebra-technologies
tags:
- Manufacturing
- RFID
- Barcodes
- Warehouse Automation
- IoT
- Industrial IoT
- Fortune 500
website: https://www.zebra.com
---
