---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: HTTP API reference for Pinthread, providing endpoints for threads, comments, and project management.
  name: Pinthread HTTP API
  slug: pinthread-http-api
- description: 'Pinthread API as documented publicly: 15 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: Pinthread API
  slug: pinthread-dev-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/pinthread-dev/plans/pinthread-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pinthread-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pinthread-dev/rules/pinthread-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/pinthread-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/pinthread-dev/json-ld/pinthread-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pinthread-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/pinthread-dev/vocabulary/pinthread-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pinthread-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pinthread-dev/data-model/pinthread-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pinthread-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pinthread-dev/changelog/pinthread-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pinthread-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/pinthread-dev/conventions/pinthread-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pinthread-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pinthread-dev/authentication/pinthread-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pinthread-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/pinthread-dev/lifecycle/pinthread-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pinthread-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pinthread-dev/conformance/pinthread-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pinthread-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pinthread-dev/llms/pinthread-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pinthread-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/pinthread-dev/hosts/pinthread-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pinthread-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/pinthread-dev/vendors/pinthread-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pinthread-dev-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://pinthread.dev/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://pinthread.dev/changelog/
- group: auth
  href: https://artifacts.apis.io/pinthread-dev/security/pinthread-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pinthread-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pinthread.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://pinthread.dev/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://pinthread.dev/mcp-server/
- group: start
  title: ''
  type: GettingStarted
  url: https://pinthread.dev/install/
- group: operate
  title: ''
  type: Support
  url: https://pinthread.dev/faq/
- group: company
  title: ''
  type: Blog
  url: https://pinthread.dev/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://pinthread.dev/status/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pinthread.dev/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pinthread.dev/terms/
coverage:
  checked: '2026-11-21'
  detail: API documentation is HTML only and the expected OpenAPI JSON endpoint returns 404.
  evidence:
  - status: 404
    url: https://pinthread.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Pinthread provides visual feedback for AI coding agents by allowing developers to embed comment threads directly onto web pages. Users can sign up, create projects, and integrate a single script tag to collect feedback, track issues, and enable agents like Claude Code, Codex, or Cursor to read and respond to comments. The platform offers free and paid plans, detailed guides, and a MCP server for token‑based access, aiming to streamline the loop between website users and AI‑driven development tools.
image: https://pinthread.dev/og.png
json_schemas:
- name: GetEventsResponse
  property_count: 3
  slug: pinthread-dev-get-events-response
- name: PatchThreadsIdRequest
  property_count: 9
  slug: pinthread-dev-patch-threads-id-request
- name: PostAdminThreadsPurgeResponse
  property_count: 3
  slug: pinthread-dev-post-admin-threads-purge-response
- name: PostMcpRequest
  property_count: 4
  slug: pinthread-dev-post-mcp-request
- name: PostMcpResponse
  property_count: 5
  slug: pinthread-dev-post-mcp-response
- name: PostThreadsRequest
  property_count: 3
  slug: pinthread-dev-post-threads-request
jsonld:
- class_count: 12
  name: Pinthread Dev Context
  property_count: 28
  slug: pinthread-dev-context
layout: provider
modified: '2026-11-21'
name: Pinthread
nav: Providers
network: true
overview: 'Pinthread is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Feedback, Web, and Development.


  The Pinthread catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pinthread''s developer surface includes changelog, authentication, pricing, documentation, API reference, getting-started guide, support, and 18 more developer resources.'
plans:
- name: Pinthread Plans Pricing
  plan_count: 3
  slug: pinthread-dev-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Pinthread API Rules
  rule_count: 42
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 2
  slug: pinthread-dev-rules
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 39.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.82
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 46.5
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.8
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
  name: Pinthread Authentication
  slug: pinthread-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pinthread Domain Security
  slug: pinthread-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pinthread-dev
tags:
- Company
- Artificial Intelligence
- Feedback
- Web
- Development
website: https://pinthread.dev/
---
