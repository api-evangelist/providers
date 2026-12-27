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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: WeChat Agentic Access
  operation_count: 3
  slug: wechat-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: Backend HTTPS/JSON APIs that Mini Program operators call from their own servers to authenticate user sessions (code2Session), mint access tokens, send customer service and template/subscription messag
  name: WeChat Mini Programs Server API
  slug: wechat-mini-programs-server-api
- description: Client-side JavaScript API exposed inside the WeChat runtime to Mini Programs and Mini Games. Covers network (wx.request, wx.downloadFile, wx.uploadFile), storage, UI / navigation, media (audio, video
  name: WeChat Mini Programs Client API
  slug: wechat-mini-programs-client-api
- baseURL: https://api.mch.weixin.qq.com
  baseurl_source: declared
  description: WeChat Pay's third-generation REST API for mainland-China direct-connect merchants. Authenticates with merchant API certificates and platform-key signed requests over HTTPS/JSON. Covers JSAPI / Native
  name: WeChat Pay APIv3 (Direct-Connect Merchant)
  slug: wechat-pay-apiv3-direct-merchant
- description: WeChat Pay's APIv3 in "service provider" mode, used by payment platforms and ISVs to onboard and operate sub-merchants. Adds combined-order JSAPI/Native/App payments, sub-merchant onboarding ("特约商户进件"
  name: WeChat Pay APIv3 (Service Provider / Partner)
  slug: wechat-pay-apiv3-service-provider
- description: Cross-border WeChat Pay surface for international institutions and merchants accepting payments from WeChat users outside mainland China. Provides a "universal version for global institutions and merc
  name: WeChat Pay Global v3 API
  slug: wechat-pay-global-v3
- description: OAuth 2.0 authorization flow exposed by the WeChat Open Platform for native iOS, Android, and HarmonyOS apps. Apps redirect into WeChat to obtain an authorization code, then exchange it via `https://a
  name: WeChat Open Platform — Mobile App Login (OAuth 2.0)
  slug: wechat-open-platform-mobile-login
- description: Web-based OAuth 2.0 login that renders a WeChat QR code on third-party websites. End users scan the code in WeChat to authenticate; the website receives a code on its callback URL and exchanges it for
  name: WeChat Open Platform — Website Login (QR OAuth)
  slug: wechat-open-platform-website-login
- description: API surface that lets authorized ISVs operate Official Accounts and Mini Programs on behalf of merchant clients ("代商家调用接口"). Covers merchant authorization onboarding, developing Mini Programs on behal
  name: WeChat Open Platform — Third-Party Platform API
  slug: wechat-open-platform-third-party
- baseURL: https://api.weixin.qq.com
  baseurl_source: declared
  description: HTTPS/JSON APIs for WeChat Official Accounts (Subscription Accounts and Service Accounts) — the publishing surface used by media, brands, and businesses to reach WeChat followers. Surface includes use
  name: WeChat Official Accounts API
  slug: wechat-official-accounts-api
- baseURL: https://qyapi.weixin.qq.com
  baseurl_source: declared
  description: Server API for Enterprise WeChat / WeCom — Tencent's enterprise collaboration suite. All calls are HTTPS/JSON, UTF-8 encoded, and require an access token. Covers Contacts management (members, departme
  name: WeChat Work (WeCom) API
  slug: wechat-work-api
- description: WeChat Cloud Hosting (微信云托管) is Tencent's cloud-native, ops-free container deployment service tightly integrated into the WeChat ecosystem. Documented as "a cloud-native, operations-free, highly avail
  name: WeChat Cloud Hosting API
  slug: wechat-cloud-hosting-api
- description: WeChat Channels (视频号) is WeChat's short-video and livestreaming product. The developer surface — exposed through the Mini Programs platform and Channels merchant tools — covers livestream room creatio
  name: WeChat Channels (Video Accounts) Developer Surface
  slug: wechat-channels-api
- description: WeChat Shop (微信小店) is WeChat's unified merchant storefront tying together Mini Programs, Channels livestreaming, Official Accounts, and WeChat Search. APIs cover product (SPU/SKU) management, order li
  name: WeChat Shop (微信小店) API
  slug: wechat-shop-api
- baseURL: https://api.weixin.qq.com
  baseurl_source: declared
  description: Application-level access token management.
  name: WeChat Access Token API
  phrasing_intents:
  - id: getAccessToken
    intent: Get the global access token for a Mini Program
    question: How do I get a global access token for my WeChat Mini Program?
  phrasing_ops: 1
  slug: wechat-access-token-api
- baseURL: https://api.weixin.qq.com
  baseurl_source: declared
  description: Mini Program login and session exchange.
  name: WeChat Login API
  phrasing_intents:
  - id: code2Session
    intent: Exchange a login code for openid and session key
    question: How do I turn a temporary login code from a WeChat Mini Program into an openid and session key?
  phrasing_ops: 1
  slug: wechat-login-api
- baseURL: https://api.weixin.qq.com
  baseurl_source: declared
  description: User identity (UnionID) lookups.
  name: WeChat User Information API
  phrasing_intents:
  - id: getPaidUnionId
    intent: Get a user's UnionID after a WeChat Pay purchase
    question: How do I get a user's UnionID after they paid in my WeChat Mini Program?
  phrasing_ops: 1
  slug: wechat-user-information-api
artifact_total: 47
asyncapis:
- description: AsyncAPI description of the publicly documented WeChat (Weixin) webhook surfaces. WeChat does not expose a public WebSocket / streaming endpoint for third-party developers — its event-driven surface i
  name: WeChat Webhooks (Official Accounts, WeChat Pay APIv3, WeCom)
  slug: wechat-webhooks-asyncapi
- description: ''
  name: Wechat Webhooks
  slug: wechat-webhooks
collections:
- collection_type: open
  name: WeChat Mini Program Server API (subset) Access Token API
  slug: open-wechat-access-token-api
- collection_type: open
  name: WeChat Mini Program Server API (subset) Access Token Login API
  slug: open-wechat-login-api
- collection_type: open
  name: WeChat Mini Program Server API (subset) Access Token User Information API
  slug: open-wechat-user-information-api
- collection_type: open
  name: WeChat Mini Program Server API (subset)
  slug: open-wechat
common:
- group: operate
  href: https://artifacts.apis.io/wechat/rate-limits/wechat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wechat-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/wechat/asyncapi/wechat-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wechat-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/wechat/changelog/wechat-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wechat-changelog.yml
- group: auth
  href: https://artifacts.apis.io/wechat/authentication/wechat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wechat-authentication.yml
- group: design
  href: https://artifacts.apis.io/wechat/rules/wechat-rules.yml
  title: ''
  type: Spectral
  url: rules/wechat-rules.yml
- group: design
  href: https://artifacts.apis.io/wechat/rules/wechat-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/wechat-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/wechat/json-ld/wechat-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wechat-context.jsonld
- group: design
  href: https://artifacts.apis.io/wechat/vocabulary/wechat-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wechat-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wechat/asyncapi/wechat-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/wechat-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/wechat/data-model/wechat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wechat-data-model.yml
- group: design
  href: https://artifacts.apis.io/wechat/conformance/wechat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wechat-conformance.yml
- group: other
  href: https://artifacts.apis.io/wechat/overlays/wechat-access-token-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wechat-access-token-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/wechat/well-known/wechat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wechat-well-known.yml
- group: other
  href: https://artifacts.apis.io/wechat/hosts/wechat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wechat-hosts.yml
- group: build
  href: https://artifacts.apis.io/wechat/integrations/wechat-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/wechat-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/wechat/packages/wechat-packages.yml
  title: ''
  type: Packages
  url: packages/wechat-packages.yml
- group: other
  href: https://artifacts.apis.io/wechat/capabilities/wechat-capability-edges.yml
  title: WeChat Business Capability Map
  type: CapabilityMap
  url: capabilities/wechat-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wechat/agentic-access/wechat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wechat-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wechat/security/wechat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wechat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wechat.com/
- group: start
  title: ''
  type: Portal
  url: https://weixin.qq.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.weixin.qq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.weixin.qq.com/doc/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.weixin.qq.com/miniprogram/en/dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.weixin.qq.com/miniprogram/en/dev/framework/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://developers.weixin.qq.com/community/develop/doc
- group: other
  title: ''
  type: Hub
  url: https://developers.weixin.qq.com/community/
- group: start
  title: ''
  type: Console
  url: https://mp.weixin.qq.com/
- group: start
  title: ''
  type: Portal
  url: https://pay.weixin.qq.com/
- group: start
  title: ''
  type: Login
  url: https://pay.weixin.qq.com/index.php/core/home/login
- group: start
  title: ''
  type: Portal
  url: https://work.weixin.qq.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.work.weixin.qq.com/
- group: start
  title: ''
  type: Portal
  url: https://open.weixin.qq.com/
- group: start
  title: ''
  type: Portal
  url: https://channels.weixin.qq.com/
- group: start
  title: ''
  type: Portal
  url: https://cloud.weixin.qq.com/
- group: start
  title: ''
  type: Portal
  url: https://shop.weixin.qq.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wechat-miniprogram
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wechatpay-apiv3
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/wechat-miniprogram/miniprogram-demo
- group: build
  title: ''
  type: SDKs
  url: https://github.com/wechat-miniprogram/weui-miniprogram
- group: build
  title: ''
  type: SDKs
  url: https://github.com/wechat-miniprogram/api-typings
- group: build
  title: ''
  type: SDKs
  url: https://github.com/wechat-miniprogram/threejs-miniprogram
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Tencent/weui
- group: build
  title: ''
  type: SDKs
  url: https://github.com/wechatpay-apiv3/wechatpay-java
- group: build
  title: ''
  type: SDKs
  url: https://github.com/wechatpay-apiv3/wechatpay-go
- group: build
  title: ''
  type: SDKs
  url: https://github.com/wechatpay-apiv3/wechatpay-php
- group: build
  title: ''
  type: SDKs
  url: https://github.com/wechatpay-apiv3/wechatpay-apache-httpclient
- group: build
  title: ''
  type: SDKs
  url: https://github.com/wechatpay-apiv3/wechatpay-guzzle-middleware
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/wechatpay-apiv3/wechatpay-postman-script
- group: build
  title: ''
  type: CLI
  url: https://github.com/wechatpay-apiv3/CertificateDownloader
- group: operate
  title: ''
  type: IDESupport
  url: https://developers.weixin.qq.com/miniprogram/dev/devtools/devtools.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.weixin.qq.com/agreement?lang=en_US
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tencent.com/en-us/privacy-policy.html
- group: operate
  title: ''
  type: Support
  url: https://kf.qq.com/
- group: operate
  title: ''
  type: Support
  url: https://service.weixin.qq.com/
- group: other
  title: ''
  type: Notes
  url: ''
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wechatpay-apiv3/wechatpay-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wechat-miniprogram/ai-mode-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wechat-miniprogram/skyline-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wechatpay-apiv3/wechatpay-global-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wechat-miniprogram/ai-mode-demo
coverage:
  checked: '2026-12-12'
  detail: Developer documentation pages return JavaScript shells and cannot be retrieved as static JSON/YAML specs.
  evidence:
  - status: error
    url: https://developers.weixin.qq.com/miniprogram/en/dev/api-backend/open-api/login/auth.code2Session.html
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-22'
description: WeChat (Weixin) is Tencent's flagship super-app, combining messaging, social, payments, mini-apps, official-account publishing, video, enterprise collaboration, and cloud hosting under a single identity. Its developer surface spans the WeChat Open Platform (third-party app login and authorization), Mini Programs (client and server APIs), Mini Games, Official Accounts and Service Accounts, WeChat Pay (APIv3 for mainland China and Global v3 for cross-border merchants), WeChat Work / WeCom (Enterprise WeChat), WeChat Channels (Video Accounts), WeChat Shop, and WeChat Cloud Hosting — addressing over a billion monthly active users primarily in China and across the WeChat international footprint.
features:
- WeChat Mini Programs framework (WXML / WXSS / JS) with native-app-grade APIs
- WeChat Mini Programs Server API on api.weixin.qq.com — code2Session, access tokens, subscribe / template / customer-service messages, content moderation, analytics, QR codes
- WeChat Pay APIv3 for direct-connect merchants — JSAPI / Native / App / H5 / Mini Program payments, refunds, transfers, profit sharing, Pay Score
- WeChat Pay APIv3 Service Provider mode for sub-merchant onboarding, combined orders, and partner-side profit sharing
- WeChat Pay Global v3 API for cross-border / international institutions and merchants
- WeChat Open Platform OAuth 2.0 login for native mobile (iOS, Android, HarmonyOS) — access tokens expire in 7200s, refresh tokens last 180 days
- WeChat Open Platform QR Login for third-party websites
- WeChat Open Platform Third-Party Platform API for ISVs operating Official Accounts and Mini Programs on behalf of merchants
- WeChat Official Accounts API — user info, template messages, materials, custom menus, QR with scene, JS-SDK
- WeChat Work / WeCom API on qyapi.weixin.qq.com — contacts, messaging, external contacts, OA, conversation archive, enterprise payments
- WeChat Cloud Hosting — containerized backend (Node.js / Go / Python / Java) with built-in WeChat API access, serverless MySQL, COS, CDN, gray deploys, logs
- WeChat Channels developer surface — livestream rooms, livestream commerce, Mini Program integration
- WeChat Shop API — SPU/SKU, orders, logistics, after-sales for the unified WeChat commerce graph
- Official Java / Go / PHP SDKs for WeChat Pay APIv3 under github.com/wechatpay-apiv3
- Postman script and CertificateDownloader CLI for WeChat Pay APIv3 onboarding
- 74 repos under github.com/wechat-miniprogram including miniprogram-demo (7.2k stars), weui-miniprogram (2.4k), api-typings (798), threejs-miniprogram (781), glass-easel component framework
- WeUI design library (github.com/Tencent/weui, 27.4k stars) — official UI components for WeChat web pages
image: https://res.wx.qq.com/op_res/9rSix1dhHfK4rW029eFr-aJZkUVtQrKZbZHsFRpeFx_aJ-mQIzZ8DvJZsI7AtZk9
json_schemas:
- name: WeChatError
  property_count: 2
  slug: wechat-we-chat-error
jsonld:
- class_count: 1
  name: Wechat Context
  property_count: 2
  slug: wechat-context
layout: provider
modified: '2026-05-29'
name: WeChat
nav: Providers
network: true
overview: 'WeChat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Pay APIv3 (Direct-Connect Merchant), Official Accounts API, Work (WeCom) API, and 13 more. Tagged areas include Messaging, Social, Payments, Mini Programs, and Mini Games.


  The WeChat catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 2 Spectral governance rulesets.


  WeChat''s developer surface includes changelog, authentication, developer portal, documentation, API reference, getting-started guide, support, and 53 more developer resources.'
random_paper: 36
rate_limits:
- limit_count: 12
  name: WeChat Rate Limits
  slug: wechat-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: WeChat — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 7
  slug: wechat-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: WeChat API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: wechat-rules
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    base: 55.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.34
  coverage:
    artifact_dirs: 33
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 64.3
    developer_ergonomics: 92.3
    discoverability: 57.1
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 55.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/wechat/wechat-2026-06-20T201343.png
security:
- kind: authentication
  name: WeChat Authentication
  slug: wechat-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: WeChat Domain Security
  slug: wechat-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wechat
tags:
- Messaging
- Social
- Payments
- Mini Programs
- Mini Games
- Official Accounts
- Enterprise Communication
- Cloud Hosting
- Video
- Identity
- China
- Super App
- Tencent
website: https://www.wechat.com/
---
