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
  band_gated_from: agent-native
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only X (Twitter) data API providing profile and tweet data.
  name: XDataAPI.io API
  slug: xdataapiio-api
- baseURL: https://api.xdataapi.io
  baseurl_source: declared
  description: Read-only X (Twitter) data API. One credit is one tweet or one profile returned.
  name: xdataapi.io API API
  slug: xdataapi-io-api-api
artifact_total: 16
common:
- group: design
  href: https://artifacts.apis.io/xdataapi-io/rules/xdataapi-io-rules.yml
  title: ''
  type: Spectral
  url: rules/xdataapi-io-rules.yml
- group: design
  href: https://artifacts.apis.io/xdataapi-io/json-ld/xdataapi-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xdataapi-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/xdataapi-io/vocabulary/xdataapi-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xdataapi-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/xdataapi-io/conformance/xdataapi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xdataapi-io-conformance.yml
- group: operate
  href: https://artifacts.apis.io/xdataapi-io/rate-limits/xdataapi-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xdataapi-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/xdataapi-io/plans/xdataapi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xdataapi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/xdataapi-io/data-model/xdataapi-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xdataapi-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/xdataapi-io/conventions/xdataapi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xdataapi-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://xdataapi.io/terms
- group: auth
  href: https://artifacts.apis.io/xdataapi-io/authentication/xdataapi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xdataapi-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/xdataapi-io/lifecycle/xdataapi-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/xdataapi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/xdataapi-io/lifecycle/xdataapi-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/xdataapi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/xdataapi-io/errors/xdataapi-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xdataapi-io-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/xdataapi-io/llms/xdataapi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xdataapi-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/xdataapi-io/mcp/xdataapi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/xdataapi-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/xdataapi-io/well-known/xdataapi-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xdataapi-io-security.txt
- group: agent
  href: https://artifacts.apis.io/xdataapi-io/well-known/xdataapi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xdataapi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/xdataapi-io/hosts/xdataapi-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xdataapi-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/xdataapi-io/vendors/xdataapi-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xdataapi-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://xdataapi.io/status
- group: start
  title: ''
  type: Login
  url: https://xdataapi.io/login
- group: start
  title: ''
  type: GettingStarted
  url: https://xdataapi.io/docs/index
- group: auth
  href: https://artifacts.apis.io/xdataapi-io/security/xdataapi-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xdataapi-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xdataapi-io/security/xdataapi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xdataapi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xdataapi.io/
- group: docs
  title: ''
  type: Documentation
  url: https://xdataapi.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://xdataapi.io/reference
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xdataapi.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xdataapi.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://xdataapi.io/contact
created: '2026-11-28'
description: XDataAPI.io provides a read‑only HTTP API that returns public X (Twitter) data such as profiles, tweets, threads, replies, quotes, retweeters, followers, following and search results. The service is aimed at agents and developers who need flat Tweet and User objects without X credentials, offering per‑tweet or per‑profile credit pricing and no subscription or monthly cap. Credits never expire, empty results and failed requests are free, and a cache reduces cost for recent reads.
image: https://xdataapi.io/opengraph-image?6edd5b570e64018f
json_schemas:
- name: IdPage
  property_count: 7
  slug: xdataapi-io-id-page
- name: TimelineBatch
  property_count: 8
  slug: xdataapi-io-timeline-batch
- name: TweetBatch
  property_count: 8
  slug: xdataapi-io-tweet-batch
- name: TweetPage
  property_count: 7
  slug: xdataapi-io-tweet-page
- name: UserBatch
  property_count: 8
  slug: xdataapi-io-user-batch
- name: UserPage
  property_count: 7
  slug: xdataapi-io-user-page
jsonld:
- class_count: 11
  name: Xdataapi Io Context
  property_count: 62
  slug: xdataapi-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.xdataapi.io requiring an API key.
  name: XDataAPI.io MCP Server
  slug: xdataapi-io-mcp-yml
modified: '2026-11-28'
name: XDataAPI.io
nav: Providers
network: true
overview: 'XDataAPI.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include read-only API, Twitter Data, and Credit Pricing.


  The XDataAPI.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  XDataAPI.io''s developer surface includes authentication, getting-started guide, documentation, API reference, support, and 25 more developer resources.'
plans:
- name: XDataAPI.io Plans Pricing
  plan_count: 6
  slug: xdataapi-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 3
  name: XDataAPI.io Rate Limits
  slug: xdataapi-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: XDataAPI.io API Rules
  rule_count: 65
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 1
  slug: xdataapi-io-rules
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.59
  coverage:
    artifact_dirs: 23
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 44.2
    discoverability: 76.7
    operational_transparency: 59.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.6
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: XDataAPI.io Authentication
  slug: xdataapi-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: XDataAPI.io Domain Security
  slug: xdataapi-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: XDataAPI.io Vulnerability Disclosure
  slug: xdataapi-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: xdataapi-io
tags:
- read-only API
- Twitter Data
- Credit Pricing
website: https://xdataapi.io/
---
