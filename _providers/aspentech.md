---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: AspenTech Agentic Access
  operation_count: 6
  slug: aspentech-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 1
apis:
- description: 'AspenTech provides process optimization and simulation software for energy, chemicals, and manufacturing industries. The aspenONE platform APIs enable access to process simulation models, performance '
  name: AspenTech Aspen ONE API
  slug: aspenone-api
- description: The AspenTech Inmation Simple Call Interface (SCI) API provides a simplified HTTP interface for communicating with the Inmation industrial data platform. Designed for straightforward read/write access
  name: AspenTech Inmation Simple Call Interface (SCI) API
  slug: inmation-sci-api
- baseURL: http://hostname:8002
  baseurl_source: declared
  description: Read and write process data points
  name: AspenTech Data API
  slug: aspentech-data-api
- baseURL: http://hostname:8002
  baseurl_source: declared
  description: Historical time-series data access
  name: AspenTech Historical API
  slug: aspentech-historical-api
- baseURL: http://hostname:8002
  baseurl_source: declared
  description: Configuration item management
  name: AspenTech Items API
  slug: aspentech-items-api
- baseURL: http://hostname:8002
  baseurl_source: declared
  description: System information and health
  name: AspenTech System API
  slug: aspentech-system-api
artifact_total: 32
collections:
- collection_type: open
  name: AspenTech Inmation Web Data API
  slug: open-aspentech-data-api
- collection_type: open
  name: AspenTech Inmation Web Data Historical API
  slug: open-aspentech-historical-api
- collection_type: open
  name: AspenTech Inmation Web API
  slug: open-aspentech-inmation-web
- collection_type: open
  name: AspenTech Inmation Web Data Items API
  slug: open-aspentech-items-api
- collection_type: open
  name: AspenTech Inmation Web Data System API
  slug: open-aspentech-system-api
common:
- group: other
  href: https://artifacts.apis.io/aspentech/capabilities/aspentech-capability-edges.yml
  title: AspenTech Business Capability Map
  type: CapabilityMap
  url: capabilities/aspentech-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/aspentech/plans/aspentech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aspentech-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aspentech/rate-limits/aspentech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aspentech-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aspentech/finops/aspentech-finops.yml
  title: ''
  type: FinOps
  url: finops/aspentech-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.aspentech.com/en/newsroom
- group: company
  title: ''
  type: Website
  url: https://www.aspentech.com/
- group: agent
  href: https://artifacts.apis.io/aspentech/agentic-access/aspentech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aspentech-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aspentech/security/aspentech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aspentech-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aspentech/authentication/aspentech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aspentech-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aspen-technology
- group: start
  title: AspenTech Website
  type: Portal
  url: https://www.aspentech.com/
- group: start
  title: Developer Knowledge Center
  type: Portal
  url: https://dev.knowledgecenter.aspentech.com/
- group: docs
  title: Documentation
  type: Documentation
  url: https://dev.knowledgecenter.aspentech.com/
- group: start
  title: Getting Started Guides
  type: GettingStarted
  url: https://www.aspentech.com/en/getting-started-guides
- group: operate
  title: Technical Support
  type: Support
  url: https://esupport.aspentech.com/
- group: docs
  href: https://artifacts.apis.io/aspentech/openapi/_original/aspentech-inmation-web-openapi.yml
  title: Inmation Web API OpenAPI
  type: OpenAPI
  url: openapi/_original/aspentech-inmation-web-openapi.yml
- group: docs
  href: https://artifacts.apis.io/aspentech/json-schema/aspentech-dataitem-schema.json
  title: Data Item JSON Schema
  type: JSONSchema
  url: json-schema/aspentech-dataitem-schema.json
- group: design
  href: https://artifacts.apis.io/aspentech/json-ld/aspentech-context.jsonld
  title: AspenTech JSON-LD Context
  type: JSONLD
  url: json-ld/aspentech-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://www.aspentech.com/en/partners
created: '2024-01-15'
description: AspenTech (Aspen Technology, Inc.) is a global leader in industrial software for asset optimization across the energy, chemicals, and manufacturing industries. AspenTech provides process simulation, optimization, and industrial IoT platforms including the aspenONE suite and Inmation industrial data platform. The Inmation platform provides Web API and Simple Call Interface (SCI) APIs for external applications to interact with industrial IoT and time-series process data via HTTP and WebSocket interfaces. AspenTech serves refineries, petrochemical plants, power generation facilities, and other industrial operations worldwide.
features:
- description: The Inmation platform provides industrial-grade time-series data management, process data connectivity, and real-time analytics for manufacturing and energy operations.
  name: Inmation Industrial IoT Platform
- description: aspenONE suite provides high-fidelity process simulation for design, optimization, and operational decision support in chemical plants, refineries, and energy facilities.
  name: Process Simulation
- description: WebSocket interface in the Inmation Web API enables real-time streaming of process data, alarm states, and operational events to external applications.
  name: WebSocket Real-Time Data
- description: Tools for monitoring asset health, predicting maintenance needs, and optimizing equipment performance across industrial operations.
  name: Asset Performance Management
- description: APIs for integrating AI and machine learning models with process data to enable predictive analytics and autonomous optimization.
  name: AI/ML Integration
finops:
- has_sources: true
  method: generated
  name: AspenTech Finops
  primary_unit: ''
  service_category: Industrial Software / Process Optimization
  slug: aspentech-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aspentech.png
integrations:
- description: AspenTech integrates with OSIsoft PI (now AVEVA PI) for process data historian connectivity and operational data access.
  name: OSIsoft PI System
- description: Enterprise integration with SAP ERP systems for maintenance, production, and procurement data exchange.
  name: SAP
- description: Integration with AVEVA engineering and operations management platforms for plant lifecycle data management.
  name: AVEVA
json_schemas:
- name: AspenTech Inmation Data Item
  property_count: 13
  slug: aspentech-dataitem
jsonld:
- class_count: 0
  name: Aspentech Context
  property_count: 3
  slug: aspentech-context
layout: provider
modified: '2026-10-06'
name: AspenTech
nav: Providers
network: true
overview: 'AspenTech publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Data API, Historical API, Items API, and 3 more. Tagged areas include Industrial IoT, Process Optimization, Manufacturing, Energy, and Chemicals.


  The AspenTech catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AspenTech''s developer surface includes engineering blog, authentication, developer portal, documentation, getting-started guide, support, and 13 more developer resources.'
plans:
- name: AspenTech Plans Pricing
  plan_count: 1
  slug: aspentech-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: AspenTech Rate Limits
  slug: aspentech-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: AspenTech — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: aspentech-jsonschema-spectral-rules
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 13.2
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.15
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.7
    catalog_earned_first_party: 0.0
    catalog_gap: 60.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 60.6
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 32.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aspentech/aspentech-2026-06-20T172502.png
security:
- kind: authentication
  name: AspenTech Authentication
  slug: aspentech-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: AspenTech Domain Security
  slug: aspentech-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aspentech
tags:
- Industrial IoT
- Process Optimization
- Manufacturing
- Energy
- Chemicals
- Time Series
use_cases:
- description: Operations technology teams integrate the Inmation Web API with business intelligence tools, historian systems, and enterprise applications to access real-time and historical process data.
  name: Process Data Integration
- description: Engineering teams use aspenONE simulation APIs to build digital twins of process plants for operations optimization and scenario analysis.
  name: Digital Twin Development
- description: Control systems engineers use the Inmation API to build custom alarm management dashboards and analytics for industrial operations.
  name: Alarm Management
- description: Refineries and petrochemical plants use AspenTech APIs to connect optimization models with real-time operations for energy efficiency.
  name: Energy Optimization
website: https://www.aspentech.com/
---
