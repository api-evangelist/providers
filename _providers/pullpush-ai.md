---
access_model:
  confidence: high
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
  - sandbox
  trial: false
  try_now: true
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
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
  score: 23.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: PullPush API provides endpoints for managing integrations, syncs, and data flows. Documentation is available at the API reference page.
  name: PullPush API
  slug: pullpush-api
- baseURL: https://api.pullpush.ai
  baseurl_source: declared
  description: 'PullPush API as documented publicly: 49 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: PullPush API
  slug: pullpush-ai-api
artifact_total: 16
asyncapis:
- description: ''
  name: Pullpush Ai Webhooks
  slug: pullpush-ai-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/pullpush-ai/plans/pullpush-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pullpush-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pullpush-ai/rules/pullpush-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/pullpush-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/pullpush-ai/json-ld/pullpush-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pullpush-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/pullpush-ai/vocabulary/pullpush-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pullpush-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pullpush-ai/asyncapi/pullpush-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pullpush-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pullpush-ai/data-model/pullpush-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pullpush-ai-data-model.yml
- group: start
  href: https://artifacts.apis.io/pullpush-ai/sandbox/pullpush-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pullpush-ai-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://pullpush.ai/security
- group: auth
  href: https://artifacts.apis.io/pullpush-ai/authentication/pullpush-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pullpush-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/pullpush-ai/errors/pullpush-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pullpush-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pullpush-ai/conformance/pullpush-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pullpush-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pullpush-ai/llms/pullpush-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pullpush-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/pullpush-ai/well-known/pullpush-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pullpush-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/pullpush-ai/well-known/pullpush-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pullpush-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/pullpush-ai/hosts/pullpush-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pullpush-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pullpush.ai/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://pullpush.ai/status
- group: auth
  title: ''
  type: Security
  url: https://pullpush.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pullpush.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://pullpush.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.pullpush.ai/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://pullpush.ai/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://pullpush.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://pullpush.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://pullpush.ai/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/pullpush-ai/security/pullpush-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pullpush-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pullpush-ai/security/pullpush-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pullpush-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pullpush-ai/security/pullpush-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pullpush-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pullpush.ai/
coverage:
  checked: '2026-11-22'
  detail: API reference page is a JavaScript‑rendered SPA, preventing automated retrieval of a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://pullpush.ai/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: PullPush is an AI‑native integration platform that connects any system to any system. Built by Kaduno in Norway, it provides deterministic runtime, sandbox environments, and a suite of MCP tools for building, previewing, and running data syncs across e‑commerce, ERP, and SaaS applications. The service emphasizes security with per‑tenant AES‑256‑GCM encryption, dead‑letter queues, and circuit‑breaker architecture, while offering a no‑code UI, AI‑assisted connector generation, and extensive documentation for developers.
image: https://pullpush.ai/og-image.png
json_schemas:
- name: GetApiV1TenantsTenantidFlowsFlowidPreviewResponse
  property_count: 3
  slug: pullpush-ai-get-api-v1-tenants-tenantid-flows-flowid-preview-response
- name: PostApiSandboxResponse
  property_count: 8
  slug: pullpush-ai-post-api-sandbox-response
- name: PostApiV1EventsRequest
  property_count: 5
  slug: pullpush-ai-post-api-v1-events-request
- name: PostApiV1TenantsTenantidEventsRequest
  property_count: 4
  slug: pullpush-ai-post-api-v1-tenants-tenantid-events-request
- name: PostApiV1TenantsTenantidFlowsFlowidApprovalsRejectRequest
  property_count: 4
  slug: pullpush-ai-post-api-v1-tenants-tenantid-flows-flowid-approvals-reject-request
- name: PostApiV1TenantsTenantidOperationsRequest
  property_count: 13
  slug: pullpush-ai-post-api-v1-tenants-tenantid-operations-request
jsonld:
- class_count: 34
  name: Pullpush Ai Context
  property_count: 72
  slug: pullpush-ai-context
layout: provider
modified: '2026-11-22'
name: PullPush
nav: Providers
network: true
overview: 'PullPush is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Integration, Artificial Intelligence, Automation, Data Sync, and Software-as-a-Service.


  The PullPush catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PullPush''s developer surface includes sandbox, authentication, pricing, documentation, changelog, engineering blog, getting-started guide, and 22 more developer resources.'
plans:
- name: PullPush Plans Pricing
  plan_count: 3
  slug: pullpush-ai-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: PullPush API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 3
  slug: pullpush-ai-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.55
      facet: regulatory
      mean: 15.1
      score: 32.1
      weight: 0.15
    base: 50.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.68
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 36.8
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PullPush Authentication
  slug: pullpush-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: PullPush Domain Security
  slug: pullpush-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: PullPush Vulnerability Disclosure
  slug: pullpush-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: PullPush Trust Center
  slug: pullpush-ai-trust-center
  summary_line: GDPR
slug: pullpush-ai
tags:
- Integration
- Artificial Intelligence
- Automation
- Data Sync
- Software-as-a-Service
website: https://pullpush.ai/
---
