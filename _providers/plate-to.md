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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for reading and writing workspace data from external tools and integrations.
  name: Plate REST API
  slug: plate-rest-api
- description: 'Plate API as documented publicly: 31 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: Plate API
  slug: plate-to-api
artifact_total: 13
asyncapis:
- description: ''
  name: Plate To Webhooks
  slug: plate-to-webhooks
common:
- group: other
  href: https://artifacts.apis.io/plate-to/capabilities/plate-to-capability-edges.yml
  title: Plate Business Capability Map
  type: CapabilityMap
  url: capabilities/plate-to-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/plate-to/rules/plate-to-rules.yml
  title: ''
  type: Spectral
  url: rules/plate-to-rules.yml
- group: design
  href: https://artifacts.apis.io/plate-to/json-ld/plate-to-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/plate-to-context.jsonld
- group: design
  href: https://artifacts.apis.io/plate-to/vocabulary/plate-to-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plate-to-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/plate-to/asyncapi/plate-to-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/plate-to-webhooks.yml
- group: design
  href: https://artifacts.apis.io/plate-to/data-model/plate-to-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plate-to-data-model.yml
- group: auth
  href: https://artifacts.apis.io/plate-to/authentication/plate-to-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plate-to-authentication.yml
- group: design
  href: https://artifacts.apis.io/plate-to/conformance/plate-to-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plate-to-conformance.yml
- group: agent
  href: https://artifacts.apis.io/plate-to/well-known/plate-to-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plate-to-well-known.yml
- group: other
  href: https://artifacts.apis.io/plate-to/hosts/plate-to-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plate-to-hosts.yml
- group: other
  href: https://artifacts.apis.io/plate-to/vendors/plate-to-vendors.yml
  title: ''
  type: Vendors
  url: vendors/plate-to-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://plate.to/docs/changelog/
- group: auth
  href: https://artifacts.apis.io/plate-to/security/plate-to-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plate-to-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plate.to/
- group: docs
  title: ''
  type: Documentation
  url: https://plate.to/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://plate.to/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://plate.to/docs/
- group: operate
  title: ''
  type: Support
  url: https://plate.to/about/
- group: company
  title: ''
  type: Blog
  url: https://plate.to/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plate.to/about/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plate.to/about/privacy/
coverage:
  checked: '2026-11-21'
  detail: API reference page provides Base URL but no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://plate.to/docs/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Plate is an AI‑enhanced task management platform that lets human teams add AI agents as teammates. Users can assign tasks, ask questions, and receive drafts, summaries, or answers directly within project threads. The service integrates with ChatGPT, Claude, Cursor, Windsurf and other MCP‑compatible assistants, offering free and paid plans with storage and member limits. It aims to streamline workflow by keeping work and AI assistance side‑by‑side without context switching.
image: https://plate.to/og-image.png
json_schemas:
- name: GetV1ActivityResponse
  property_count: 13
  slug: plate-to-get-v1-activity-response
- name: GetV1ProjectsProjectidTasksResponse
  property_count: 11
  slug: plate-to-get-v1-projects-projectid-tasks-response
- name: GetV1TasksIdActivityResponse
  property_count: 13
  slug: plate-to-get-v1-tasks-id-activity-response
- name: GetV1TasksIdCommentsResponse
  property_count: 8
  slug: plate-to-get-v1-tasks-id-comments-response
- name: GetV1TasksIdResponse
  property_count: 11
  slug: plate-to-get-v1-tasks-id-response
- name: PatchV1TasksIdRequest
  property_count: 7
  slug: plate-to-patch-v1-tasks-id-request
jsonld:
- class_count: 35
  name: Plate To Context
  property_count: 48
  slug: plate-to-context
layout: provider
modified: '2026-11-21'
name: Plate
nav: Providers
network: true
overview: 'Plate is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Task Management, Collaboration, Productivity, and Automation.


  The Plate catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Plate''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, support, engineering blog, and 14 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Plate API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: plate-to-rules
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 33.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.59
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 35.7
    developer_ergonomics: 44.2
    discoverability: 57.1
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.6
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Plate Authentication
  slug: plate-to-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Plate Domain Security
  slug: plate-to-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: plate-to
tags:
- Artificial Intelligence
- Task Management
- Collaboration
- Productivity
- Automation
- Platform
website: https://plate.to/
---
