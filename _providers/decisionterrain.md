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
    event_surface_described: verified
    idempotency: derived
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
  score: 21.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Decision Terrain API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider's own document.
  name: Decision Terrain API
  slug: decisionterrain-api
artifact_total: 13
asyncapis:
- description: ''
  name: Decisionterrain Webhooks
  slug: decisionterrain-webhooks
common:
- group: other
  href: https://artifacts.apis.io/decisionterrain/capabilities/decisionterrain-capability-edges.yml
  title: Decision Terrain Business Capability Map
  type: CapabilityMap
  url: capabilities/decisionterrain-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/decisionterrain/rules/decisionterrain-rules.yml
  title: ''
  type: Spectral
  url: rules/decisionterrain-rules.yml
- group: design
  href: https://artifacts.apis.io/decisionterrain/json-ld/decisionterrain-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/decisionterrain-context.jsonld
- group: design
  href: https://artifacts.apis.io/decisionterrain/vocabulary/decisionterrain-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/decisionterrain-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/decisionterrain/asyncapi/decisionterrain-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/decisionterrain-webhooks.yml
- group: design
  href: https://artifacts.apis.io/decisionterrain/data-model/decisionterrain-data-model.yml
  title: ''
  type: DataModel
  url: data-model/decisionterrain-data-model.yml
- group: design
  href: https://artifacts.apis.io/decisionterrain/conventions/decisionterrain-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/decisionterrain-conventions.yml
- group: design
  href: https://artifacts.apis.io/decisionterrain/conventions/decisionterrain-conventions.yml
  title: ''
  type: Conventions
  url: conventions/decisionterrain-conventions.yml
- group: auth
  href: https://artifacts.apis.io/decisionterrain/authentication/decisionterrain-authentication.yml
  title: ''
  type: Authentication
  url: authentication/decisionterrain-authentication.yml
- group: design
  href: https://artifacts.apis.io/decisionterrain/conformance/decisionterrain-conformance.yml
  title: ''
  type: Conformance
  url: conformance/decisionterrain-conformance.yml
- group: agent
  href: https://artifacts.apis.io/decisionterrain/llms/decisionterrain-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/decisionterrain-llms.txt
- group: auth
  href: https://artifacts.apis.io/decisionterrain/well-known/decisionterrain-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/decisionterrain-security.txt
- group: agent
  href: https://artifacts.apis.io/decisionterrain/well-known/decisionterrain-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/decisionterrain-well-known.yml
- group: other
  href: https://artifacts.apis.io/decisionterrain/hosts/decisionterrain-hosts.yml
  title: ''
  type: Hosts
  url: hosts/decisionterrain-hosts.yml
- group: other
  href: https://artifacts.apis.io/decisionterrain/vendors/decisionterrain-vendors.yml
  title: ''
  type: Vendors
  url: vendors/decisionterrain-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://decisionterrain.com/platform/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/decisionterrain
- group: start
  title: ''
  type: GettingStarted
  url: https://decisionterrain.com/docs/developers/quickstart
- group: auth
  href: https://artifacts.apis.io/decisionterrain/security/decisionterrain-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/decisionterrain-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/decisionterrain/security/decisionterrain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/decisionterrain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://decisionterrain.com
- group: docs
  title: ''
  type: Documentation
  url: https://decisionterrain.com/docs/developers
- group: docs
  title: ''
  type: APIReference
  url: https://decisionterrain.com/docs/api-reference
- group: company
  title: ''
  type: Blog
  url: https://decisionterrain.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://decisionterrain.com/privacy
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://decisionterrain.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Decision Terrain provides an auditable AI agent platform for enterprises and government, enabling persistent, governed work across systems. It offers integrations, MCP tools, security and governance features, and supports on‑premise, cloud, or air‑gapped deployments. The platform includes agents, workspaces, task management, and audit trails, with APIs for internal services and custom tools.
image: https://decisionterrain.com/images/decision-terrain-social.png?v=256490b51b
json_schemas:
- name: GetSetupWorkspacesResponse
  property_count: 6
  slug: decisionterrain-get-setup-workspaces-response
- name: PostAgentsAgentidFilesRequest
  property_count: 1
  slug: decisionterrain-post-agents-agentid-files-request
- name: PostAgentsAgentidFilesResponse
  property_count: 9
  slug: decisionterrain-post-agents-agentid-files-response
- name: PostAgentsAgentidSchedulesResponse
  property_count: 10
  slug: decisionterrain-post-agents-agentid-schedules-response
- name: PutAgentsAgentidFilesFileidContentResponse
  property_count: 9
  slug: decisionterrain-put-agents-agentid-files-fileid-content-response
- name: PutAgentsBrowserUseAgentidTasksIdRequest
  property_count: 2
  slug: decisionterrain-put-agents-browser-use-agentid-tasks-id-request
jsonld:
- class_count: 7
  name: Decisionterrain Context
  property_count: 3
  slug: decisionterrain-context
layout: provider
modified: '2026-11-25'
name: Decision Terrain
nav: Providers
network: true
overview: 'Decision Terrain is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Enterprise, Government, Auditable, and Integration.


  The Decision Terrain catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Decision Terrain''s developer surface includes authentication, getting-started guide, documentation, API reference, engineering blog, and 20 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Decision Terrain API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: decisionterrain-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.11
      facet: regulatory
      mean: 13.3
      score: 27.4
      weight: 0.15
    base: 30.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.84
  coverage:
    artifact_dirs: 21
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 30.9
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.8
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
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Decision Terrain Authentication
  slug: decisionterrain-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Decision Terrain Domain Security
  slug: decisionterrain-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Decision Terrain Vulnerability Disclosure
  slug: decisionterrain-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: decisionterrain
tags:
- Artificial Intelligence
- Enterprise
- Government
- Auditable
- Integration
website: https://decisionterrain.com
---
