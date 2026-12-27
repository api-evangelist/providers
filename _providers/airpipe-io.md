---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: API reference for AirPipe platform, documented at the developer docs.
  name: AirPipe API
  slug: airpipe-api
- baseURL: https://app.airpipe.io
  baseurl_source: declared
  description: 'Air Pipe Examples API as documented publicly: 28 operations. Contract generated from the documentation by API Evangelist (2026-11-01); not the provider''s own document.'
  name: Air Pipe Examples API
  slug: examples-api
- baseURL: https://app.airpipe.io
  baseurl_source: declared
  description: 'Air Pipe tutorial API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-01); not the provider''s own document.'
  name: Air Pipe tutorial API
  slug: tutorial-api
artifact_total: 20
common:
- group: operate
  href: https://artifacts.apis.io/airpipe-io/rate-limits/airpipe-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/airpipe-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/airpipe-io/rules/airpipe-io-rules.yml
  title: ''
  type: Spectral
  url: rules/airpipe-io-rules.yml
- group: design
  href: https://artifacts.apis.io/airpipe-io/json-ld/airpipe-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/airpipe-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/airpipe-io/vocabulary/airpipe-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/airpipe-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/airpipe-io/data-model/airpipe-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/airpipe-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/airpipe-io/authentication/airpipe-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airpipe-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/airpipe-io/conformance/airpipe-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airpipe-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/airpipe-io/llms/airpipe-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airpipe-io-llms.txt
- group: other
  href: https://artifacts.apis.io/airpipe-io/hosts/airpipe-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/airpipe-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/airpipe-io/vendors/airpipe-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/airpipe-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://airpipe.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://airpipe.io/privacy/
- group: company
  title: ''
  type: Blog
  url: https://airpipe.io/blog/
- group: auth
  href: https://artifacts.apis.io/airpipe-io/security/airpipe-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airpipe-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://airpipe.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.airpipe.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.airpipe.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.airpipe.io/docs/install
- group: commercial
  title: ''
  type: Pricing
  url: https://airpipe.io/#pricing
- group: commercial
  href: https://artifacts.apis.io/airpipe-io/terms/airpipe-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/airpipe-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/airpipe-io/privacy/airpipe-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airpipe-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/airpipe-io/eligibility/airpipe-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/airpipe-io-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/airpipe-io/data-license/airpipe-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/airpipe-io-data-license.yml
coverage:
  detail: Documentation is served as JavaScript-rendered pages, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://docs.airpipe.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-01'
description: Air Pipe provides a unified backend platform for building APIs, workflow automation, and AI agents. It offers a single binary service with built‑in OpenAPI, Prometheus metrics, OpenTelemetry tracing, webhooks, real‑time MQTT/WebSocket support, and MCP tool integration. Users can self‑host or run in the cloud, configure authentication via JWT or API keys, and leverage AI‑assisted config generation. The platform targets backend engineers, B2B API teams, and AI/MCP developers, emphasizing extensibility, observability, and secure defaults.
image: https://airpipe.io/banner1.jpg
json_schemas:
- name: GetGraphqlUsersResponse
  property_count: 4
  slug: airpipe-io-get-graphql-users-response
- name: GetTutorialCsvCatToApiResponse
  property_count: 1
  slug: airpipe-io-get-tutorial-csv-cat-to-api-response
- name: GetTutorialJsonCatToApiResponse
  property_count: 2
  slug: airpipe-io-get-tutorial-json-cat-to-api-response
- name: GetTutorialXmlCatToApiResponse
  property_count: 1
  slug: airpipe-io-get-tutorial-xml-cat-to-api-response
- name: PostApiPostsCreateRequest
  property_count: 6
  slug: airpipe-io-post-api-posts-create-request
- name: PostApiUsersCreateRequest
  property_count: 3
  slug: airpipe-io-post-api-users-create-request
- name: PostJobsStatusResponse
  property_count: 7
  slug: airpipe-io-post-jobs-status-response
- name: PostJobsSubmitResponse
  property_count: 2
  slug: airpipe-io-post-jobs-submit-response
- name: PostTutorialWebhookRequest
  property_count: 2
  slug: airpipe-io-post-tutorial-webhook-request
- name: PostTutorialWebhookResponse
  property_count: 2
  slug: airpipe-io-post-tutorial-webhook-response
- name: PostYourOrgUuidStagingTutorialWebhookResponse
  property_count: 2
  slug: airpipe-io-post-your-org-uuid-staging-tutorial-webhook-response
- name: PutApiPostsUpdateRequest
  property_count: 4
  slug: airpipe-io-put-api-posts-update-request
jsonld:
- class_count: 37
  name: Airpipe Io Context
  property_count: 40
  slug: airpipe-io-context
layout: provider
modified: '2026-11-01'
name: Air Pipe
nav: Providers
network: true
overview: 'Air Pipe is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Examples API, tutorial API, and 1 more. Tagged areas include Platform, Automation, Artificial Intelligence, Backend, and Company.


  The Air Pipe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Air Pipe''s developer surface includes authentication, engineering blog, documentation, API reference, getting-started guide, pricing, and 17 more developer resources.'
random_paper: 7
rate_limits:
- limit_count: 1
  name: Air Pipe Rate Limits
  slug: airpipe-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Air Pipe API Rules
  rule_count: 13
  severity_counts:
    error: 9
    hint: 0
    info: 3
    warn: 1
  slug: airpipe-io-rules
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 34.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.82
  coverage:
    artifact_dirs: 24
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 41.9
    discoverability: 69.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/airpipe-io/airpipe-io-2026-12-08T092402.png
security:
- kind: authentication
  name: Air Pipe Authentication
  slug: airpipe-io-authentication
  summary_line: 9 schemes
- kind: domain-security
  name: Air Pipe Domain Security
  slug: airpipe-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: airpipe-io
tags:
- Platform
- Automation
- Artificial Intelligence
- Backend
- Company
website: https://airpipe.io/
---
