---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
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
    error_semantics: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Toutiao account OAuth 2.0 and user-profile API, served from the open.snssdk.com host and documented on the Douyin Open Platform under the toutiao-or-xigua permission section. Supports the authorizatio
  name: Toutiao Open API (OAuth + User Profile)
  slug: toutiao-open-api-oauth-user-profile
- baseURL: https://open.snssdk.com
  baseurl_source: declared
  description: Toutiao API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-12); not the provider's own document.
  name: Toutiao API
  slug: toutiao-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/toutiao/rules/toutiao-rules.yml
  title: ''
  type: Spectral
  url: rules/toutiao-rules.yml
- group: design
  href: https://artifacts.apis.io/toutiao/json-ld/toutiao-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/toutiao-context.jsonld
- group: design
  href: https://artifacts.apis.io/toutiao/vocabulary/toutiao-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/toutiao-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/toutiao/data-model/toutiao-data-model.yml
  title: ''
  type: DataModel
  url: data-model/toutiao-data-model.yml
- group: start
  href: https://artifacts.apis.io/toutiao/sandbox/toutiao-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/toutiao-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/toutiao/lifecycle/toutiao-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/toutiao-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/toutiao/hosts/toutiao-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toutiao-hosts.yml
- group: auth
  href: https://artifacts.apis.io/toutiao/security/toutiao-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toutiao-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.toutiao.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open.toutiao.com/
- group: docs
  title: ''
  type: Documentation
  url: https://open.douyin.com/platform/resource/docs/develop/permission/toutiao-or-xigua/OAuth2.0/
- group: docs
  title: ''
  type: APIReference
  url: https://open.douyin.com/platform/resource/docs/ability/content-management/toutiao-publish-solution/
- group: start
  title: ''
  type: SignUp
  url: https://mp.toutiao.com/auth/page/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.toutiao.com/user_agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.toutiao.com/privacy_protection/
- group: auth
  href: https://artifacts.apis.io/toutiao/authentication/toutiao-authentication.yml
  title: ''
  type: Authentication
  url: authentication/toutiao-authentication.yml
- group: auth
  href: https://artifacts.apis.io/toutiao/scopes/toutiao-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/toutiao-scopes.yml
- group: design
  href: https://artifacts.apis.io/toutiao/errors/toutiao-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/toutiao-problem-types.yml
- group: design
  href: https://artifacts.apis.io/toutiao/conventions/toutiao-conventions.yml
  title: ''
  type: Conventions
  url: conventions/toutiao-conventions.yml
- group: design
  href: https://artifacts.apis.io/toutiao/lifecycle/toutiao-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/toutiao-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/toutiao/conformance/toutiao-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toutiao-conformance.yml
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/toutiao_stock/
- group: other
  href: https://artifacts.apis.io/toutiao/privacy/toutiao-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/toutiao-privacy-policy.yml
coverage:
  checked: '2026-08-05'
  detail: ByteDance documents the Toutiao OAuth and user-profile API publicly on the Douyin Open Platform and the endpoints answer live on open.snssdk.com, but no OpenAPI, AsyncAPI, GraphQL SDL, Postman collection or JSON Schema is published on any Toutiao, snssdk or ByteDance host — and open.douyin.com returns a 200 HTML single-page-app shell for /openapi.json and every /.well-known/ path, byte-identical to a nonexistent control path, so there is nothing for a machine to fetch.
  evidence:
  - status: 200
    url: https://open.snssdk.com/oauth/access_token/
  - status: 404
    url: https://open.snssdk.com/openapi.json
  - status: 200
    url: https://open.douyin.com/platform/resource/docs/develop/permission/toutiao-or-xigua/OAuth2.0/
  - status: 200
    url: https://open.douyin.com/openapi.json
  - status: 404
    url: https://www.toutiao.com/.well-known/agent-card.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-08-05'
description: 'Toutiao (今日头条) is ByteDance''s AI-driven content recommendation platform, launched in 2012, aggregating news, articles, short video and micro-posts into a personalized feed for hundreds of millions of readers in China. Creators publish through 头条号 (Toutiao Hao) accounts on mp.toutiao.com, and third-party developers integrate through the ByteDance open-platform stack: Toutiao account OAuth 2.0 and user-profile APIs served from open.snssdk.com and documented on the Douyin Open Platform under the toutiao-or-xigua section, a content-sync and video publishing surface available to approved applications, mini-programs via the ByteDance mini-app developer platform, and advertising APIs that have since migrated from ad.toutiao.com to OceanEngine (巨量引擎). Toutiao publishes no OpenAPI, AsyncAPI, llms.txt or A2A agent card; its developer program is registration- and approval-gated and its documentation is client-side rendered in Chinese.'
image: https://sf3-cdn-tos.douyinstatic.com/obj/eden-cn/uhbfnupkbps/toutiao_favicon.ico
json_schemas:
- name: PostOauthAccessTokenRequest
  property_count: 4
  slug: toutiao-post-oauth-access-token-request
- name: PostOauthClientTokenRequest
  property_count: 3
  slug: toutiao-post-oauth-client-token-request
- name: PostOauthRefreshTokenRequest
  property_count: 3
  slug: toutiao-post-oauth-refresh-token-request
- name: PostOauthRenewRefreshTokenRequest
  property_count: 2
  slug: toutiao-post-oauth-renew-refresh-token-request
- name: PostOauthRenewRefreshTokenResponse
  property_count: 2
  slug: toutiao-post-oauth-renew-refresh-token-response
- name: PostVideoDataResponse
  property_count: 28
  slug: toutiao-post-video-data-response
jsonld:
- class_count: 9
  name: Toutiao Context
  property_count: 17
  slug: toutiao-context
layout: provider
modified: '2026-08-05'
name: Toutiao
nav: Providers
network: true
overview: 'Toutiao is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, News, Content, Media, and Social.


  The Toutiao catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Toutiao''s developer surface includes sandbox, documentation, API reference, signup flow, authentication, and 18 more developer resources.'
random_paper: 13
rate_limits:
- limit_count: 0
  name: Toutiao Rate Limits
  slug: toutiao-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Toutiao API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: toutiao-rules
scopes:
- name: Toutiao Scopes
  scope_count: 1
  slug: toutiao-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 32.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.39
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 34.4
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/toutiao/toutiao-2026-09-02T164109.png
security:
- kind: authentication
  name: Toutiao Authentication
  slug: toutiao-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Toutiao Domain Security
  slug: toutiao-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: toutiao
tags:
- Company
- News
- Content
- Media
- Social
- Recommendations
- Publishing
- ByteDance
- China
- OAuth
- Authentication
website: https://www.toutiao.com/
---
