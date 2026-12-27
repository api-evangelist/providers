---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 28.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.vksapp.com
  baseurl_source: spec
  description: Access work instruction guidebooks and step-level content
  name: VKS Integrations Guidebooks API
  slug: vks-integrations-guidebooks-api
- baseURL: https://api.vksapp.com
  baseurl_source: spec
  description: Manage and track operational steps and production data
  name: VKS Integrations Operations API
  slug: vks-integrations-operations-api
- baseURL: https://api.vksapp.com
  baseurl_source: spec
  description: Retrieve production metrics, quality data, and traceability records
  name: VKS Integrations Production Data API
  slug: vks-integrations-production-data-api
- baseURL: https://api.vksapp.com
  baseurl_source: spec
  description: Create, retrieve, and manage work orders on the manufacturing floor
  name: VKS Integrations Work Orders API
  slug: vks-integrations-work-orders-api
artifact_total: 18
collections:
- collection_type: open
  name: VKS Guidebooks API
  slug: open-vks-integrations-guidebooks-api
- collection_type: open
  name: VKS Operations API
  slug: open-vks-integrations-operations-api
- collection_type: open
  name: VKS Production Data API
  slug: open-vks-integrations-production-data-api
- collection_type: open
  name: VKS Work Orders API
  slug: open-vks-integrations-work-orders-api
common:
- group: other
  href: https://artifacts.apis.io/vks-integrations/capabilities/vks-integrations-capability-edges.yml
  title: VKS Integrations Business Capability Map
  type: CapabilityMap
  url: capabilities/vks-integrations-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/vks-integrations/plans/vks-integrations-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vks-integrations-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vks-integrations/rate-limits/vks-integrations-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vks-integrations-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vks-integrations/finops/vks-integrations-finops.yml
  title: ''
  type: FinOps
  url: finops/vks-integrations-finops.yml
- group: auth
  href: https://artifacts.apis.io/vks-integrations/security/vks-integrations-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vks-integrations-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vks---visual-knowledge-share
- group: company
  title: ''
  type: Website
  url: https://vksapp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.vksapp.com/
- group: docs
  title: ''
  type: Reference
  url: https://help.vksapp.com/Content/VKS_Features/API/APIInfo.htm
- group: build
  title: ''
  type: Integrations
  url: https://vksapp.com/integrations
- group: company
  title: ''
  type: Blog Post
  url: https://vksapp.com/blog/api-capabilities
- group: commercial
  title: ''
  type: Pricing
  url: https://vksapp.com/products/enterprise
created: '2025-03-01'
description: VKS (Visual Knowledge Share) provides work instruction software for manufacturing with a JSON REST API for pulling guidebook and production information and managing work orders and operations. VKS integrates with ERP, MES, QMS, and LMS platforms to enable bi-directional data exchange, real-time quality tracking, and automated work order management across the manufacturing floor.
examples:
- key_count: 5
  name: Vks Api Create Work Order Example
  slug: vks-api-create-work-order-example
finops:
- has_sources: false
  method: generated
  name: VKS Integrations Finops
  primary_unit: request
  service_category: API
  slug: vks-integrations-finops
  template: true
image: https://vksapp.com/hubfs/vks-logo.png
json_schemas:
- name: VKS Work Order
  property_count: 13
  slug: vks-work-order
json_structures:
- name: Vks Work Order Structure
  property_count: 0
  slug: vks-work-order-structure
jsonld:
- class_count: 8
  name: Vks Integrations Context
  property_count: 22
  slug: vks-integrations-context
layout: provider
modified: '2026-05-03'
name: VKS Integrations
nav: Providers
network: true
overview: 'VKS Integrations publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Guidebooks API, Operations API, Production Data API, and 1 more. Tagged areas include ERP Integration, Manufacturing, MES, Operations Management, and Quality Management.


  The VKS Integrations catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  VKS Integrations'' developer surface includes documentation, pricing, and 10 more developer resources.'
plans:
- name: VKS Integrations Plans Pricing
  plan_count: 3
  slug: vks-integrations-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: VKS Integrations Rate Limits
  slug: vks-integrations-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: VKS Integrations — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: vks-integrations-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: VKS Integrations API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 6
  slug: vks-integrations-rules
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.96
  coverage:
    artifact_dirs: 17
    catalog_earned: 53.5
    catalog_earned_first_party: 0.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 64.1
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 32.0
  provenance:
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vks-integrations/vks-integrations-2026-06-20T201113.png
security:
- kind: domain-security
  name: VKS Integrations Domain Security
  slug: vks-integrations-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: vks-integrations
tags:
- ERP Integration
- Manufacturing
- MES
- Operations Management
- Quality Management
- Work Instructions
- Work Orders
website: https://vksapp.com/
---
