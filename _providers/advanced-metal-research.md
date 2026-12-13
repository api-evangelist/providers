---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 16.8
  scored_at: '2026-12-12'
api_count: 2
apis:
- description: Advanced Metal Research apis API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-08); not the provider's own document.
  name: Advanced Metal Research apis API
  slug: apis-api
- description: Advanced Metal Research reference API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-08); not the provider's own document.
  name: Advanced Metal Research reference API
  slug: reference-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/advanced-metal-research/rules/advanced-metal-research-rules.yml
  title: ''
  type: Spectral
  url: rules/advanced-metal-research-rules.yml
- group: design
  href: https://artifacts.apis.io/advanced-metal-research/json-ld/advanced-metal-research-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/advanced-metal-research-context.jsonld
- group: design
  href: https://artifacts.apis.io/advanced-metal-research/vocabulary/advanced-metal-research-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/advanced-metal-research-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/advanced-metal-research/data-model/advanced-metal-research-data-model.yml
  title: ''
  type: DataModel
  url: data-model/advanced-metal-research-data-model.yml
- group: start
  href: https://artifacts.apis.io/advanced-metal-research/sandbox/advanced-metal-research-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/advanced-metal-research-sandbox.yml
- group: design
  href: https://artifacts.apis.io/advanced-metal-research/conformance/advanced-metal-research-conformance.yml
  title: ''
  type: Conformance
  url: conformance/advanced-metal-research-conformance.yml
- group: agent
  href: https://artifacts.apis.io/advanced-metal-research/llms/advanced-metal-research-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/advanced-metal-research-llms.txt
- group: agent
  href: https://artifacts.apis.io/advanced-metal-research/well-known/advanced-metal-research-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/advanced-metal-research-well-known.yml
- group: other
  href: https://artifacts.apis.io/advanced-metal-research/hosts/advanced-metal-research-hosts.yml
  title: ''
  type: Hosts
  url: hosts/advanced-metal-research-hosts.yml
- group: build
  href: https://artifacts.apis.io/advanced-metal-research/integrations/advanced-metal-research-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/advanced-metal-research-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/advanced-metal-research/vendors/advanced-metal-research-vendors.yml
  title: ''
  type: Vendors
  url: vendors/advanced-metal-research-vendors.yml
- group: auth
  href: https://artifacts.apis.io/advanced-metal-research/security/advanced-metal-research-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/advanced-metal-research-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://advancedmetalresearch.com/
- group: docs
  title: ''
  type: Documentation
  url: https://advancedmetalresearch.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://advancedmetalresearch.com/docs/apis/rt-control-http
- group: start
  title: ''
  type: GettingStarted
  url: https://advancedmetalresearch.com/docs/get-started/quickstart
coverage:
  checked: '2026-12-08'
  detail: Docs host advancedmetalresearch.com provides OpenAPI files that reference localhost and MTLS, lacking a public API spec.
  evidence:
  - status: 200
    url: https://advancedmetalresearch.com/docs/openapi/rt-control.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Advanced Metal Research is a Y Combinator (Spring 2026) company based in Los Angeles building machine intelligence for American welding. The company develops American-made robotic welding cells that pair computer vision with real-time seam tracking and post-weld inspection, turning welding from a scarce manual craft into a closed-loop manufacturing system that learns from every weld as it happens. Founded in 2025 by Julian Fried, Stephen Lin, and Angus Muffatti, it targets the projected shortage of skilled welding professionals across US industrial manufacturing. The company is early-stage and hardware-focused; it does not currently publish a public developer API, SDKs, or API documentation.
image: https://advancedmetalresearch.com/amr-logo.svg
json_schemas:
- name: PostApiOfflineProgrammingV1DenseExecutionJogActionRequest
  property_count: 6
  slug: advanced-metal-research-post-api-offline-programming-v1-dense-execution-jog-action-request
- name: PostApiOfflineProgrammingV1DenseExecutionLoadRequest
  property_count: 7
  slug: advanced-metal-research-post-api-offline-programming-v1-dense-execution-load-request
- name: PostApiOfflineProgrammingV1DenseExecutionMoveRequest
  property_count: 7
  slug: advanced-metal-research-post-api-offline-programming-v1-dense-execution-move-request
- name: PostApiOfflineProgrammingV1SeamRequest
  property_count: 19
  slug: advanced-metal-research-post-api-offline-programming-v1-seam-request
- name: PostApiOfflineProgrammingV1SeamResponse
  property_count: 11
  slug: advanced-metal-research-post-api-offline-programming-v1-seam-response
- name: PostApiOfflineProgrammingV1WeldPlanExportRequest
  property_count: 13
  slug: advanced-metal-research-post-api-offline-programming-v1-weld-plan-export-request
- name: PostApiOfflineProgrammingV1WeldPlanRequest
  property_count: 13
  slug: advanced-metal-research-post-api-offline-programming-v1-weld-plan-request
- name: PostDenseExecutionMoveRequest
  property_count: 7
  slug: advanced-metal-research-post-dense-execution-move-request
- name: PostV1ProgramRequest
  property_count: 1
  slug: advanced-metal-research-post-v1-program-request
jsonld:
- class_count: 70
  name: Advanced Metal Research Context
  property_count: 105
  slug: advanced-metal-research-context
layout: provider
modified: '2026-07-17'
name: Advanced Metal Research
nav: Providers
network: true
overview: 'Advanced Metal Research is listed with 2 APIs on the [APIs.io](https://apis.io/) network: apis API and reference API. Tagged areas include Company, Robotics, Welding, Manufacturing, and Computer Vision.


  The Advanced Metal Research catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Advanced Metal Research''s developer surface includes sandbox, documentation, API reference, getting-started guide, and 12 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Advanced Metal Research API Rules
  rule_count: 39
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 4
  slug: advanced-metal-research-rules
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 23.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.93
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 18.6
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 25.6
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/advanced-metal-research/advanced-metal-research-2026-07-25T181705.png
security:
- kind: domain-security
  name: Advanced Metal Research Domain Security
  slug: advanced-metal-research-domain-security
  summary_line: TLSv1.3
slug: advanced-metal-research
tags:
- Company
- Robotics
- Welding
- Manufacturing
- Computer Vision
- Industrial Automation
- Hardware
- Machine Intelligence
- Y Combinator
website: https://advancedmetalresearch.com/
---
