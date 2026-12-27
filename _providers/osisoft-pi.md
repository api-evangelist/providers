---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 28.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: OSIsoft PI System Agentic Access
  operation_count: 12
  slug: osisoft-pi-agentic-access
  summary_line: 12 operations · 1 acting
api_count: 1
apis:
- description: AVEVA CONNECT (formerly AVEVA Data Hub / OSIsoft Cloud Services) provides cloud-native REST APIs for industrial time-series data management, data views, event data, and secure cloud-based data sharing
  name: AVEVA CONNECT Data Services API
  slug: aveva-connect-api
- description: OSIsoft PI Asset Framework SDK (AF SDK) is a .NET client library for programmatic access to the PI System asset hierarchy, time-series data, and event frames from on-premises PI servers.
  name: OSIsoft PI AF SDK
  slug: pi-af-sdk
- baseURL: https://piwebapi.example.com/piwebapi
  baseurl_source: declared
  description: Asset Framework server navigation
  name: osisoft-pi AssetServers API
  slug: osisoft-pi-assetservers-api
- baseURL: https://piwebapi.example.com/piwebapi
  baseurl_source: declared
  description: AF attribute management
  name: osisoft-pi Attributes API
  slug: osisoft-pi-attributes-api
- baseURL: https://piwebapi.example.com/piwebapi
  baseurl_source: declared
  description: PI Data Archive server management
  name: osisoft-pi DataServers API
  slug: osisoft-pi-dataservers-api
- baseURL: https://piwebapi.example.com/piwebapi
  baseurl_source: declared
  description: AF element management
  name: osisoft-pi Elements API
  slug: osisoft-pi-elements-api
- baseURL: https://piwebapi.example.com/piwebapi
  baseurl_source: declared
  description: Event frame query and management
  name: osisoft-pi EventFrames API
  slug: osisoft-pi-eventframes-api
- baseURL: https://piwebapi.example.com/piwebapi
  baseurl_source: declared
  description: PI point (tag) management and data
  name: osisoft-pi PIPoints API
  slug: osisoft-pi-pipoints-api
- baseURL: https://piwebapi.example.com/piwebapi
  baseurl_source: declared
  description: Time-series data streams
  name: osisoft-pi Streams API
  slug: osisoft-pi-streams-api
- baseURL: https://api.aveva.com
  baseurl_source: declared
  description: Batch and parallel request execution
  name: OSIsoft PI System Batch Requests API
  slug: osisoft-pi-batch-requests-api
artifact_total: 31
collections:
- collection_type: open
  name: OSIsoft PI Web AssetServers API
  slug: open-osisoft-pi-assetservers-api
- collection_type: open
  name: OSIsoft PI Web AssetServers Attributes API
  slug: open-osisoft-pi-attributes-api
- collection_type: open
  name: OSIsoft PI Web AssetServers BatchRequests API
  slug: open-osisoft-pi-batchrequests-api
- collection_type: open
  name: OSIsoft PI Web AssetServers DataServers API
  slug: open-osisoft-pi-dataservers-api
- collection_type: open
  name: OSIsoft PI Web AssetServers Elements API
  slug: open-osisoft-pi-elements-api
- collection_type: open
  name: OSIsoft PI Web AssetServers EventFrames API
  slug: open-osisoft-pi-eventframes-api
- collection_type: open
  name: OSIsoft PI Web AssetServers PIPoints API
  slug: open-osisoft-pi-pipoints-api
- collection_type: open
  name: OSIsoft PI Web AssetServers Streams API
  slug: open-osisoft-pi-streams-api
- collection_type: open
  name: OSIsoft PI Web API
  slug: open-osisoft-pi-web-api
common:
- group: other
  href: https://artifacts.apis.io/osisoft-pi/capabilities/osisoft-pi-capability-edges.yml
  title: OSIsoft PI System Business Capability Map
  type: CapabilityMap
  url: capabilities/osisoft-pi-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/osisoft-pi/plans/osisoft-pi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/osisoft-pi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/osisoft-pi/rate-limits/osisoft-pi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/osisoft-pi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/osisoft-pi/finops/osisoft-pi-finops.yml
  title: ''
  type: FinOps
  url: finops/osisoft-pi-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.aveva.com/en/solutions/engineering/
- group: agent
  href: https://artifacts.apis.io/osisoft-pi/agentic-access/osisoft-pi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/osisoft-pi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/osisoft-pi/security/osisoft-pi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/osisoft-pi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/osisoft-pi/security/osisoft-pi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/osisoft-pi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/osisoft-pi/security/osisoft-pi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/osisoft-pi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/osisoft-pi/authentication/osisoft-pi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/osisoft-pi-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/osisoft
- group: start
  title: ''
  type: Portal
  url: https://docs.aveva.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aveva.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aveva.com/bundle/pi-web-api-getting-started
- group: company
  title: ''
  type: Website
  url: https://www.aveva.com/
- group: operate
  title: ''
  type: Support
  url: https://softwaresupport.aveva.com/
- group: operate
  title: ''
  type: Support
  url: https://community.aveva.com/
- group: docs
  title: ''
  type: Documentation
  url: https://learningacademy.aveva.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aveva
- group: build
  title: ''
  type: SDKs
  url: https://github.com/aveva
- group: docs
  href: https://artifacts.apis.io/osisoft-pi/openapi/_original/osisoft-pi-web-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/osisoft-pi-web-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/osisoft-pi/json-schema/osisoft-pi-point-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/osisoft-pi-point-schema.json
- group: docs
  href: https://artifacts.apis.io/osisoft-pi/json-schema/osisoft-pi-timed-value-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/osisoft-pi-timed-value-schema.json
- group: design
  href: https://artifacts.apis.io/osisoft-pi/json-ld/osisoft-pi-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/osisoft-pi-context.jsonld
description: OSIsoft PI System is a real-time data management platform used by industrial organizations to capture, analyze, and visualize operational data from sensors, devices, and applications.
finops:
- has_sources: true
  method: generated
  name: OSIsoft PI System Finops
  primary_unit: ''
  service_category: Industrial Software
  slug: osisoft-pi-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/osisoft-pi.png
json_schemas:
- name: OSIsoft PI Point
  property_count: 22
  slug: osisoft-pi-point
- name: OSIsoft PI Timed Value
  property_count: 7
  slug: osisoft-pi-timed-value
jsonld:
- class_count: 0
  name: Osisoft Pi Context
  property_count: 23
  slug: osisoft-pi-context
layout: provider
modified: '2026-10-06'
name: OSIsoft PI System
nav: Providers
network: true
overview: 'OSIsoft PI System publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including osisoft-pi AssetServers API, osisoft-pi Attributes API, osisoft-pi DataServers API, and 7 more. Tagged areas include Manufacturing, Cloud, IoT, and Time Series.


  The OSIsoft PI System catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OSIsoft PI System''s developer surface includes engineering blog, authentication, developer portal, documentation, getting-started guide, support, and 18 more developer resources.'
plans:
- name: OSIsoft PI System Plans Pricing
  plan_count: 1
  slug: osisoft-pi-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: OSIsoft PI System Rate Limits
  slug: osisoft-pi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: OSIsoft PI System — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: osisoft-pi-jsonschema-spectral-rules
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.72
  coverage:
    artifact_dirs: 19
    catalog_earned: 42.3
    catalog_earned_first_party: 0.0
    catalog_gap: 72.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 9.8
    contract_quality: 59.0
    developer_ergonomics: 72.1
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 41.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/osisoft-pi/osisoft-pi-2026-06-20T191219.png
security:
- kind: authentication
  name: OSIsoft PI System Authentication
  slug: osisoft-pi-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: OSIsoft PI System Domain Security
  slug: osisoft-pi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OSIsoft PI System Vulnerability Disclosure
  slug: osisoft-pi-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: OSIsoft PI System Trust Center
  slug: osisoft-pi-trust-center
  summary_line: trust center published
slug: osisoft-pi
tags:
- Manufacturing
- Cloud
- IoT
- Time Series
website: https://www.aveva.com/
---
