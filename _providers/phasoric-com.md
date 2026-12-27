---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    idempotency: derived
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
  score: 31.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Phasoric platform providing access to intelligence layer, AI‑generated insights and integration endpoints.
  name: Phasoric API
  slug: phasoric-api
- description: 'Phasoric API as documented publicly: 39 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Phasoric API
  slug: phasoric-com-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/phasoric-com/plans/phasoric-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/phasoric-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/phasoric-com/rules/phasoric-com-rules.yml
  title: ''
  type: Spectral
  url: rules/phasoric-com-rules.yml
- group: design
  href: https://artifacts.apis.io/phasoric-com/json-ld/phasoric-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/phasoric-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/phasoric-com/vocabulary/phasoric-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/phasoric-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/phasoric-com/data-model/phasoric-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/phasoric-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/phasoric-com/changelog/phasoric-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/phasoric-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/phasoric-com/conventions/phasoric-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/phasoric-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/phasoric-com/conventions/phasoric-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/phasoric-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/phasoric-com/authentication/phasoric-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/phasoric-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/phasoric-com/conformance/phasoric-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/phasoric-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/phasoric-com/llms/phasoric-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/phasoric-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/phasoric-com/well-known/phasoric-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/phasoric-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/phasoric-com/hosts/phasoric-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/phasoric-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/phasoric-com/vendors/phasoric-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/phasoric-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://phasoric.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://phasoric.com/policies/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://phasoric.com/help
- group: operate
  title: ''
  type: StatusPage
  url: https://phasoric.com/status
- group: auth
  title: ''
  type: Security
  url: https://phasoric.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://phasoric.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://phasoric.com/pricing
- group: start
  title: ''
  type: Login
  url: https://phasoric.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://phasoric.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://phasoric.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://phasoric.com/guides/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developers.phasoric.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.phasoric.com/rest-api
- group: auth
  href: https://artifacts.apis.io/phasoric-com/security/phasoric-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phasoric-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://phasoric.com/
coverage:
  checked: '2026-11-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 200
    url: https://developers.phasoric.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Phasoric provides an intelligence layer that aggregates AI‑generated insights, memory, and context across tools and workflows. It offers a unified hub for personal and enterprise knowledge, enabling durable memory, AI‑assisted decision making, and seamless integration with desktop, mobile, and web applications. The platform emphasizes privacy‑first architecture and supports features like AI agent memory, e‑signatures, and private exchange for secure collaboration.
image: https://phasoric.com/og-image.png
json_schemas:
- name: GetApiDevNotesResponse
  property_count: 5
  slug: phasoric-com-get-api-dev-notes-response
- name: PatchApiDevAutomationTriggersIdRequest
  property_count: 1
  slug: phasoric-com-patch-api-dev-automation-triggers-id-request
- name: PostApiDevAutomationEndpointsRequest
  property_count: 1
  slug: phasoric-com-post-api-dev-automation-endpoints-request
- name: PostApiDevNotesRequest
  property_count: 5
  slug: phasoric-com-post-api-dev-notes-request
- name: PostApiDevTransactionsRequest
  property_count: 3
  slug: phasoric-com-post-api-dev-transactions-request
- name: PostApiHandoffsRequest
  property_count: 13
  slug: phasoric-com-post-api-handoffs-request
jsonld:
- class_count: 12
  name: Phasoric Com Context
  property_count: 29
  slug: phasoric-com-context
layout: provider
modified: '2026-11-20'
name: Phasoric
nav: Providers
network: true
overview: 'Phasoric is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Knowledge Management, Privacy, and Integration.


  The Phasoric catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Phasoric''s developer surface includes changelog, authentication, support, pricing, engineering blog, getting-started guide, documentation, and 22 more developer resources.'
plans:
- name: Phasoric Plans Pricing
  plan_count: 5
  slug: phasoric-com-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Phasoric API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: phasoric-com-rules
score:
  band: developing
  composite: 45.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    base: 43.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.71
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 46.5
    discoverability: 64.3
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.7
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
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Phasoric Authentication
  slug: phasoric-com-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Phasoric Domain Security
  slug: phasoric-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: phasoric-com
tags:
- Company
- Artificial Intelligence
- Knowledge Management
- Privacy
- Integration
website: https://phasoric.com/
---
