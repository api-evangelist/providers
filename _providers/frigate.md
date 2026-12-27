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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Frigate provides a RESTful API for managing cameras, recordings, and detections as documented in the configuration reference.
  name: Frigate API
  slug: frigate-api-2
- description: 'Frigate NVR API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-10-28); not the provider''s own document.'
  name: Frigate NVR API
  slug: frigate-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/frigate/capabilities/frigate-capability-edges.yml
  title: Frigate NVR Business Capability Map
  type: CapabilityMap
  url: capabilities/frigate-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/frigate/rules/frigate-rules.yml
  title: ''
  type: Spectral
  url: rules/frigate-rules.yml
- group: design
  href: https://artifacts.apis.io/frigate/json-ld/frigate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/frigate-context.jsonld
- group: design
  href: https://artifacts.apis.io/frigate/vocabulary/frigate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/frigate-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/frigate/data-model/frigate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/frigate-data-model.yml
- group: auth
  href: https://artifacts.apis.io/frigate/authentication/frigate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/frigate-authentication.yml
- group: design
  href: https://artifacts.apis.io/frigate/conformance/frigate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frigate-conformance.yml
- group: other
  href: https://artifacts.apis.io/frigate/hosts/frigate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frigate-hosts.yml
- group: other
  href: https://artifacts.apis.io/frigate/vendors/frigate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frigate-vendors.yml
- group: build
  href: https://artifacts.apis.io/frigate/packages/frigate-packages.yml
  title: ''
  type: SDKs
  url: packages/frigate-packages.yml
- group: build
  href: https://artifacts.apis.io/frigate/packages/frigate-packages.yml
  title: ''
  type: Packages
  url: packages/frigate-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/blakeblackshear/frigate/releases
- group: docs
  title: ''
  type: APIReference
  url: https://docs.frigate.video/configuration/advanced/reference
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.frigate-cn.video
- group: auth
  href: https://artifacts.apis.io/frigate/security/frigate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frigate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://frigate.video/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.frigate.video
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blakeblackshear/frigate
coverage:
  checked: '2026-10-28'
  detail: Documentation provides configuration reference but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://docs.frigate.video/configuration/advanced/reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Frigate NVR provides an open source network video recorder (NVR) that uses modern AI object detection to monitor security cameras. It integrates with popular camera platforms, offers a web UI, and supports real‑time alerts, recordings, and customizable zones. The project is community‑driven, with extensive documentation, Docker deployment options, and active development aimed at simplifying video surveillance for homes and businesses.
image: https://frigate.video/logo.png
json_schemas:
- name: PostApiLoginRequest
  property_count: 2
  slug: frigate-post-api-login-request
- name: PostApiMediaSyncResponse
  property_count: 1
  slug: frigate-post-api-media-sync-response
- name: PostExportCustomCameranameStartStarttimeEndEndtimeRequest
  property_count: 4
  slug: frigate-post-export-custom-cameraname-start-starttime-end-endtime-request
- name: PostExportCustomCameranameStartStarttimeEndEndtimeResponse
  property_count: 1
  slug: frigate-post-export-custom-cameraname-start-starttime-end-endtime-response
jsonld:
- class_count: 4
  name: Frigate Context
  property_count: 7
  slug: frigate-context
layout: provider
modified: '2026-10-28'
name: Frigate NVR
nav: Providers
network: true
overview: 'Frigate NVR is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Surveillance, Open Source, and Artificial Intelligence.


  The Frigate NVR catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Frigate NVR''s developer surface includes authentication, changelog, API reference, documentation, and 14 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Frigate NVR API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: frigate-rules
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 25.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.74
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 44.2
    discoverability: 57.1
    operational_transparency: 19.0
  previous_composite: 24.7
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
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frigate/frigate-2026-11-03T132345.png
security:
- kind: authentication
  name: Frigate NVR Authentication
  slug: frigate-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Frigate NVR Domain Security
  slug: frigate-domain-security
  summary_line: TLSv1.3 · DMARC
slug: frigate
tags:
- Company
- Video
- Surveillance
- Open Source
- Artificial Intelligence
website: https://frigate.video/
---
