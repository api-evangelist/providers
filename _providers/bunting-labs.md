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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Bunting Labs Agentic Access
  operation_count: 7
  slug: bunting-labs-agentic-access
  summary_line: 7 operations · 6 acting
api_count: 1
apis:
- baseURL: https://app.mundi.ai/api
  baseurl_source: declared
  description: The Layers API from Bunting Labs, for layers.
  name: Bunting Labs Layers API
  slug: bunting-labs-layers-api
- baseURL: https://app.mundi.ai/api
  baseurl_source: declared
  description: The Maps API from Bunting Labs, for maps.
  name: Bunting Labs Maps API
  slug: bunting-labs-maps-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/bunting-labs/agentic-access/bunting-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bunting-labs-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/bunting-labs/plans/bunting-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bunting-labs-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bunting-labs/rules/bunting-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/bunting-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/bunting-labs/json-ld/bunting-labs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bunting-labs-context.jsonld
- group: design
  href: https://artifacts.apis.io/bunting-labs/vocabulary/bunting-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bunting-labs-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bunting-labs/data-model/bunting-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bunting-labs-data-model.yml
- group: design
  href: https://artifacts.apis.io/bunting-labs/errors/bunting-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bunting-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bunting-labs/conformance/bunting-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bunting-labs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bunting-labs/llms/bunting-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bunting-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/bunting-labs/a2a/bunting-labs-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/bunting-labs-a2a.yml
- group: agent
  href: https://artifacts.apis.io/bunting-labs/well-known/bunting-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bunting-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/bunting-labs/hosts/bunting-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bunting-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/bunting-labs/vendors/bunting-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bunting-labs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://buntinglabs.com/legal/terms
- group: start
  title: ''
  type: SignUp
  url: https://buntinglabs.com/account/register
- group: auth
  title: ''
  type: Security
  url: https://buntinglabs.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://buntinglabs.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://buntinglabs.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BuntingLabs
- group: company
  title: ''
  type: Blog
  url: https://buntinglabs.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.buntinglabs.com/
- group: auth
  href: https://artifacts.apis.io/bunting-labs/security/bunting-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bunting-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://buntinglabs.com
created: '2026-12-13'
description: Bunting Labs is a Y Combinator‑backed startup focused on building innovative laboratory automation solutions for biotech research. The company develops modular hardware and cloud‑connected software that streamline sample handling, data acquisition, and experiment workflow management. By integrating AI‑driven analytics, Bunting Labs aims to accelerate discovery cycles for academic labs and biotech firms alike. Their platform offers RESTful APIs for device control, data retrieval, and integration with third‑party LIMS systems, enabling developers to build custom applications on top of the automation suite.
json_schemas:
- name: Body_upload_layer_to_map
  property_count: 3
  slug: bunting-labs-body-upload-layer-to-map
- name: LayerUpdateResponse
  property_count: 2
  slug: bunting-labs-layer-update-response
- name: LayerUploadResponse
  property_count: 7
  slug: bunting-labs-layer-upload-response
- name: MapResponse
  property_count: 5
  slug: bunting-labs-map-response
- name: SetStyleRequest
  property_count: 2
  slug: bunting-labs-set-style-request
- name: SetStyleResponse
  property_count: 2
  slug: bunting-labs-set-style-response
jsonld:
- class_count: 11
  name: Bunting Labs Context
  property_count: 22
  slug: bunting-labs-context
layout: provider
modified: '2026-12-13'
name: Bunting Labs
nav: Providers
network: true
overview: 'Bunting Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Layers API and Maps API. Tagged areas include Company, Biotechnology, Laboratory Automation, Artificial Intelligence, and Cloud APIs.


  The Bunting Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bunting Labs'' developer surface includes signup flow, pricing, engineering blog, documentation, and 19 more developer resources.'
plans:
- name: Bunting Labs Plans Pricing
  plan_count: 2
  slug: bunting-labs-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Bunting Labs API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: bunting-labs-rules
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.5
  coverage:
    artifact_dirs: 20
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 64.8
    developer_ergonomics: 11.6
    discoverability: 69.6
    operational_transparency: 14.3
  previous_composite: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Bunting Labs Domain Security
  slug: bunting-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bunting-labs
tags:
- Company
- Biotechnology
- Laboratory Automation
- Artificial Intelligence
- Cloud APIs
website: https://buntinglabs.com
---
