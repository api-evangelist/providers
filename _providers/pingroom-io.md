---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: documented
    idempotency: derived
    markdown_negotiation: true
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
  score: 40.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: PingRoom provides a developer API referenced on the developers page, but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec is published.
  name: PingRoom API
  slug: pingroom-api
- baseURL: https://api.pingroom.io
  baseurl_source: declared
  description: 'PingRoom API as documented publicly: 73 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: PingRoom API
  slug: pingroom-io-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/pingroom-io/rules/pingroom-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pingroom-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pingroom-io/json-ld/pingroom-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pingroom-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/pingroom-io/vocabulary/pingroom-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pingroom-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pingroom-io/data-model/pingroom-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pingroom-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/pingroom-io/cli/pingroom-io-cli.yml
  title: ''
  type: CLI
  url: cli/pingroom-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/pingroom-io/changelog/pingroom-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pingroom-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/pingroom-io/conventions/pingroom-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pingroom-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/pingroom-io/conventions/pingroom-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pingroom-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pingroom-io/authentication/pingroom-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pingroom-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/pingroom-io/conformance/pingroom-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pingroom-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pingroom-io/llms/pingroom-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pingroom-io-llms.txt
- group: other
  href: https://artifacts.apis.io/pingroom-io/a2a/pingroom-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pingroom-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/pingroom-io/well-known/pingroom-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pingroom-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pingroom-io/hosts/pingroom-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pingroom-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/pingroom-io/vendors/pingroom-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pingroom-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/pingroom-io/packages/pingroom-io-packages.yml
  title: ''
  type: Packages
  url: packages/pingroom-io-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://pingroom.io/documents/webhooks
- group: auth
  title: ''
  type: Security
  url: https://pingroom.io/security
- group: build
  title: ''
  type: SDKs
  url: https://pingroom.io/sdk
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pingroom
- group: auth
  href: https://artifacts.apis.io/pingroom-io/security/pingroom-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pingroom-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pingroom.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pingroom.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://pingroom.io/documents
- group: docs
  title: ''
  type: APIReference
  url: https://pingroom.io/developers
- group: operate
  title: ''
  type: Support
  url: https://pingroom.io/support
- group: company
  title: ''
  type: Blog
  url: https://pingroom.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pingroom.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pingroom.io/policy
- group: operate
  title: ''
  type: StatusPage
  url: https://pingroom.io/status
coverage:
  checked: '2026-11-21'
  detail: The developers page lists API, OAuth, MCP, SDK & CLI references but provides no machine‑readable contract.
  evidence:
  - status: 200
    url: https://pingroom.io/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PingRoom provides short-form communication platforms enabling users to share quick updates, ask questions, and coordinate activities in real-time rooms. The service supports various use cases such as family coordination, community alerts, and team collaboration, offering features like one‑tap confirmations, live activities, and integrations for iOS and Android apps. PingRoom emphasizes privacy, accessibility, and easy onboarding, with public documentation, developer resources, and open APIs for building extensions and automations.
image: https://pingroom.io/og-v2.png
json_schemas:
- name: PostApiAgentHandoffsRequest
  property_count: 5
  slug: pingroom-io-post-api-agent-handoffs-request
- name: PostApiAgentMcpRequest
  property_count: 4
  slug: pingroom-io-post-api-agent-mcp-request
- name: PostApiAgentRoomsInvitecodeLiveRequest
  property_count: 4
  slug: pingroom-io-post-api-agent-rooms-invitecode-live-request
- name: PostApiAgentRoomsInvitecodeQuestionsRequest
  property_count: 3
  slug: pingroom-io-post-api-agent-rooms-invitecode-questions-request
- name: PostHandoffsRequest
  property_count: 8
  slug: pingroom-io-post-handoffs-request
- name: PutApiAgentRoomsInvitecodeMetricsKeyRequest
  property_count: 4
  slug: pingroom-io-put-api-agent-rooms-invitecode-metrics-key-request
jsonld:
- class_count: 32
  name: Pingroom Io Context
  property_count: 60
  slug: pingroom-io-context
layout: provider
modified: '2026-11-21'
name: PingRoom
nav: Providers
network: true
overview: 'PingRoom is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Communications, Short-form, Messaging, and Collaboration.


  The PingRoom catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PingRoom''s developer surface includes CLI, changelog, authentication, documentation, API reference, support, engineering blog, and 23 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: PingRoom API Rules
  rule_count: 45
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 5
  slug: pingroom-io-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 15.1
      score: 27.3
      weight: 0.15
    base: 36.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.64
  coverage:
    artifact_dirs: 24
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 26.5
    developer_ergonomics: 60.5
    discoverability: 55.4
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PingRoom Authentication
  slug: pingroom-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PingRoom Domain Security
  slug: pingroom-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pingroom-io
tags:
- Communications
- Short-form
- Messaging
- Collaboration
website: https://pingroom.io/
---
