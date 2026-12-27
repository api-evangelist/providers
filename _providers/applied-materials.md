---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Applied Materials Agentic Access
  operation_count: 4
  slug: applied-materials-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 2
apis:
- baseURL: https://api.applied-materials.com/v1
  baseurl_source: declared
  description: Semiconductor manufacturing equipment management
  name: Applied Materials Equipment API
  slug: applied-materials-equipment-api
- baseURL: https://api.applied-materials.com/v1
  baseurl_source: declared
  description: Equipment maintenance scheduling and records
  name: Applied Materials Maintenance API
  slug: applied-materials-maintenance-api
artifact_total: 18
collections:
- collection_type: open
  name: Applied Materials Management Equipment API
  slug: open-applied-materials-equipment-api
- collection_type: open
  name: Applied Materials Management Equipment Maintenance API
  slug: open-applied-materials-maintenance-api
common:
- group: agent
  href: https://artifacts.apis.io/applied-materials/agentic-access/applied-materials-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/applied-materials-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/applied-materials/finops/applied-materials-finops.yml
  title: ''
  type: FinOps
  url: finops/applied-materials-finops.yml
- group: operate
  href: https://artifacts.apis.io/applied-materials/rate-limits/applied-materials-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/applied-materials-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/applied-materials/plans/applied-materials-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/applied-materials-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/applied-materials/rules/applied-materials-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/applied-materials-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/applied-materials/rules/applied-materials-rules.yml
  title: ''
  type: Spectral
  url: rules/applied-materials-rules.yml
- group: design
  href: https://artifacts.apis.io/applied-materials/rules/applied-materials-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/applied-materials-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/applied-materials/json-ld/applied-materials-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/applied-materials-context.jsonld
- group: design
  href: https://artifacts.apis.io/applied-materials/vocabulary/applied-materials-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/applied-materials-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/applied-materials/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/applied-materials/data-model/applied-materials-data-model.yml
  title: ''
  type: DataModel
  url: data-model/applied-materials-data-model.yml
- group: auth
  href: https://artifacts.apis.io/applied-materials/authentication/applied-materials-authentication.yml
  title: ''
  type: Authentication
  url: authentication/applied-materials-authentication.yml
- group: design
  href: https://artifacts.apis.io/applied-materials/errors/applied-materials-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/applied-materials-problem-types.yml
- group: design
  href: https://artifacts.apis.io/applied-materials/conformance/applied-materials-conformance.yml
  title: ''
  type: Conformance
  url: conformance/applied-materials-conformance.yml
- group: other
  href: https://artifacts.apis.io/applied-materials/hosts/applied-materials-hosts.yml
  title: ''
  type: Hosts
  url: hosts/applied-materials-hosts.yml
- group: other
  href: https://artifacts.apis.io/applied-materials/vendors/applied-materials-vendors.yml
  title: ''
  type: Vendors
  url: vendors/applied-materials-vendors.yml
- group: agent
  href: https://artifacts.apis.io/applied-materials/llms/applied-materials-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/applied-materials-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://appliedsmartfactory.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://appliedsmartfactory.com/support/
- group: auth
  href: https://artifacts.apis.io/applied-materials/security/applied-materials-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/applied-materials-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/applied-materials
- group: company
  title: ''
  type: Website
  url: https://appliedsmartfactory.com
coverage:
  checked: '2026-12-07'
  detail: Provider site https://appliedsmartfactory.com returns HTML but no API docs or spec files were found.
  evidence:
  - status: 200
    url: https://appliedsmartfactory.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-04'
description: 'Applied Materials, Inc. (NASDAQ: AMAT) is the global leader in materials engineering solutions used to produce virtually every new chip and advanced display in the world, supplying deposition, etch, chemical mechanical planarization, ion implantation, metrology and inspection equipment to semiconductor, display and adjacent markets. Its Applied SmartFactory business unit (appliedsmartfactory.com) ships the software side of that portfolio - PROMIS and 300works MES, SPC and process-quality, scheduling, dispatching and material-control products for fabs. Applied Materials publishes no public developer portal, API reference or machine-readable API contract; software is delivered under enterprise licence and support runs through customer portals.'
examples:
- key_count: 8
  name: Equipment Example
  slug: equipment-example
finops:
- has_sources: true
  method: generated
  name: Applied Materials Finops
  primary_unit: ''
  service_category: Industrial / Manufacturing
  slug: applied-materials-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/applied-materials.png
json_schemas:
- name: Equipment
  property_count: 8
  slug: equipment
json_structures:
- name: Equipment Structure
  property_count: 0
  slug: equipment-structure
jsonld:
- class_count: 12
  name: Applied Materials Context
  property_count: 0
  slug: applied-materials-context
layout: provider
modified: '2026-09-04'
name: Applied Materials
nav: Providers
network: true
overview: 'Applied Materials is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Equipment API and Maintenance API. Tagged areas include Semiconductors, Manufacturing, Equipment, Fab Operations, and Materials Engineering.


  The Applied Materials catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Applied Materials'' developer surface includes authentication, engineering blog, support, and 19 more developer resources.'
plans:
- name: Applied Materials Plans Pricing
  plan_count: 1
  slug: applied-materials-plans-pricing
press:
- date: ''
  title: Applied Materials
  url: https://www.facebook.com/AppliedMaterialsInc/posts/today-applied-materials-announced-a-new-innovation-partnership-with-tsmc-to-acce/1407076051453212/
- date: ''
  title: Applied Materials and Micron Partner To Advance U.S. ...
  url: https://ir.appliedmaterials.com/news-releases/news-release-details/applied-materials-and-micron-partner-advance-us-innovation-next
- date: ''
  title: Applied Materials
  url: https://www.appliedmaterials.com/us/en.html
- date: ''
  title: Applied Materials and SK hynix Announce Long-Term R&D ...
  url: https://ir.appliedmaterials.com/news-releases/news-release-details/applied-materials-and-sk-hynix-announce-long-term-rd-partnership
- date: ''
  title: Applied Materials Debuts New Gear For Making AI Chips
  url: https://www.investors.com/news/technology/amat-stock-applied-materials-new-gear-ai-chips/
random_paper: 22
rate_limits:
- limit_count: 1
  name: Applied Materials Rate Limits
  slug: applied-materials-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Applied Materials — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: applied-materials-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Applied Materials API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: applied-materials-rules
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Applied Materials API Rules
  rule_count: 23
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 14
  slug: applied-materials-spectral-rules
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.88
  coverage:
    artifact_dirs: 33
    catalog_earned: 65.0
    catalog_earned_first_party: 16.0
    catalog_gap: 50.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 22.6
    developer_ergonomics: 20.3
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 24.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/applied-materials/applied-materials-2026-10-11T100010.png
security:
- kind: authentication
  name: Applied Materials Authentication
  slug: applied-materials-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Applied Materials Domain Security
  slug: applied-materials-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: applied-materials-maintenance-management
  slug: applied-materials-maintenance-management
  url: https://artifacts.apis.io/applied-materials/skills/applied-materials-maintenance-management.md
slug: applied-materials
tags:
- Semiconductors
- Manufacturing
- Equipment
- Fab Operations
- Materials Engineering
- Fortune 500
website: https://appliedsmartfactory.com
---
