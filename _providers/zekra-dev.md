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
    cli: three_quarters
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
    openapi_examples: verified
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
  score: 48.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 4
  name: Zekra Agentic Access
  operation_count: 24
  slug: zekra-dev-agentic-access
  summary_line: 24 operations · 15 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://mcp.zekra.dev
  baseurl_source: declared
  description: The Account API from Zekra, for account.
  name: Zekra Account API
  slug: zekra-dev-account-api
- baseURL: https://mcp.zekra.dev
  baseurl_source: declared
  description: The Admin API from Zekra, for admin.
  name: Zekra Admin API
  slug: zekra-dev-admin-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/zekra-dev/capabilities/zekra-dev-capability-edges.yml
  title: Zekra Business Capability Map
  type: CapabilityMap
  url: capabilities/zekra-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zekra-dev/agentic-access/zekra-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zekra-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/zekra-dev/rules/zekra-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/zekra-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/zekra-dev/json-ld/zekra-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zekra-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/zekra-dev/vocabulary/zekra-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zekra-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zekra-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zekra-dev/data-model/zekra-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zekra-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/zekra-dev/cli/zekra-dev-cli.yml
  title: ''
  type: CLI
  url: cli/zekra-dev-cli.yml
- group: auth
  href: https://artifacts.apis.io/zekra-dev/authentication/zekra-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zekra-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/zekra-dev/errors/zekra-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zekra-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zekra-dev/conformance/zekra-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zekra-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zekra-dev/llms/zekra-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zekra-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/zekra-dev/well-known/zekra-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zekra-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/zekra-dev/hosts/zekra-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zekra-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/zekra-dev/vendors/zekra-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zekra-dev-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.zekra.dev/en/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fadymondy
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/fadymondy/zekra/releases/latest
- group: auth
  href: https://artifacts.apis.io/zekra-dev/security/zekra-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zekra-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zekra.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://zekra.dev/en/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.zekra.dev
- group: start
  title: ''
  type: GettingStarted
  url: https://zekra.dev/en
- group: operate
  title: ''
  type: Support
  url: https://zekra.dev/en/contact
- group: company
  title: ''
  type: Blog
  url: https://zekra.dev/en/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zekra.dev/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zekra.dev/en/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://zekra.dev/graphql
  - status: null
    url: https://app.zekra.dev/graphql
  - status: null
    url: https://mcp.zekra.dev/openapi.json
  - status: null
    url: https://mcp.zekra.dev/graphql
  - status: 401
    url: https://zekra.dev/mcp
  - status: 401
    url: https://app.zekra.dev/api/mcp
  reason: partner-login
  state: gated
created: '2026-11-29'
description: Zekra provides long-term memory for AI agents over the MCP platform, offering vector and BM25 hybrid recall, entity graph storage, and tools for developers to integrate persistent memory into AI applications. It supports self‑hosting under AGPL‑3.0, a hosted console, and a REST API, with SDKs for Claude, Gemini, Cursor, and more. The service includes OCR, embeddings, reranking, and a community‑driven ecosystem.
image: https://zekra.dev/brand/og.png
json_schemas:
- name: Account-deleteRequest
  property_count: 4
  slug: zekra-dev-account-delete-request
- name: AccountPrefs
  property_count: 4
  slug: zekra-dev-account-prefs
- name: AccountProfile
  property_count: 8
  slug: zekra-dev-account-profile
- name: DeleteState
  property_count: 6
  slug: zekra-dev-delete-state
- name: ExportState
  property_count: 6
  slug: zekra-dev-export-state
- name: SessionsOutBody
  property_count: 5
  slug: zekra-dev-sessions-out-body
jsonld:
- class_count: 29
  name: Zekra Dev Context
  property_count: 59
  slug: zekra-dev-context
layout: provider
modified: '2026-11-29'
name: Zekra
nav: Providers
network: true
overview: 'Zekra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Account API and Admin API. Tagged areas include Artificial Intelligence, Memory, MCP, Vector Search, and Open Source.


  The Zekra catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zekra''s developer surface includes CLI, authentication, changelog, documentation, API reference, getting-started guide, support, and 20 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Zekra API Rules
  rule_count: 36
  severity_counts:
    error: 31
    hint: 0
    info: 2
    warn: 3
  slug: zekra-dev-rules
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.3
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 64.1
    developer_ergonomics: 54.1
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Zekra Authentication
  slug: zekra-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Zekra Domain Security
  slug: zekra-dev-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: zekra-dev-export-account-data
  slug: zekra-dev-export-account-data
  url: https://artifacts.apis.io/zekra-dev/skills/zekra-dev-export-account-data.md
slug: zekra-dev
tags:
- Artificial Intelligence
- Memory
- MCP
- Vector Search
- Open Source
website: https://zekra.dev/
---
