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
    pagination_ratio: false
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
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Nokia NetAct Agentic Access
  operation_count: 9
  slug: nokia-netact-agentic-access
  summary_line: 9 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.nokia-netact.example.com
  baseurl_source: declared
  description: Network element configuration read and write
  name: Nokia NetAct Configuration Management API
  slug: nokia-netact-configuration-management-api
- baseURL: https://api.nokia-netact.example.com
  baseurl_source: declared
  description: Alarm monitoring and lifecycle management
  name: Nokia NetAct Fault Management API
  slug: nokia-netact-fault-management-api
- baseURL: https://api.nokia-netact.example.com
  baseurl_source: declared
  description: KPI and PM counter retrieval
  name: Nokia NetAct Performance Management API
  slug: nokia-netact-performance-management-api
- baseURL: https://api.nokia-netact.example.com
  baseurl_source: declared
  description: Network topology discovery and navigation
  name: Nokia NetAct Topology API
  slug: nokia-netact-topology-api
artifact_total: 19
collections:
- collection_type: open
  name: Nokia NetAct Network Management Northbound Interface Configuration Management API
  slug: open-nokia-netact-configuration-management-api
- collection_type: open
  name: Nokia NetAct Network Management Northbound Interface Configuration Management Fault Management API
  slug: open-nokia-netact-fault-management-api
- collection_type: open
  name: Nokia NetAct Network Management Northbound Interface API
  slug: open-nokia-netact-nbi
- collection_type: open
  name: Nokia NetAct Network Management Northbound Interface Configuration Management Performance Management API
  slug: open-nokia-netact-performance-management-api
- collection_type: open
  name: Nokia NetAct Network Management Northbound Interface Configuration Management Topology API
  slug: open-nokia-netact-topology-api
common:
- group: commercial
  href: https://artifacts.apis.io/nokia-netact/plans/nokia-netact-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nokia-netact-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nokia-netact/rate-limits/nokia-netact-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nokia-netact-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nokia-netact/finops/nokia-netact-finops.yml
  title: ''
  type: FinOps
  url: finops/nokia-netact-finops.yml
- group: other
  href: https://artifacts.apis.io/nokia-netact/capabilities/nokia-netact-capability-edges.yml
  title: Nokia NetAct Business Capability Map
  type: CapabilityMap
  url: capabilities/nokia-netact-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nokia-netact/agentic-access/nokia-netact-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nokia-netact-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nokia-netact/security/nokia-netact-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nokia-netact-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nokia-netact/security/nokia-netact-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nokia-netact-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nokia-netact/authentication/nokia-netact-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nokia-netact-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.nokia.com/
- group: company
  title: ''
  type: Website
  url: https://www.nokia.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.nokia.com/networks/products/netact/
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/nokia-netact/refs/heads/main/openapi/nokia-netact-nbi-openapi.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/nokia-netact/refs/heads/main/json-schema/nokia-netact-network-element-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/nokia-netact/refs/heads/main/json-ld/nokia-netact-context.jsonld
created: '2026-03-18'
description: Nokia NetAct is a network management system that enables operators to monitor, configure, and optimize multi-vendor mobile networks across radio, transport, and core domains. The northbound interface exposes REST APIs for OSS/BSS integration including topology, performance, fault, and configuration management.
finops:
- has_sources: false
  method: generated
  name: Nokia NetAct Finops
  primary_unit: request
  service_category: API
  slug: nokia-netact-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nokia-netact.png
json_schemas:
- name: Nokia NetAct Network Element
  property_count: 11
  slug: nokia-netact-network-element
jsonld:
- class_count: 8
  name: Nokia Netact Context
  property_count: 14
  slug: nokia-netact-context
layout: provider
modified: '2026-05-19'
name: Nokia NetAct
nav: Providers
network: true
overview: 'Nokia NetAct publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Configuration Management API, Fault Management API, Performance Management API, and 1 more. Tagged areas include Network Management, OSS, SNMP, and Telecommunications.


  The Nokia NetAct catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nokia NetAct''s developer surface includes authentication, developer portal, documentation, and 11 more developer resources.'
plans:
- name: Nokia NetAct Plans Pricing
  plan_count: 3
  slug: nokia-netact-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: Nokia NetAct Rate Limits
  slug: nokia-netact-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Nokia NetAct — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: nokia-netact-jsonschema-spectral-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.11
      facet: regulatory
      mean: 20.4
      score: 21.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.34
  coverage:
    artifact_dirs: 15
    catalog_earned: 57.7
    catalog_earned_first_party: 0.0
    catalog_gap: 57.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 65.7
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 16.7
  previous_composite: 30.3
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
    regime: Telecommunications
    regime_id: telecommunications
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nokia-netact/nokia-netact-2026-06-20T190353.png
security:
- kind: authentication
  name: Nokia NetAct Authentication
  slug: nokia-netact-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Nokia NetAct Domain Security
  slug: nokia-netact-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nokia NetAct Vulnerability Disclosure
  slug: nokia-netact-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nokia-netact
tags:
- Network Management
- OSS
- SNMP
- Telecommunications
website: https://www.nokia.com/
---
