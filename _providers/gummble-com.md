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
  - rate-limits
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
    cli: quarter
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 37.0
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The Gummble REST API provides access to apps, screens, flows, search and other resources. Documentation is at the API reference page.
  name: Gummble REST API
  slug: gummble-rest-api
- baseURL: https://api.gummble.com
  baseurl_source: declared
  description: 'Gummble API Reference API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Gummble API Reference API
  slug: api-api
- baseURL: https://api.gummble.com
  baseurl_source: declared
  description: 'Gummble core API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Gummble core API
  slug: core-api
- baseURL: https://api.gummble.com
  baseurl_source: declared
  description: 'Gummble MCP API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Gummble MCP API
  slug: mcp-api
artifact_total: 19
asyncapis:
- description: ''
  name: Gummble Com Webhooks
  slug: gummble-com-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/gummble-com/rate-limits/gummble-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gummble-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gummble-com/plans/gummble-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gummble-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gummble-com/rules/gummble-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gummble-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gummble-com/json-ld/gummble-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gummble-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gummble-com/vocabulary/gummble-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gummble-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gummble-com/asyncapi/gummble-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gummble-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/gummble-com/data-model/gummble-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gummble-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/gummble-com/cli/gummble-com-cli.yml
  title: ''
  type: CLI
  url: cli/gummble-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/gummble-com/changelog/gummble-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gummble-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/gummble-com/conventions/gummble-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gummble-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://gummble.com/security
- group: auth
  href: https://artifacts.apis.io/gummble-com/authentication/gummble-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gummble-com-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.gummble.com/docs/changelog
- group: design
  href: https://artifacts.apis.io/gummble-com/lifecycle/gummble-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gummble-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gummble-com/conformance/gummble-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gummble-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gummble-com/llms/gummble-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gummble-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gummble-com/well-known/gummble-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gummble-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gummble-com/hosts/gummble-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gummble-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gummble-com/vendors/gummble-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gummble-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gummble.com/terms
- group: operate
  title: ''
  type: Support
  url: https://gummble.com/support
- group: auth
  title: ''
  type: Security
  url: https://gummble.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gummble.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://gummble.com/categories/news
- group: start
  title: ''
  type: Login
  url: https://gummble.com/patterns/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gummble
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.gummble.com/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://gummble.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://gummble.com/categories/reference
- group: auth
  href: https://artifacts.apis.io/gummble-com/security/gummble-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gummble-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gummble-com/security/gummble-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gummble-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gummble.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://gummble.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://gummble.com/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://gummble.com/mcp
- group: other
  title: ''
  type: Apps
  url: https://gummble.com/apps
created: '2026-11-10'
description: Gummble is an organized library of 300,000+ real UI screenshots from shipped iOS, Android, and web apps. It provides designers with a curated collection of UI design inspiration, showcasing real app screens, flows, and patterns to help accelerate product design and improve user experience. The platform aims to make UI design inspiration accessible to every designer, offering searchable categories, tags, and high‑quality visuals. Founded to bridge the gap between design theory and real‑world implementations, Gummble continuously updates its library with fresh releases, ensuring designers have up‑to‑date references for modern app design trends.
image: https://gummble.com/og-image.png
json_schemas:
- name: GetApiV1AppsSlugoridResponse
  property_count: 10
  slug: gummble-com-get-api-v1-apps-slugorid-response
- name: GetApiV1FlowsIdResponse
  property_count: 1
  slug: gummble-com-get-api-v1-flows-id-response
- name: GetApiV1FlowsResponse
  property_count: 1
  slug: gummble-com-get-api-v1-flows-response
- name: GetAppsResponse
  property_count: 2
  slug: gummble-com-get-apps-response
- name: GetWellKnownOauthProtectedResourceMcpResponse
  property_count: 6
  slug: gummble-com-get-well-known-oauth-protected-resource-mcp-response
- name: PostMcpRequest
  property_count: 4
  slug: gummble-com-post-mcp-request
- name: PostOauthRegisterRequest
  property_count: 4
  slug: gummble-com-post-oauth-register-request
jsonld:
- class_count: 7
  name: Gummble Com Context
  property_count: 26
  slug: gummble-com-context
layout: provider
modified: '2026-11-10'
name: Gummble
nav: Providers
network: true
overview: 'Gummble is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including API Reference API, core API, MCP API, and 1 more. Tagged areas include Company, UI, Design, and Screenshots.


  The Gummble catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Gummble''s developer surface includes CLI, changelog, authentication, support, engineering blog, API reference, pricing, and 29 more developer resources.'
plans:
- name: Gummble Plans Pricing
  plan_count: 4
  slug: gummble-com-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 3
  name: Gummble Rate Limits
  slug: gummble-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Gummble API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: gummble-com-rules
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 55.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.58
  coverage:
    artifact_dirs: 27
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 33.7
    developer_ergonomics: 55.8
    discoverability: 71.4
    operational_transparency: 71.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.6
  provenance:
    conformance: first-party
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
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gummble-com/gummble-com-2026-12-08T213606.png
security:
- kind: authentication
  name: Gummble Authentication
  slug: gummble-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Gummble Domain Security
  slug: gummble-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Gummble Trust Center
  slug: gummble-com-trust-center
  summary_line: trust center published
slug: gummble-com
tags:
- Company
- UI
- Design
- Screenshots
website: https://gummble.com/
---
