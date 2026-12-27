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
  score: 14.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Serverless function platform API
  name: TauFunctions API
  slug: taufunctions-api
- description: 'TauFunctions API as documented publicly: 14 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: TauFunctions API
  slug: taufunctions-com-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/taufunctions-com/capabilities/taufunctions-com-capability-edges.yml
  title: TauFunctions Business Capability Map
  type: CapabilityMap
  url: capabilities/taufunctions-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/taufunctions-com/rules/taufunctions-com-rules.yml
  title: ''
  type: Spectral
  url: rules/taufunctions-com-rules.yml
- group: design
  href: https://artifacts.apis.io/taufunctions-com/json-ld/taufunctions-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/taufunctions-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/taufunctions-com/vocabulary/taufunctions-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/taufunctions-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/taufunctions-com/data-model/taufunctions-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taufunctions-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/taufunctions-com/authentication/taufunctions-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taufunctions-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/taufunctions-com/conformance/taufunctions-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taufunctions-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/taufunctions-com/hosts/taufunctions-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taufunctions-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/taufunctions-com/packages/taufunctions-com-packages.yml
  title: ''
  type: SDKs
  url: packages/taufunctions-com-packages.yml
- group: build
  href: https://artifacts.apis.io/taufunctions-com/packages/taufunctions-com-packages.yml
  title: ''
  type: Packages
  url: packages/taufunctions-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.taufunctions.com/
- group: start
  title: ''
  type: Login
  url: https://taufunctions.com/login
- group: auth
  href: https://artifacts.apis.io/taufunctions-com/security/taufunctions-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taufunctions-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taufunctions.com/
- group: docs
  title: ''
  type: APIReference
  url: https://taufunctions.com/docs/quickstart.html
- group: start
  title: ''
  type: GettingStarted
  url: https://taufunctions.com/get-started
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taufunctions.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taufunctions.com/terms.html
coverage:
  checked: '2026-11-25'
  detail: All API endpoints require an API key obtained via a login page, blocking unauthenticated discovery.
  evidence:
  - status: 200
    url: https://taufunctions.com/login
  reason: auth-required
  state: gated
created: '2026-11-25'
description: TauFunctions provides a serverless function platform that simplifies deployment by allowing developers to create, deploy, and invoke functions with a single HTTP POST request. The service abstracts away the complexities of AWS Lambda, CloudFormation, and related infrastructure, offering instant warm starts, automatic scaling to zero when idle, and per‑invocation billing. It supports multiple Node.js runtimes and aims to reduce deployment time from minutes to seconds, targeting solo developers, teams, and enterprises seeking a streamlined, cost‑effective compute solution.
image: https://prodmedia.tyga.host/public/tyga.cloud/landing/taufunctions.com/og-image.png
json_schemas:
- name: GetSaasApiV1SdkTauFunctionsIdResponse
  property_count: 3
  slug: taufunctions-com-get-saas-api-v1-sdk-tau-functions-id-response
- name: GetSaasApiV1SdkTauFunctionsIdStatsResponse
  property_count: 7
  slug: taufunctions-com-get-saas-api-v1-sdk-tau-functions-id-stats-response
- name: PostSaasApiV1SdkTauFunctionsFnIdLogsRequest
  property_count: 5
  slug: taufunctions-com-post-saas-api-v1-sdk-tau-functions-fn-id-logs-request
- name: PostSaasApiV1SdkTauFunctionsIdInvokeRequest
  property_count: 1
  slug: taufunctions-com-post-saas-api-v1-sdk-tau-functions-id-invoke-request
- name: PostSaasApiV1SdkTauFunctionsIdInvokeResponse
  property_count: 6
  slug: taufunctions-com-post-saas-api-v1-sdk-tau-functions-id-invoke-response
- name: PostSaasApiV1SdkTauFunctionsRequest
  property_count: 4
  slug: taufunctions-com-post-saas-api-v1-sdk-tau-functions-request
jsonld:
- class_count: 15
  name: Taufunctions Com Context
  property_count: 25
  slug: taufunctions-com-context
layout: provider
modified: '2026-11-25'
name: TauFunctions
nav: Providers
network: true
overview: 'TauFunctions is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Serverless, Functions, Cloud, and Platform.


  The TauFunctions catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TauFunctions'' developer surface includes authentication, API reference, getting-started guide, and 15 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: TauFunctions API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: taufunctions-com-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 29.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.02
  coverage:
    artifact_dirs: 18
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 37.2
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.0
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TauFunctions Authentication
  slug: taufunctions-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TauFunctions Domain Security
  slug: taufunctions-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: taufunctions-com
tags:
- Serverless
- Functions
- Cloud
- Platform
website: https://taufunctions.com/
---
