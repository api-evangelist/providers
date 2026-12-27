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
  - '{''url'': ''https://agriculture.trimble.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.ptxag.com/us/en.html — a different registrable domain (trimble.com -> ptxag.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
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
    openapi_examples: false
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Trimble Agriculture Agentic Access
  operation_count: 31
  slug: trimble-agriculture-agentic-access
  summary_line: 31 operations · 13 acting
api_count: 1
apis:
- description: The Trimble Agriculture Telematics API provides access to real-time and historical equipment telematics data from connected Trimble displays and precision agriculture devices. Includes equipment locat
  name: Trimble Agriculture Telematics API
  slug: trimble-agriculture-telematics
- baseURL: https://cloud.api.trimble.com/Trimble-Ag-Software/externalApi/3.0
  baseurl_source: spec
  description: The Boundaries API from Trimble Agriculture — 1 operation(s) for boundaries.
  name: Trimble Agriculture Boundaries API
  slug: trimble-agriculture-boundaries-api
- baseURL: https://cloud.api.trimble.com/Trimble-Ag-Software/externalApi/3.0
  baseurl_source: spec
  description: The Crop Zones API from Trimble Agriculture — 2 operation(s) for crop zones.
  name: Trimble Agriculture Crop Zones API
  slug: trimble-agriculture-crop-zones-api
- baseURL: https://cloud.api.trimble.com/Trimble-Ag-Software/externalApi/3.0
  baseurl_source: spec
  description: The Equipment Activities API from Trimble Agriculture — 3 operation(s) for equipment activities.
  name: Trimble Agriculture Equipment Activities API
  slug: trimble-agriculture-equipment-activities-api
- baseURL: https://cloud.api.trimble.com/Trimble-Ag-Software/externalApi/3.0
  baseurl_source: spec
  description: The Farms API from Trimble Agriculture — 2 operation(s) for farms.
  name: Trimble Agriculture Farms API
  slug: trimble-agriculture-farms-api
- baseURL: https://cloud.api.trimble.com/Trimble-Ag-Software/externalApi/3.0
  baseurl_source: spec
  description: The Fields API from Trimble Agriculture — 2 operation(s) for fields.
  name: Trimble Agriculture Fields API
  slug: trimble-agriculture-fields-api
- baseURL: https://cloud.api.trimble.com/Trimble-Ag-Software/externalApi/3.0
  baseurl_source: spec
  description: The Imagery API from Trimble Agriculture — 1 operation(s) for imagery.
  name: Trimble Agriculture Imagery API
  slug: trimble-agriculture-imagery-api
- baseURL: https://cloud.api.trimble.com/Trimble-Ag-Software/externalApi/3.0
  baseurl_source: spec
  description: The Materials API from Trimble Agriculture — 1 operation(s) for materials.
  name: Trimble Agriculture Materials API
  slug: trimble-agriculture-materials-api
- baseURL: https://cloud.api.trimble.com/Trimble-Ag-Software/externalApi/3.0
  baseurl_source: spec
  description: The Organizations API from Trimble Agriculture — 2 operation(s) for organizations.
  name: Trimble Agriculture Organizations API
  slug: trimble-agriculture-organizations-api
- baseURL: https://cloud.api.trimble.com/Trimble-Ag-Software/externalApi/3.0
  baseurl_source: spec
  description: The Prescriptions API from Trimble Agriculture — 2 operation(s) for prescriptions.
  name: Trimble Agriculture Prescriptions API
  slug: trimble-agriculture-prescriptions-api
- baseURL: https://cloud.api.trimble.com/Trimble-Ag-Software/externalApi/3.0
  baseurl_source: spec
  description: The Work Orders API from Trimble Agriculture — 2 operation(s) for work orders.
  name: Trimble Agriculture Work Orders API
  slug: trimble-agriculture-work-orders-api
artifact_total: 38
collections:
- collection_type: open
  name: Trimble Agriculture Data Boundaries API
  slug: open-trimble-agriculture-boundaries-api
- collection_type: open
  name: Trimble Agriculture Data Boundaries Crop Zones API
  slug: open-trimble-agriculture-crop-zones-api
- collection_type: open
  name: Trimble Agriculture Data Boundaries Equipment Activities API
  slug: open-trimble-agriculture-equipment-activities-api
- collection_type: open
  name: Trimble Agriculture Data Boundaries Farms API
  slug: open-trimble-agriculture-farms-api
- collection_type: open
  name: Trimble Agriculture Data Boundaries Fields API
  slug: open-trimble-agriculture-fields-api
- collection_type: open
  name: Trimble Agriculture Data Boundaries Imagery API
  slug: open-trimble-agriculture-imagery-api
- collection_type: open
  name: Trimble Agriculture Data Boundaries Materials API
  slug: open-trimble-agriculture-materials-api
- collection_type: open
  name: Trimble Agriculture Data Boundaries Organizations API
  slug: open-trimble-agriculture-organizations-api
- collection_type: open
  name: Trimble Agriculture Data Boundaries Prescriptions API
  slug: open-trimble-agriculture-prescriptions-api
- collection_type: open
  name: Trimble Agriculture Data Boundaries Work Orders API
  slug: open-trimble-agriculture-work-orders-api
- collection_type: open
  name: Trimble Agriculture Data API
  slug: open-trimble-agriculture
common:
- group: commercial
  href: https://artifacts.apis.io/trimble-agriculture/plans/trimble-agriculture-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trimble-agriculture-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trimble-agriculture/rate-limits/trimble-agriculture-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trimble-agriculture-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trimble-agriculture/finops/trimble-agriculture-finops.yml
  title: ''
  type: FinOps
  url: finops/trimble-agriculture-finops.yml
- group: other
  href: https://artifacts.apis.io/trimble-agriculture/capabilities/trimble-agriculture-capability-edges.yml
  title: Trimble Agriculture Business Capability Map
  type: CapabilityMap
  url: capabilities/trimble-agriculture-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trimble-agriculture/agentic-access/trimble-agriculture-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trimble-agriculture-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/trimble-agriculture/security/trimble-agriculture-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trimble-agriculture-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/trimble-agriculture/security/trimble-agriculture-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trimble-agriculture-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trimble-agriculture/authentication/trimble-agriculture-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trimble-agriculture-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trimble-ag
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/trimble-agriculture
- group: company
  title: ''
  type: Website
  url: https://agriculture.trimble.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://agdeveloper.trimble.com/
- group: docs
  title: ''
  type: Documentation
  url: https://agdeveloper.trimble.com/api-docs
- group: start
  title: ''
  type: Signup
  url: https://agdeveloper.trimble.com/
- group: operate
  title: ''
  type: Contact
  url: mailto:ag_api@trimble.com
created: '2025-02-06'
description: The Trimble Agriculture Cloud is an independent, brand-agnostic platform that connects infield devices and operational workflows to more efficiently execute crop production plans and collect robust agricultural datasets. The Trimble Agriculture API (now operating as PTxAg FarmENGAGE) provides REST APIs for farm setup, field boundaries, task records, work orders, prescriptions, equipment activities, crop zones, materials, and telematics. It enables third-party integrators to exchange as-applied data, send prescriptions to Trimble displays, and align field resources across precision agriculture systems. The platform serves over 180 million customer acres globally.
examples:
- key_count: 2
  name: Trimble Agriculture Create Work Order Example
  slug: trimble-agriculture-create-work-order-example
- key_count: 2
  name: Trimble Agriculture List Equipment Activities Example
  slug: trimble-agriculture-list-equipment-activities-example
- key_count: 2
  name: Trimble Agriculture List Farms Example
  slug: trimble-agriculture-list-farms-example
finops:
- has_sources: false
  method: generated
  name: Trimble Agriculture Finops
  primary_unit: request
  service_category: API
  slug: trimble-agriculture-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trimble-agriculture.png
json_schemas:
- name: Trimble Agriculture Equipment Activity
  property_count: 10
  slug: trimble-agriculture-activity
- name: Trimble Agriculture Crop Zone
  property_count: 8
  slug: trimble-agriculture-cropzone
json_structures:
- name: Trimble Agriculture Cropzone Structure
  property_count: 0
  slug: trimble-agriculture-cropzone-structure
jsonld:
- class_count: 9
  name: Trimble Agriculture Context
  property_count: 28
  slug: trimble-agriculture-context
layout: provider
modified: '2026-05-19'
name: Trimble Agriculture
nav: Providers
network: true
overview: 'Trimble Agriculture publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Boundaries API, Crop Zones API, Equipment Activities API, and 8 more. Tagged areas include Agriculture, Farming, IoT, Precision Agriculture, and Field Management.


  The Trimble Agriculture catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Trimble Agriculture''s developer surface includes authentication, documentation, signup flow, and 12 more developer resources.'
plans:
- name: Trimble Agriculture Plans Pricing
  plan_count: 3
  slug: trimble-agriculture-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Trimble Agriculture Rate Limits
  slug: trimble-agriculture-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Trimble Agriculture — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: trimble-agriculture-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Trimble Agriculture API Rules
  rule_count: 11
  severity_counts:
    error: 5
    hint: 2
    info: 0
    warn: 4
  slug: trimble-agriculture-rules
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.43
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.5
    catalog_earned_first_party: 0.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 13.6
    contract_quality: 60.4
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 32.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/trimble-agriculture/trimble-agriculture-2026-06-20T195713.png
security:
- kind: authentication
  name: Trimble Agriculture Authentication
  slug: trimble-agriculture-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Trimble Agriculture Domain Security
  slug: trimble-agriculture-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Trimble Agriculture Trust Center
  slug: trimble-agriculture-trust-center
  summary_line: SOC 2, ISO 27001
slug: trimble-agriculture
tags:
- Agriculture
- Farming
- IoT
- Precision Agriculture
- Field Management
- Prescriptions
- Telematics
- AgTech
website: https://agriculture.trimble.com/
---
