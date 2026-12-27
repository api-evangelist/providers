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
api_count: 1
apis:
- baseURL: https://worklore.dev
  baseurl_source: declared
  description: Worklore API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Worklore API
  slug: worklore-dev-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/worklore-dev/rules/worklore-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/worklore-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/worklore-dev/json-ld/worklore-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/worklore-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/worklore-dev/vocabulary/worklore-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/worklore-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/worklore-dev/data-model/worklore-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/worklore-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/worklore-dev/conventions/worklore-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/worklore-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/worklore-dev/authentication/worklore-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/worklore-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/worklore-dev/conformance/worklore-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/worklore-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/worklore-dev/well-known/worklore-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/worklore-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/worklore-dev/hosts/worklore-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/worklore-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/worklore-dev/vendors/worklore-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/worklore-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://worklore.dev/terms.html
- group: auth
  title: ''
  type: Security
  url: https://worklore.dev/t/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://worklore.dev/privacy.html
- group: start
  title: ''
  type: Login
  url: https://worklore.dev/login
- group: docs
  title: ''
  type: Documentation
  url: https://worklore.dev/t/documentation
- group: auth
  href: https://artifacts.apis.io/worklore-dev/security/worklore-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worklore-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://worklore.dev/
coverage:
  checked: '2026-11-29'
  detail: Documentation is provided as HTML without a machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract.
  evidence:
  - status: 200
    url: https://worklore.dev/t/documentation
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Worklore is a platform that curates a library of stories and executable instructions people have taught their AI agents to perform. It showcases personal, reproducible workflows with verified counts, including failures, enabling agents to learn and act on real-world tasks. The site aggregates community‑submitted use‑cases, provides step‑by‑step guides, and offers an open catalog where developers can explore, remix, and run AI‑driven automation scripts across many domains.
image: https://worklore.dev/og.png
json_schemas:
- name: GetEventsIdResponse
  property_count: 1
  slug: worklore-dev-get-events-id-response
- name: PostApiOauthTokenResponse
  property_count: 3
  slug: worklore-dev-post-api-oauth-token-response
- name: PostApiV1AthleteIdEventsRequest
  property_count: 1
  slug: worklore-dev-post-api-v1-athlete-id-events-request
- name: PostAuthInitResponse
  property_count: 1
  slug: worklore-dev-post-auth-init-response
- name: PostEventsRequest
  property_count: 1
  slug: worklore-dev-post-events-request
- name: PostMcpRequest
  property_count: 4
  slug: worklore-dev-post-mcp-request
jsonld:
- class_count: 9
  name: Worklore Dev Context
  property_count: 11
  slug: worklore-dev-context
layout: provider
modified: '2026-11-28'
name: Worklore
nav: Providers
network: true
overview: 'Worklore is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Automation, Testing, Analytics, and OAuth.


  The Worklore catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Worklore''s developer surface includes authentication, documentation, and 15 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Worklore API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: worklore-dev-rules
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 27.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.65
  coverage:
    artifact_dirs: 16
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.6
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
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Worklore Authentication
  slug: worklore-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Worklore Domain Security
  slug: worklore-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: worklore-dev
tags:
- AI Agents
- Automation
- Testing
- Analytics
- OAuth
- Serverless
- Python
- Amazon Web Services
website: https://worklore.dev/
---
