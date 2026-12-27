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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Cueston provides a REST API for creating and managing AI‑driven product tours, tooltips, banners and other onboarding assets.
  name: Cueston API
  slug: cueston-api
- baseURL: https://app.cueston.com
  baseurl_source: declared
  description: Cueston REST API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-12); not the provider's own document.
  name: Cueston REST API
  slug: api-api
- baseURL: https://app.cueston.com
  baseurl_source: declared
  description: Cueston core API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-12); not the provider's own document.
  name: Cueston core API
  slug: core-api
- baseURL: https://app.cueston.com
  baseurl_source: declared
  description: Cueston Webhooks API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-12); not the provider's own document.
  name: Cueston Webhooks API
  slug: webhooks-api
artifact_total: 19
asyncapis:
- description: ''
  name: Cueston Com Webhooks
  slug: cueston-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/cueston-com/plans/cueston-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cueston-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cueston-com/rules/cueston-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cueston-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cueston-com/json-ld/cueston-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cueston-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/cueston-com/vocabulary/cueston-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cueston-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cueston-com/asyncapi/cueston-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cueston-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cueston-com/data-model/cueston-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cueston-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/cueston-com/cli/cueston-com-cli.yml
  title: ''
  type: CLI
  url: cli/cueston-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/cueston-com/changelog/cueston-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cueston-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/cueston-com/authentication/cueston-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cueston-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/cueston-com/conformance/cueston-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cueston-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cueston-com/llms/cueston-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cueston-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/cueston-com/well-known/cueston-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cueston-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cueston-com/hosts/cueston-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cueston-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cueston-com/vendors/cueston-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cueston-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://cueston.com/product/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cueston.com/terms
- group: operate
  title: ''
  type: Support
  url: https://cueston.com/help
- group: auth
  title: ''
  type: Security
  url: https://cueston.com/product/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://cueston.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://cueston.com/docs/mcp/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://cueston.com/tools/onboarding-grader
- group: auth
  href: https://artifacts.apis.io/cueston-com/security/cueston-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cueston-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cueston.com
- group: docs
  title: ''
  type: Documentation
  url: https://cueston.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://cueston.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://cueston.com/blog
coverage:
  checked: '2026-12-12'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://cueston.com/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-12'
description: Cueston is an AI demo and user onboarding platform for SaaS. It provides AI agents that give website visitors live, interactive product demos, and guides users with in‑app tours, checklists, and an AI assistant after signup. The platform also offers product analytics, session recordings, and A/B testing, positioning itself as an affordable alternative to Appcues, Pendo and Userpilot, with a free tier and paid plans starting at $39 per month.
image: https://cueston.com/images/og-image.jpg
json_schemas:
- name: GetApiSegmentsTraitsResponse
  property_count: 6
  slug: cueston-com-get-api-segments-traits-response
- name: GetApiSegments1EstimateResponse
  property_count: 4
  slug: cueston-com-get-api-segments1-estimate-response
- name: GetApiSegments1Response
  property_count: 10
  slug: cueston-com-get-api-segments1-response
- name: GetSegmentsIdEstimateResponse
  property_count: 12
  slug: cueston-com-get-segments-id-estimate-response
- name: PatchApiSegments1Response
  property_count: 10
  slug: cueston-com-patch-api-segments1-response
- name: PostApiMcpRequest
  property_count: 3
  slug: cueston-com-post-api-mcp-request
- name: PostApiSegmentsResponse
  property_count: 10
  slug: cueston-com-post-api-segments-response
- name: PostApiWebhooksIdRotateSecretRequest
  property_count: 1
  slug: cueston-com-post-api-webhooks-id-rotate-secret-request
- name: PostApiWebhooksRequest
  property_count: 2
  slug: cueston-com-post-api-webhooks-request
jsonld:
- class_count: 11
  name: Cueston Com Context
  property_count: 36
  slug: cueston-com-context
layout: provider
modified: '2026-12-12'
name: Cueston
nav: Providers
network: true
overview: 'Cueston is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including REST API, core API, Webhooks API, and 1 more. Tagged areas include Company, Artificial Intelligence, Software-as-a-Service, Demo, and Onboarding.


  The Cueston catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cueston''s developer surface includes CLI, changelog, authentication, support, API reference, getting-started guide, documentation, and 19 more developer resources.'
plans:
- name: Cueston Plans Pricing
  plan_count: 6
  slug: cueston-com-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Cueston API Rules
  rule_count: 45
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 5
  slug: cueston-com-rules
score:
  band: developing
  composite: 42.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 41.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.63
  coverage:
    artifact_dirs: 22
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 33.9
    developer_ergonomics: 55.8
    discoverability: 69.6
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.6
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
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cueston Authentication
  slug: cueston-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cueston Domain Security
  slug: cueston-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cueston-com
tags:
- Company
- Artificial Intelligence
- Software-as-a-Service
- Demo
- Onboarding
website: https://cueston.com
---
