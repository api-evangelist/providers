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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Brains Agentic Access
  operation_count: 35
  slug: usebrains-app-agentic-access
  summary_line: 35 operations · 17 acting
api_count: 1
apis:
- baseURL: https://lets.usebrains.app
  baseurl_source: declared
  description: The Auth API from Brains — 2 operation(s) for auth.
  name: Brains Auth API
  slug: usebrains-app-auth-api
- baseURL: https://lets.usebrains.app
  baseurl_source: declared
  description: The Discovery API from Brains — 4 operation(s) for discovery.
  name: Brains Discovery API
  slug: usebrains-app-discovery-api
- baseURL: https://lets.usebrains.app
  baseurl_source: declared
  description: The Health API from Brains — 3 operation(s) for health.
  name: Brains Health API
  slug: usebrains-app-health-api
- baseURL: https://lets.usebrains.app
  baseurl_source: declared
  description: The Session API from Brains — 1 operation(s) for session.
  name: Brains Session API
  slug: usebrains-app-session-api
- baseURL: https://lets.usebrains.app
  baseurl_source: declared
  description: The Tools API from Brains — 2 operation(s) for tools.
  name: Brains Tools API
  slug: usebrains-app-tools-api
- baseURL: https://lets.usebrains.app
  baseurl_source: declared
  description: The Wiki API from Brains — 18 operation(s) for wiki.
  name: Brains Wiki API
  slug: usebrains-app-wiki-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/usebrains-app/capabilities/usebrains-app-capability-edges.yml
  title: Brains Business Capability Map
  type: CapabilityMap
  url: capabilities/usebrains-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/usebrains-app/agentic-access/usebrains-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usebrains-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/usebrains-app/rules/usebrains-app-rules.yml
  title: ''
  type: Spectral
  url: rules/usebrains-app-rules.yml
- group: design
  href: https://artifacts.apis.io/usebrains-app/json-ld/usebrains-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usebrains-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/usebrains-app/vocabulary/usebrains-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usebrains-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/usebrains-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/usebrains-app/data-model/usebrains-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usebrains-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/usebrains-app/errors/usebrains-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/usebrains-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/usebrains-app/conformance/usebrains-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usebrains-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usebrains-app/llms/usebrains-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usebrains-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/usebrains-app/well-known/usebrains-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usebrains-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/usebrains-app/hosts/usebrains-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usebrains-app-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://www.usebrains.app/login
- group: auth
  href: https://artifacts.apis.io/usebrains-app/scopes/usebrains-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/usebrains-app-scopes.yml
- group: auth
  href: https://artifacts.apis.io/usebrains-app/authentication/usebrains-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usebrains-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/usebrains-app/security/usebrains-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usebrains-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usebrains.app/
created: '2026-11-27'
description: Brains is an AI‑assistant memory service that let users store project notes in portable Markdown, searchable across tools, and exportable for backup. Founded by Ian Jennings, the service launched to help AI assistants retain context but shut down at the end of 2026 due to insufficient sustainable revenue. The platform emphasized privacy, allowing users to export their data before the closure.
json_schemas:
- name: append_logInput
  property_count: 3
  slug: usebrains-app-append-log-input
- name: create_pageInput
  property_count: 5
  slug: usebrains-app-create-page-input
- name: create_pagesInput
  property_count: 4
  slug: usebrains-app-create-pages-input
- name: import_brain_sourceInput
  property_count: 9
  slug: usebrains-app-import-brain-source-input
- name: import_wikiInput
  property_count: 9
  slug: usebrains-app-import-wiki-input
- name: update_pageInput
  property_count: 6
  slug: usebrains-app-update-page-input
jsonld:
- class_count: 35
  name: Usebrains App Context
  property_count: 82
  slug: usebrains-app-context
layout: provider
modified: '2026-11-27'
name: Brains
nav: Providers
network: true
overview: 'Brains publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Auth API, Discovery API, Health API, and 3 more. Tagged areas include AI Assistant, Project Memory, and Data Export.


  The Brains catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Brains'' developer surface includes authentication and 16 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Brains API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 5
  slug: usebrains-app-rules
scopes:
- name: Brains Scopes
  scope_count: 2
  slug: usebrains-app-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 17.9
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 30.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.54
  coverage:
    artifact_dirs: 22
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 65.3
    developer_ergonomics: 17.9
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Brains Authentication
  slug: usebrains-app-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Brains Domain Security
  slug: usebrains-app-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: usebrains-app
tags:
- AI Assistant
- Project Memory
- Data Export
website: https://usebrains.app/
---
