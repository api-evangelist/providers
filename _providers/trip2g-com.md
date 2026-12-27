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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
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
    pagination_ratio: false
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides documentation for the Trip2g self‑hosted knowledge network platform.
  name: Trip2g Documentation API
  slug: trip2g-documentation-api
- description: trip2g API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: trip2g API
  slug: trip2g-com-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/trip2g-com/rules/trip2g-com-rules.yml
  title: ''
  type: Spectral
  url: rules/trip2g-com-rules.yml
- group: design
  href: https://artifacts.apis.io/trip2g-com/json-ld/trip2g-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trip2g-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/trip2g-com/vocabulary/trip2g-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trip2g-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/trip2g-com/data-model/trip2g-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trip2g-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/trip2g-com/cli/trip2g-com-cli.yml
  title: ''
  type: CLI
  url: cli/trip2g-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/trip2g-com/changelog/trip2g-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trip2g-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/trip2g-com/authentication/trip2g-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trip2g-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/trip2g-com/conformance/trip2g-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trip2g-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trip2g-com/llms/trip2g-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trip2g-com-llms.txt
- group: other
  href: https://artifacts.apis.io/trip2g-com/hosts/trip2g-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trip2g-com-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://trip2g.com/dev/webhooks
- group: operate
  title: ''
  type: Roadmap
  url: https://trip2g.com/en/user/roadmap
- group: other
  title: ''
  type: Leadership
  url: https://trip2g.com/demo/calls/en/categories/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://trip2g.com/en/changelog
- group: company
  title: ''
  type: Blog
  url: https://trip2g.com/demo/blog/layout_test
- group: auth
  href: https://artifacts.apis.io/trip2g-com/security/trip2g-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trip2g-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trip2g.com/
- group: docs
  title: ''
  type: Documentation
  url: https://trip2g.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://trip2g.com/en/user/getting_started
- group: operate
  title: ''
  type: Support
  url: https://trip2g.com/en/user/webhooks
created: '2026-11-27'
description: Trip2g provides an open-source, self‑hosted knowledge network for AI agents. It lets teams store, query, and share agent memories, templates, and dashboards via a simple markdown‑based interface. The platform runs as a single Go process, is MIT‑licensed, and includes tools for agent walks, webhooks, and federation across multiple bases.
image: https://trip2g.com/_system/assets/99c9bade54d71816c13b42bc52b821f2a00bc436fd0960f54a4799f03a495a2a/og.png
json_schemas:
- name: GetSystemFederationAdminResponse
  property_count: 4
  slug: trip2g-com-get-system-federation-admin-response
- name: PostDebugRunBlockRequest
  property_count: 4
  slug: trip2g-com-post-debug-run-block-request
- name: PostDebugRunBlockResponse
  property_count: 5
  slug: trip2g-com-post-debug-run-block-response
- name: PostV1ChatCompletionsRequest
  property_count: 6
  slug: trip2g-com-post-v1-chat-completions-request
- name: PostV1ChatCompletionsResponse
  property_count: 6
  slug: trip2g-com-post-v1-chat-completions-response
- name: PostWebhookRequest
  property_count: 3
  slug: trip2g-com-post-webhook-request
jsonld:
- class_count: 10
  name: Trip2G Com Context
  property_count: 29
  slug: trip2g-com-context
layout: provider
modified: '2026-11-27'
name: trip2g
nav: Providers
network: true
overview: 'trip2g is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Knowledge, Open Source, Artificial Intelligence, Self-Hosted, and Markdown.


  The trip2g catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  trip2g''s developer surface includes CLI, changelog, authentication, engineering blog, documentation, getting-started guide, support, and 13 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: trip2g API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 2
  slug: trip2g-com-rules
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 28.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.58
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 24.0
    developer_ergonomics: 48.8
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 27.6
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: trip2g Authentication
  slug: trip2g-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: trip2g Domain Security
  slug: trip2g-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: trip2g-com
tags:
- Knowledge
- Open Source
- Artificial Intelligence
- Self-Hosted
- Markdown
website: https://trip2g.com/
---
