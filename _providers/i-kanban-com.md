---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 30.3
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: API documented at iKanban documentation site.
  name: iKanban API
  slug: ikanban-api
- baseURL: https://mcp.i-kanban.com
  baseurl_source: declared
  description: 'iKanban core API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: iKanban core API
  slug: core-api
- baseURL: https://mcp.i-kanban.com
  baseurl_source: declared
  description: 'iKanban react rust fullstack API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: iKanban react rust fullstack API
  slug: react-rust-fullstack-api
- baseURL: https://mcp.i-kanban.com
  baseurl_source: declared
  description: 'iKanban settings API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: iKanban settings API
  slug: settings-api
artifact_total: 18
common:
- group: commercial
  href: https://artifacts.apis.io/i-kanban-com/plans/i-kanban-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/i-kanban-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/i-kanban-com/rules/i-kanban-com-rules.yml
  title: ''
  type: Spectral
  url: rules/i-kanban-com-rules.yml
- group: design
  href: https://artifacts.apis.io/i-kanban-com/json-ld/i-kanban-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/i-kanban-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/i-kanban-com/vocabulary/i-kanban-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/i-kanban-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/i-kanban-com/data-model/i-kanban-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/i-kanban-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/i-kanban-com/authentication/i-kanban-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/i-kanban-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/i-kanban-com/conformance/i-kanban-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/i-kanban-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/i-kanban-com/llms/i-kanban-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/i-kanban-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/i-kanban-com/well-known/i-kanban-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/i-kanban-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/i-kanban-com/hosts/i-kanban-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/i-kanban-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/i-kanban-com/vendors/i-kanban-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/i-kanban-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://i-kanban.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://i-kanban.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://i-kanban.com/docs/teams-projects/releases
- group: start
  title: ''
  type: GettingStarted
  url: https://i-kanban.com/docs/getting-started/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://dev.i-kanban.com/
- group: auth
  href: https://artifacts.apis.io/i-kanban-com/security/i-kanban-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/i-kanban-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://i-kanban.com/
coverage:
  checked: '2026-11-12'
  detail: Documentation pages are public HTML but no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract was found.
  evidence:
  - status: 200
    url: https://i-kanban.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: iKanban provides AI‑enhanced task and project management for engineering teams. It integrates AI agents like Claude, Copilot, Antigravity and Codex to pick up tasks, open pull requests and report back on the team board, streamlining workflow and boosting productivity across the software development lifecycle.
image: https://i-kanban.com/og-image.png
json_schemas:
- name: GetTasksIdResponse
  property_count: 3
  slug: i-kanban-com-get-tasks-id-response
- name: PostTagsRequest
  property_count: 1
  slug: i-kanban-com-post-tags-request
- name: PostTagsResponse
  property_count: 1
  slug: i-kanban-com-post-tags-response
- name: PostTasksRequest
  property_count: 1
  slug: i-kanban-com-post-tasks-request
- name: PostTasksResponse
  property_count: 3
  slug: i-kanban-com-post-tasks-response
- name: PutApiTagsUuidRequest
  property_count: 2
  slug: i-kanban-com-put-api-tags-uuid-request
- name: PutApiTagsUuidResponse
  property_count: 2
  slug: i-kanban-com-put-api-tags-uuid-response
- name: PutTagsTagidRequest
  property_count: 1
  slug: i-kanban-com-put-tags-tagid-request
- name: PutTagsTagidResponse
  property_count: 1
  slug: i-kanban-com-put-tags-tagid-response
jsonld:
- class_count: 9
  name: I Kanban Com Context
  property_count: 9
  slug: i-kanban-com-context
layout: provider
modified: '2026-11-11'
name: iKanban
nav: Providers
network: true
overview: 'iKanban is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including core API, react rust fullstack API, settings API, and 1 more. Tagged areas include Artificial Intelligence, Project Management, Task Automation, Software Development, and Collaboration.


  The iKanban catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  iKanban''s developer surface includes authentication, pricing, changelog, getting-started guide, documentation, and 13 more developer resources.'
plans:
- name: iKanban Plans Pricing
  plan_count: 3
  slug: i-kanban-com-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: iKanban API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 1
  slug: i-kanban-com-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 15.1
      score: 12.9
      weight: 0.15
    base: 31.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.88
  coverage:
    artifact_dirs: 18
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 26.3
    developer_ergonomics: 23.3
    discoverability: 69.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/i-kanban-com/i-kanban-com-2026-12-08T215713.png
security:
- kind: authentication
  name: iKanban Authentication
  slug: i-kanban-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: iKanban Domain Security
  slug: i-kanban-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: i-kanban-com
tags:
- Artificial Intelligence
- Project Management
- Task Automation
- Software Development
- Collaboration
website: https://i-kanban.com/
---
