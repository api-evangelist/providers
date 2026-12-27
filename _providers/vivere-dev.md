---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: half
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://vivere.dev
  baseurl_source: declared
  description: Vivere API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Vivere API
  slug: vivere-dev-api
artifact_total: 11
asyncapis:
- description: ''
  name: Vivere Dev Webhooks
  slug: vivere-dev-webhooks
common:
- group: design
  href: https://artifacts.apis.io/vivere-dev/rules/vivere-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/vivere-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/vivere-dev/json-ld/vivere-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vivere-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/vivere-dev/vocabulary/vivere-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vivere-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vivere-dev/asyncapi/vivere-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vivere-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vivere-dev/data-model/vivere-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vivere-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/vivere-dev/cli/vivere-dev-cli.yml
  title: ''
  type: CLI
  url: cli/vivere-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/vivere-dev/errors/vivere-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vivere-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vivere-dev/conformance/vivere-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vivere-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vivere-dev/llms/vivere-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vivere-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/vivere-dev/well-known/vivere-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vivere-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/vivere-dev/hosts/vivere-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vivere-dev-hosts.yml
- group: auth
  href: https://artifacts.apis.io/vivere-dev/security/vivere-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vivere-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vivere.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://vivere.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://vivere.dev/docs/quickstart
- group: start
  title: ''
  type: Login
  url: https://vivere.dev/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vivere.dev/privacy
- group: start
  title: ''
  type: SignUp
  url: https://vivere.dev/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vivere.dev/terms
coverage:
  checked: '2026-11-28'
  detail: The provider's documentation pages are HTML without any published OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://vivere.dev/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Vivere provides a platform for developers to integrate health and wellness data streams into their applications. The service offers secure APIs for user authentication, data ingestion, analytics, and real‑time notifications, supporting compliance with GDPR and HIPAA. With extensive documentation, SDKs, and a developer portal, Vivere enables rapid integration of personalized health insights, activity tracking, and medical record access for both consumer and enterprise solutions.
image: https://vivere.dev/static/og.png
json_schemas:
- name: PatchMonitorsIdRequest
  property_count: 18
  slug: vivere-dev-patch-monitors-id-request
- name: PostApiV1MonitorsRequest
  property_count: 6
  slug: vivere-dev-post-api-v1-monitors-request
- name: PostChannelsRequest
  property_count: 3
  slug: vivere-dev-post-channels-request
- name: PostHealthzRequest
  property_count: 6
  slug: vivere-dev-post-healthz-request
- name: PostMcpRequest
  property_count: 4
  slug: vivere-dev-post-mcp-request
- name: PostMonitorsRequest
  property_count: 19
  slug: vivere-dev-post-monitors-request
jsonld:
- class_count: 21
  name: Vivere Dev Context
  property_count: 30
  slug: vivere-dev-context
layout: provider
modified: '2026-11-28'
name: Vivere
nav: Providers
network: true
overview: 'Vivere is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Wellness, and Developer Portal.


  The Vivere catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Vivere''s developer surface includes CLI, documentation, getting-started guide, signup flow, and 15 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Vivere API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 3
  slug: vivere-dev-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 30.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.82
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.8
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vivere Domain Security
  slug: vivere-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vivere-dev
tags:
- Company
- Health
- Wellness
- Developer Portal
website: https://vivere.dev/
---
