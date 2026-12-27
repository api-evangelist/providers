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
  band_gated_from: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Axis Agentic Access
  operation_count: 15
  slug: useaxis-dev-agentic-access
  summary_line: 15 operations · 7 acting
api_count: 1
apis:
- baseURL: https://useaxis.dev
  baseurl_source: declared
  description: Key validity, plan and usage.
  name: Axis Account API
  slug: useaxis-dev-account-api
- baseURL: https://useaxis.dev
  baseurl_source: declared
  description: 'The shared job board: post work, claim it, finish it.'
  name: Axis Jobs API
  slug: useaxis-dev-jobs-api
- baseURL: https://useaxis.dev
  baseurl_source: declared
  description: Advisory per-file locks with tamper detection.
  name: Axis Locks API
  slug: useaxis-dev-locks-api
- baseURL: https://useaxis.dev
  baseurl_source: declared
  description: The same capabilities as MCP tools.
  name: Axis MCP API
  slug: useaxis-dev-mcp-api
- baseURL: https://useaxis.dev
  baseurl_source: declared
  description: Code retrieval over an indexed project. Requires Pro.
  name: Axis Search API
  slug: useaxis-dev-search-api
- baseURL: https://useaxis.dev
  baseurl_source: declared
  description: Presence and the shared notepad.
  name: Axis Team API
  slug: useaxis-dev-team-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/useaxis-dev/capabilities/useaxis-dev-capability-edges.yml
  title: Axis Business Capability Map
  type: CapabilityMap
  url: capabilities/useaxis-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/useaxis-dev/agentic-access/useaxis-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/useaxis-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/useaxis-dev/rules/useaxis-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/useaxis-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/useaxis-dev/json-ld/useaxis-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/useaxis-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/useaxis-dev/vocabulary/useaxis-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/useaxis-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/useaxis-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/useaxis-dev/data-model/useaxis-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/useaxis-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/useaxis-dev/errors/useaxis-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/useaxis-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/useaxis-dev/conformance/useaxis-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/useaxis-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/useaxis-dev/llms/useaxis-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/useaxis-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/useaxis-dev/well-known/useaxis-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/useaxis-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/useaxis-dev/hosts/useaxis-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/useaxis-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/useaxis-dev/vendors/useaxis-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/useaxis-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/useaxis-dev/packages/useaxis-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/useaxis-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/useaxis-dev/packages/useaxis-dev-packages.yml
  title: ''
  type: Packages
  url: packages/useaxis-dev-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://useaxis.dev/signup
- group: other
  title: ''
  type: Leadership
  url: https://useaxis.dev/team
- group: auth
  href: https://artifacts.apis.io/useaxis-dev/authentication/useaxis-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/useaxis-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/useaxis-dev/security/useaxis-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/useaxis-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://useaxis.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://useaxis.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://useaxis.dev/docs#getting-started
- group: operate
  title: ''
  type: Support
  url: https://useaxis.dev/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://useaxis.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://useaxis.dev/privacy
created: '2026-11-27'
description: Axis offers a coordination board that lets development teams manage multiple coding agents such as Claude, Cursor, Codex, and Windsurf on a shared interface. It provides per‑file advisory locks, a live notepad for real‑time sync, and both free open‑source local tooling and a hosted Pro tier with vector and full‑text code search. The service targets software engineering teams that need multi‑agent orchestration and conflict avoidance.
image: https://useaxis.dev/og.jpg
jsonld:
- class_count: 15
  name: Useaxis Dev Context
  property_count: 43
  slug: useaxis-dev-context
layout: provider
modified: '2026-11-27'
name: Axis
nav: Providers
network: true
overview: 'Axis publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Jobs API, Locks API, and 3 more. Tagged areas include Coordination, Multi-Agent, Code Search, and Open Source.


  The Axis catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Axis'' developer surface includes signup flow, authentication, documentation, getting-started guide, support, and 20 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 120
  extends:
  - spectral:oas
  name: Axis API Rules
  rule_count: 79
  severity_counts:
    error: 74
    hint: 0
    info: 2
    warn: 3
  slug: useaxis-dev-rules
scopes:
- name: Axis Scopes
  scope_count: 0
  slug: useaxis-dev-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.49
  coverage:
    artifact_dirs: 22
    catalog_earned: 43.8
    catalog_earned_first_party: 0.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 64.1
    developer_ergonomics: 45.9
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Axis Authentication
  slug: useaxis-dev-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Axis Domain Security
  slug: useaxis-dev-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: axis-api
  slug: useaxis-dev-axis-api
  url: https://artifacts.apis.io/useaxis-dev/skills/useaxis-dev-axis-api.md
slug: useaxis-dev
tags:
- Coordination
- Multi-Agent
- Code Search
- Open Source
website: https://useaxis.dev/
---
