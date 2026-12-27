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
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Panes API provides endpoints for managing panes, as documented in the API reference at https://getpanes.com/docs/api.
  name: Panes API
  slug: panes-api
- description: 'Panes API as documented publicly: 37 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Panes API
  slug: getpanes-com-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/getpanes-com/rules/getpanes-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getpanes-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getpanes-com/json-ld/getpanes-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getpanes-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getpanes-com/vocabulary/getpanes-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getpanes-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getpanes-com/data-model/getpanes-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getpanes-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/getpanes-com/conformance/getpanes-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getpanes-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getpanes-com/well-known/getpanes-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getpanes-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getpanes-com/hosts/getpanes-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getpanes-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getpanes-com/vendors/getpanes-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getpanes-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getpanes.com/terms
- group: operate
  title: ''
  type: Support
  url: https://getpanes.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getpanes.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://getpanes.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://getpanes.com/pane-types/news
- group: start
  title: ''
  type: Login
  url: https://getpanes.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://getpanes.com/docs/api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://getpanes.com/developers
- group: auth
  href: https://artifacts.apis.io/getpanes-com/security/getpanes-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getpanes-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getpanes.com/
coverage:
  checked: '2026-11-10'
  detail: The provider's docs are available as HTML and markdown but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec is published.
  evidence:
  - status: 200
    url: https://getpanes.com/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: 'getpanes-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://getpanes.com/hero-feed.png
json_schemas:
- name: GetApiV1AuthTokensResponse
  property_count: 5
  slug: getpanes-com-get-api-v1-auth-tokens-response
- name: GetApiV1PanesTypesResponse
  property_count: 4
  slug: getpanes-com-get-api-v1-panes-types-response
- name: PostApiV1AuthTokensResponse
  property_count: 4
  slug: getpanes-com-post-api-v1-auth-tokens-response
- name: PostApiV1DevicesResponse
  property_count: 7
  slug: getpanes-com-post-api-v1-devices-response
- name: PostApiV1FeedItemsRequest
  property_count: 9
  slug: getpanes-com-post-api-v1-feed-items-request
- name: PostApiV1WebhooksRevenuecatRequest
  property_count: 5
  slug: getpanes-com-post-api-v1-webhooks-revenuecat-request
jsonld:
- class_count: 45
  name: Getpanes Com Context
  property_count: 53
  slug: getpanes-com-context
layout: provider
modified: '2026-11-10'
name: Panes
nav: Providers
network: true
overview: 'Panes is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Private Feed, Automation, and Developer Tools.


  The Panes catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Panes'' developer surface includes support, pricing, documentation, and 15 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Panes API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 3
  slug: getpanes-com-rules
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 25.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.42
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 23.3
    discoverability: 41.1
    operational_transparency: 0.0
  previous_composite: 26.4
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getpanes-com/getpanes-com-2026-12-08T212138.png
security:
- kind: domain-security
  name: Panes Domain Security
  slug: getpanes-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getpanes-com
tags:
- Private Feed
- Automation
- Developer Tools
website: https://getpanes.com/
---
