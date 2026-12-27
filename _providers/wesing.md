---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 84
  human_in_the_loop: 0
  name: WeSing Agentic Access
  operation_count: 85
  slug: wesing-agentic-access
  summary_line: 85 operations · 84 acting
api_count: 1
apis:
- baseURL: https://api.kg.qq.com/test
  baseurl_source: declared
  description: The 基础类 API from WeSing, for 基础类.
  name: WeSing 基础类 API
  slug: wesing-default-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/wesing/agentic-access/wesing-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wesing-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/wesing/rules/wesing-rules.yml
  title: ''
  type: Spectral
  url: rules/wesing-rules.yml
- group: design
  href: https://artifacts.apis.io/wesing/json-ld/wesing-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wesing-context.jsonld
- group: design
  href: https://artifacts.apis.io/wesing/vocabulary/wesing-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wesing-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wesing/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wesing/data-model/wesing-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wesing-data-model.yml
- group: operate
  href: https://artifacts.apis.io/wesing/changelog/wesing-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wesing-changelog.yml
- group: design
  href: https://artifacts.apis.io/wesing/conventions/wesing-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wesing-conventions.yml
- group: design
  href: https://artifacts.apis.io/wesing/conventions/wesing-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wesing-conventions.yml
- group: start
  href: https://artifacts.apis.io/wesing/sandbox/wesing-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/wesing-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/wesing/authentication/wesing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wesing-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wesing/scopes/wesing-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wesing-scopes.yml
- group: operate
  href: https://artifacts.apis.io/wesing/lifecycle/wesing-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/wesing-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wesing/lifecycle/wesing-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wesing-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wesing/errors/wesing-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/wesing-error-codes.yml
- group: design
  href: https://artifacts.apis.io/wesing/errors/wesing-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wesing-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wesing/conformance/wesing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wesing-conformance.yml
- group: other
  href: https://artifacts.apis.io/wesing/overlays/wesing-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wesing-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/wesing/hosts/wesing-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wesing-hosts.yml
- group: build
  href: https://artifacts.apis.io/wesing/integrations/wesing-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wesing-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/wesing/packages/wesing-packages.yml
  title: ''
  type: SDKs
  url: packages/wesing-packages.yml
- group: build
  href: https://artifacts.apis.io/wesing/packages/wesing-packages.yml
  title: ''
  type: Packages
  url: packages/wesing-packages.yml
- group: auth
  href: https://artifacts.apis.io/wesing/security/wesing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wesing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wesingapp.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wesingapp.com/policy?lang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wesingapp.com/privatepolicy?lang=en
- group: other
  title: ''
  type: CookiePolicy
  url: https://wesingapp.com/policy?lang=en&type=cookie
- group: operate
  title: ''
  type: Support
  url: https://wesingapp.com/wesingfeedback?lang=en
- group: other
  title: ''
  type: ParentCompany
  url: https://www.tencentmusic.com/en-us/
- group: other
  title: ''
  type: X-SecondaryMarketListing
  url: https://equityzen.com/company/wesing
created: '2026-12-25'
description: WeSing is the international social karaoke app from Tencent Music Entertainment (TME), operated by We Song (Hong Kong) Limited and known in China as 全民K歌 (Quanmin K Ge, kg.qq.com). It lets users sing along to a large song library with lyrics and audio effects, record and share their performances, join duets and party rooms, and livestream their own versions of popular songs. It ships as Android and iOS apps, with QR-code login on the web. Tencent launched it in 2014, and the EquityZen secondary-market listing it was harvested from places it in software, AI and data analytics. Its developer surface is the 全民K歌 IoT open platform for device makers, documented on Apifox with servers at api.kg.qq.com and iotapi.wesingapp.com.
image: https://aka.wesingcdn.com/b/assets/5addef1a9ce199c5a4450495d6bc7747.png
json_schemas:
- name: protocol.GetUserVipInfoRsp
  property_count: 13
  slug: wesing-protocol-get-user-vip-info-rsp
- name: protocol.GetWorkInfoRsp
  property_count: 23
  slug: wesing-protocol-get-work-info-rsp
- name: protocol.MultiPlaylistRsp
  property_count: 10
  slug: wesing-protocol-multi-playlist-rsp
- name: protocol.SearchReqV2
  property_count: 14
  slug: wesing-protocol-search-req-v2
- name: protocol.SongInfo
  property_count: 34
  slug: wesing-protocol-song-info
- name: protocol.UgcUploadReq
  property_count: 20
  slug: wesing-protocol-ugc-upload-req
jsonld:
- class_count: 117
  name: Wesing Context
  property_count: 311
  slug: wesing-context
layout: provider
modified: '2026-12-25'
name: WeSing
nav: Providers
network: true
overview: 'WeSing publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: 基础类 API. Tagged areas include Company, Karaoke, Music, Social Media, and Live Streaming.


  The WeSing catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WeSing''s developer surface includes changelog, sandbox, authentication, support, and 26 more developer resources.'
plans:
- name: WeSing Plans Pricing
  plan_count: 0
  slug: wesing-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: WeSing Rate Limits
  slug: wesing-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: WeSing API Rules
  rule_count: 51
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 7
  slug: wesing-rules
scopes:
- name: WeSing Scopes
  scope_count: 2
  slug: wesing-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.93
  coverage:
    artifact_dirs: 28
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 65.4
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: WeSing Authentication
  slug: wesing-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: WeSing Domain Security
  slug: wesing-domain-security
  summary_line: TLSv1.2 · DMARC
skill_count: 7
skills:
- name: wesing-browse-charts-playlists
  slug: wesing-browse-charts-playlists
  url: https://artifacts.apis.io/wesing/skills/wesing-browse-charts-playlists.md
- name: wesing-get-song-details
  slug: wesing-get-song-details
  url: https://artifacts.apis.io/wesing/skills/wesing-get-song-details.md
- name: wesing-manage-user-works
  slug: wesing-manage-user-works
  url: https://artifacts.apis.io/wesing/skills/wesing-manage-user-works.md
- name: wesing-pay-order-and-list
  slug: wesing-pay-order-and-list
  url: https://artifacts.apis.io/wesing/skills/wesing-pay-order-and-list.md
- name: wesing-qr-login-user-token
  slug: wesing-qr-login-user-token
  url: https://artifacts.apis.io/wesing/skills/wesing-qr-login-user-token.md
- name: wesing-search-and-play-song
  slug: wesing-search-and-play-song
  url: https://artifacts.apis.io/wesing/skills/wesing-search-and-play-song.md
- name: wesing-user-ugc-management
  slug: wesing-user-ugc-management
  url: https://artifacts.apis.io/wesing/skills/wesing-user-ugc-management.md
slug: wesing
tags:
- Company
- Karaoke
- Music
- Social Media
- Live Streaming
- Mobile App
- Consumer
- Tencent Music
website: https://www.wesingapp.com/
---
