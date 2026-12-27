---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Exactlane Preflight Phase 0A
  name: Exactlane API
  slug: exactlane-api
- description: Caller-specific MCP capability compatibility evidence for a specific agent workflow before reliance. Static snapshot versus requirements. A capability snapshot is a cached caller-provided claim, not l
  name: Exactlane Preflight Phase 0A Api API
  slug: exactlane-preflight-phase-0a-api-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/exactlane-dev/rules/exactlane-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/exactlane-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/exactlane-dev/json-ld/exactlane-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/exactlane-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/exactlane-dev/vocabulary/exactlane-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/exactlane-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/exactlane-dev/conventions/exactlane-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/exactlane-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/exactlane-dev/conventions/exactlane-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/exactlane-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/exactlane-dev/conformance/exactlane-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/exactlane-dev-conformance.yml
- group: design
  href: https://artifacts.apis.io/exactlane-dev/data-model/exactlane-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/exactlane-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/exactlane-dev/errors/exactlane-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/exactlane-dev-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/exactlane-dev/llms/exactlane-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exactlane-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/exactlane-dev/hosts/exactlane-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exactlane-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/exactlane-dev/vendors/exactlane-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/exactlane-dev-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://exactlane.dev/support
- group: auth
  href: https://artifacts.apis.io/exactlane-dev/security/exactlane-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exactlane-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exactlane.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://exactlane.dev/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://exactlane.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://exactlane.dev/privacy
created: '2026-11-07'
description: Exactlane provides MCP compatibility checks and fixes for developers. When an MCP server works in one host and its tools vanish in another, Exactlane shows what Claude Code drops or rejects, where the fault sits, and ships a bounded fix. Services start at US$150 for a check and US$300 for a fix, with no payment before delivery. Contact hello@exactlane.dev for details.
json_schemas:
- name: AgentCreate
  property_count: 4
  slug: exactlane-dev-agent-create
- name: CheckCreate
  property_count: 5
  slug: exactlane-dev-check-create
- name: PublicAccessGrantResponse
  property_count: 4
  slug: exactlane-dev-public-access-grant-response
- name: RevisionCheckCreate
  property_count: 7
  slug: exactlane-dev-revision-check-create
- name: SnapshotLintResponse
  property_count: 7
  slug: exactlane-dev-snapshot-lint-response
- name: UsageEventCreate
  property_count: 12
  slug: exactlane-dev-usage-event-create
jsonld:
- class_count: 34
  name: Exactlane Dev Context
  property_count: 119
  slug: exactlane-dev-context
layout: provider
modified: '2026-11-07'
name: Exactlane
nav: Providers
network: true
overview: 'Exactlane publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Preflight Phase 0A Api API, and 1 more. Tagged areas include MCP, Compatibility, Fixes, Services, and Developer Tools.


  The Exactlane catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Exactlane''s developer surface includes support, API reference, and 15 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Exactlane API Rules
  rule_count: 43
  severity_counts:
    error: 33
    hint: 0
    info: 6
    warn: 4
  slug: exactlane-dev-rules
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.84
  coverage:
    artifact_dirs: 18
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 11.6
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.8
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Exactlane Domain Security
  slug: exactlane-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: exactlane-dev
tags:
- MCP
- Compatibility
- Fixes
- Services
- Developer Tools
website: https://exactlane.dev/
---
