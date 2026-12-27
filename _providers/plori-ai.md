---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.plori.ai/v1
  baseurl_source: declared
  description: 'Plori API as documented publicly: 93 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: Plori API
  slug: plori-ai-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/plori-ai/capabilities/plori-ai-capability-edges.yml
  title: Plori Business Capability Map
  type: CapabilityMap
  url: capabilities/plori-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/plori-ai/plans/plori-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plori-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/plori-ai/rules/plori-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/plori-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/plori-ai/json-ld/plori-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/plori-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/plori-ai/vocabulary/plori-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plori-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/plori-ai/data-model/plori-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plori-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/plori-ai/cli/plori-ai-cli.yml
  title: ''
  type: CLI
  url: cli/plori-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/plori-ai/conventions/plori-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/plori-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/plori-ai/conventions/plori-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plori-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://plori.ai/abuse
- group: design
  href: https://artifacts.apis.io/plori-ai/conformance/plori-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plori-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/plori-ai/llms/plori-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plori-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/plori-ai/well-known/plori-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/plori-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/plori-ai/well-known/plori-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plori-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/plori-ai/hosts/plori-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plori-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/plori-ai/vendors/plori-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/plori-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plori.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://plori.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plori.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://plori.ai/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://plori.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://plori.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://plori.ai/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://plori.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/plori-ai/security/plori-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/plori-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/plori-ai/security/plori-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plori-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plori.ai/
coverage:
  checked: '2026-11-21'
  detail: Documentation at https://plori.ai/docs is served as a JavaScript-rendered page, preventing machine-readable extraction.
  evidence:
  - status: 200
    url: https://plori.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: Plori provides cloud workspaces for AI agents, allowing developers to run tasks, store files, and manage versions in a scalable environment. The platform offers free and paid plans with usage credits, persistent storage, and easy integration via APIs, enabling automation and orchestration of AI-driven workflows.
image: https://plori.ai/icon.svg
json_schemas:
- name: GetV1WorkspacesWorkspaceidHistoryResponse
  property_count: 4
  slug: plori-ai-get-v1-workspaces-workspaceid-history-response
- name: PostV1InvitationsAcceptResponse
  property_count: 2
  slug: plori-ai-post-v1-invitations-accept-response
- name: PostV1UsersUseridMembersRequest
  property_count: 2
  slug: plori-ai-post-v1-users-userid-members-request
- name: PostV1WorkspacesResponse
  property_count: 4
  slug: plori-ai-post-v1-workspaces-response
- name: PostV1WorkspacesWorkspaceidRunsRequest
  property_count: 2
  slug: plori-ai-post-v1-workspaces-workspaceid-runs-request
- name: PostV1WorkspacesWorkspaceidRunsResponse
  property_count: 4
  slug: plori-ai-post-v1-workspaces-workspaceid-runs-response
jsonld:
- class_count: 15
  name: Plori Ai Context
  property_count: 22
  slug: plori-ai-context
layout: provider
modified: '2026-11-21'
name: Plori
nav: Providers
network: true
overview: 'Plori is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Cloud, Workspace, Automation, and Platform.


  The Plori catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Plori''s developer surface includes CLI, support, pricing, documentation, engineering blog, getting-started guide, API reference, and 20 more developer resources.'
plans:
- name: Plori Plans Pricing
  plan_count: 3
  slug: plori-ai-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Plori API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: plori-ai-rules
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 38.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.06
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 44.2
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Plori Domain Security
  slug: plori-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Plori Vulnerability Disclosure
  slug: plori-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: plori-ai
tags:
- Artificial Intelligence
- Cloud
- Workspace
- Automation
- Platform
website: https://plori.ai/
---
