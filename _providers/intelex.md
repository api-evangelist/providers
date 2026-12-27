---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Intelex API as documented publicly: 27 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: Intelex API
  slug: intelex-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/intelex/capabilities/intelex-capability-edges.yml
  title: Intelex Business Capability Map
  type: CapabilityMap
  url: capabilities/intelex-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/intelex/plans/intelex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intelex-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/intelex/rules/intelex-rules.yml
  title: ''
  type: Spectral
  url: rules/intelex-rules.yml
- group: design
  href: https://artifacts.apis.io/intelex/json-ld/intelex-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/intelex-context.jsonld
- group: design
  href: https://artifacts.apis.io/intelex/vocabulary/intelex-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/intelex-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/intelex/data-model/intelex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/intelex-data-model.yml
- group: design
  href: https://artifacts.apis.io/intelex/conformance/intelex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intelex-conformance.yml
- group: other
  href: https://artifacts.apis.io/intelex/a2a/intelex-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/intelex-a2a.yml
- group: agent
  href: https://artifacts.apis.io/intelex/well-known/intelex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intelex-well-known.yml
- group: other
  href: https://artifacts.apis.io/intelex/hosts/intelex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intelex-hosts.yml
- group: other
  href: https://artifacts.apis.io/intelex/vendors/intelex-vendors.yml
  title: ''
  type: Vendors
  url: vendors/intelex-vendors.yml
- group: build
  href: https://artifacts.apis.io/intelex/packages/intelex-packages.yml
  title: ''
  type: SDKs
  url: packages/intelex-packages.yml
- group: build
  href: https://artifacts.apis.io/intelex/packages/intelex-packages.yml
  title: ''
  type: Packages
  url: packages/intelex-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.intelex.com/
- group: auth
  href: https://artifacts.apis.io/intelex/security/intelex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intelex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.intelex.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.intelex.com/ehs-platform/
- group: operate
  title: ''
  type: Support
  url: https://www.intelex.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.intelex.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.intelex.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.intelex.com/terms-of-service/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.intelex.com/pricing/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://intelex.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.intelex.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-12'
  detail: Intelex provides extensive product documentation but no publicly accessible OpenAPI or other machine‑readable API specifications were found.
  evidence:
  - status: 200
    url: https://www.intelex.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Intelex provides global EHS (Environment, Health, and Safety) and quality management software solutions. Their platform helps organizations manage compliance, risk, sustainability, and operational safety across industries such as oil & gas, manufacturing, and pharmaceuticals. With over 1,400 customers, Intelex offers modules for health & safety, environmental management, quality assurance, ESG, and more, delivering data-driven insights and customizable workflows to improve workplace safety and regulatory adherence.
json_schemas:
- name: GetApiV2TaskAlltasksResponse
  property_count: 17
  slug: intelex-get-api-v2-task-alltasks-response
- name: GetApiV2TaskLocationtasksResponse
  property_count: 16
  slug: intelex-get-api-v2-task-locationtasks-response
- name: GetTaskMytasksResponse
  property_count: 17
  slug: intelex-get-task-mytasks-response
- name: PostActsapiV1EquipmentRequest
  property_count: 20
  slug: intelex-post-actsapi-v1-equipment-request
- name: PostActsapiV1FacilityRequest
  property_count: 27
  slug: intelex-post-actsapi-v1-facility-request
- name: PostActsapiV1OperationRequest
  property_count: 20
  slug: intelex-post-actsapi-v1-operation-request
jsonld:
- class_count: 38
  name: Intelex Context
  property_count: 162
  slug: intelex-context
layout: provider
modified: '2026-11-12'
name: Intelex
nav: Providers
network: true
overview: 'Intelex is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include EHS, Quality Management, Software, Compliance, and ESG.


  The Intelex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Intelex''s developer surface includes documentation, support, engineering blog, pricing, and 20 more developer resources.'
plans:
- name: Intelex Plans Pricing
  plan_count: 1
  slug: intelex-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Intelex API Rules
  rule_count: 35
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 2
  slug: intelex-rules
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 28.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.49
  coverage:
    artifact_dirs: 21
    catalog_earned: 63.8
    catalog_earned_first_party: 8.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 36.5
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.5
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
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intelex/intelex-2026-12-08T220918.png
security:
- kind: domain-security
  name: Intelex Domain Security
  slug: intelex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: intelex
tags:
- EHS
- Quality Management
- Software
- Compliance
- ESG
website: https://www.intelex.com
---
