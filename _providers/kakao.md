---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: Kakao Agentic Access
  operation_count: 14
  slug: kakao-agentic-access
  summary_line: 14 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Kakao Login is Korea's most widely used social-identity provider, built on OAuth 2.0 / OpenID Connect. The API issues access and refresh tokens, returns user profile attributes (nickname, profile imag
  name: Kakao Login (OAuth 2.0) API
  slug: kakao-login
- description: Kakao Sync extends Kakao Login with a one-click signup experience that simultaneously creates an in-app account and (optionally) adds a KakaoTalk Channel friendship for Korean services.
  name: Kakao Sync API
  slug: kakao-sync
- description: KakaoTalk Sharing lets external apps and websites share rich "Feed", "List", "Location", "Calendar", "Commerce", and custom-template messages into KakaoTalk chats.
  name: KakaoTalk Sharing API
  slug: kakaotalk-share
- description: KakaoTalk Message sends template-based messages from a Kakao-Linked app to the authenticated user themselves or to consenting KakaoTalk friends.
  name: KakaoTalk Message API
  slug: kakaotalk-message
- description: KakaoTalk Channel APIs manage a brand's Channel relationship with users — including add-friend status, Alimtalk-style notification messages (delivered via Kakao's BizMessage partners), and consult rou
  name: KakaoTalk Channel API
  slug: kakaotalk-channel
- description: Returns the list of KakaoTalk friends who have also signed into a Kakao-Linked app, for friend-picker, invite, and social-feature experiences subject to user consent.
  name: KakaoTalk Friends API
  slug: kakaotalk-friends
- description: KakaoStory APIs let apps publish posts and read user content on Kakao's social timeline product (legacy but still supported in Korea).
  name: KakaoStory API
  slug: kakaostory
- description: Kakao Local API offers address-to-coordinate (and reverse) geocoding, keyword and category place search, and administrative-region lookup for Korean addresses and POIs.
  name: Kakao Local API
  slug: local
- description: KakaoMap exposes Korean tile maps, markers, overlays, static maps, and roadview / panorama services for web and mobile applications.
  name: KakaoMap Web / JavaScript SDK
  slug: kakaomap-web
- description: KakaoNavi exposes driving directions, multi-waypoint route planning, ETA, and Future Driving directions (predictive ETA), and a native "Send to Kakao Navi" handoff for Korean mobile apps.
  name: KakaoNavi (Driving Directions) API
  slug: kakaonavi
- description: Daum Search API returns search results from Daum's web, vClip video, image, blog, book, café, and Q&A indexes, complementing Kakao Local for content discovery.
  name: Daum Search API
  slug: daum-search
- description: KakaoPay Online (also known as KakaoPay Easy-Pay) lets online merchants accept KakaoPay wallet payments for one-time and subscription purchases, with order create, approve, cancel, and refund operatio
  name: KakaoPay Online (Easy-Pay) API
  slug: kakaopay-online
- description: Subscription Payments API enables recurring KakaoPay billing for SaaS, content, and membership models — using a one-time SID (subscription ID) handshake followed by server-side recurring charge calls.
  name: KakaoPay Subscription Payments API
  slug: kakaopay-subscription
- description: KakaoPay PG is the full Korean payment-gateway product offering card, bank-transfer, point, and KakaoPay wallet acceptance for enterprise merchants.
  name: KakaoPay PG (Payment Gateway) API
  slug: kakaopay-pg
- description: KoGPT is Kakao Brain's Korean-language large language model. The KoGPT API provides text generation, summarization, paraphrasing, and classification for Korean text.
  name: KoGPT API
  slug: kogpt
- description: Karlo is Kakao Brain's diffusion-based text-to-image generation API, supporting Korean and English prompts and multiple aspect ratios.
  name: Karlo (Text-to-Image) API
  slug: karlo
- description: KakaoMobility's Business API powers KakaoT corporate mobility — letting enterprise platforms book Kakao T taxi rides, manage corporate accounts, and reconcile employee trips for expense and HR systems
  name: KakaoMobility Business API
  slug: kakaomobility-business
- baseURL: https://kapi.kakao.com
  baseurl_source: declared
  conformant_ops: 0
  description: OpenID Connect discovery, JWKS, and user info.
  name: Kakao OIDC API
  phrasing_intents:
  - id: oidcUserInfo
    intent: Get the authenticated user's OpenID Connect profile
    question: How do I get the signed-in user's profile from an ID token?
  - id: oidcDiscovery
    intent: Get the OpenID Connect discovery document
    question: Where do I find the issuer, authorization and token endpoints for Kakao Login?
  - id: oidcJwks
    intent: Get the public signing keys for ID tokens
    question: Which public keys verify the ID tokens issued by Kakao?
  phrasing_ops: 3
  slug: kakao-oidc-api
- baseURL: https://kapi.kakao.com
  baseurl_source: declared
  description: Manage Kakao Sync service-terms consent.
  name: Kakao Service Terms API
  phrasing_intents:
  - id: getServiceTerms
    intent: Check a user's service-terms consent
    question: Has the logged-in user consented to the Kakao Sync service terms?
  phrasing_ops: 1
  slug: kakao-service-terms-api
- baseURL: https://kapi.kakao.com
  baseurl_source: declared
  description: Logged-in user information, scopes, and account linking.
  name: Kakao User API
  phrasing_intents:
  - id: getUserMe
    intent: Get the signed-in user's profile
    question: How do I get the profile of the user who just logged in with Kakao?
  - id: getUserMePost
    intent: Get the signed-in user's profile with a property filter
    question: Can I request only certain fields of the user's profile?
  - id: listAppUsers
    intent: Get profile info for several users
    question: How do I fetch the profiles of several users at once?
  - id: userLogout
    intent: Log out the current user
    question: How do I sign the current user out of my app?
  - id: userUnlink
    intent: Unlink the user from the app
    question: How do I unlink a user's Kakao account from my app?
  - id: getUserScopes
    intent: List the user's granted consents
    question: Which scopes has the user consented to?
  - id: revokeUserScopes
    intent: Revoke the user's consents
    question: How do I take back a user's consent for a scope?
  phrasing_ops: 7
  slug: kakao-user-api
- baseURL: https://kapi.kakao.com
  baseurl_source: declared
  description: Kakao Login OAuth 2.0 authorization, token, and logout flows.
  name: Kakao O Auth API
  phrasing_intents:
  - id: oauthAuthorize
    intent: Request an OAuth authorization code
    question: How do I start the Kakao Login flow and get an authorization code?
  - id: oauthToken
    intent: Exchange a code or refresh a token
    question: How do I turn an authorization code into access and refresh tokens?
  - id: oauthLogout
    intent: Log the user out of Kakao
    question: How do I log a user out of Kakao and the app?
  phrasing_ops: 3
  slug: kakao-oauth-api
artifact_total: 36
asyncapis:
- description: ''
  name: Kakao Webhooks
  slug: kakao-webhooks
collections:
- collection_type: open
  name: Kakao Login REST OAuth API
  slug: open-kakao-oauth-api
- collection_type: open
  name: Kakao Login REST OAuth OIDC API
  slug: open-kakao-oidc-api
- collection_type: open
  name: Kakao Login REST OAuth Service Terms API
  slug: open-kakao-service-terms-api
- collection_type: open
  name: Kakao Login REST OAuth User API
  slug: open-kakao-user-api
- collection_type: open
  name: Kakao Login REST API
  slug: open-kakao
common:
- group: design
  href: https://artifacts.apis.io/kakao/asyncapi/kakao-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kakao-webhooks.yml
- group: design
  href: https://artifacts.apis.io/kakao/rules/kakao-rules.yml
  title: ''
  type: Spectral
  url: rules/kakao-rules.yml
- group: design
  href: https://artifacts.apis.io/kakao/vocabulary/kakao-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kakao-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kakao/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kakao/conformance/kakao-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kakao-conformance.yml
- group: other
  href: https://artifacts.apis.io/kakao/overlays/kakao-oauth-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kakao-oauth-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kakao/hosts/kakao-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kakao-hosts.yml
- group: build
  href: https://artifacts.apis.io/kakao/integrations/kakao-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/kakao-integration-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.kakao.com/docs/ko/rest-api/getting-started
- group: commercial
  href: https://artifacts.apis.io/kakao/plans/kakao-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kakao-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kakao/rate-limits/kakao-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kakao-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kakao/finops/kakao-finops.yml
  title: ''
  type: FinOps
  url: finops/kakao-finops.yml
- group: other
  href: https://artifacts.apis.io/kakao/capabilities/kakao-capability-edges.yml
  title: Kakao Business Capability Map
  type: CapabilityMap
  url: capabilities/kakao-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kakao/agentic-access/kakao-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kakao-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kakao/security/kakao-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kakao-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kakao/authentication/kakao-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kakao-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.kakaocorp.com/page/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.kakao.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.kakao.com/docs
- group: other
  title: ''
  type: KakaoTalk
  url: https://www.kakaocorp.com/page/service/service/KakaoTalk
- group: other
  title: ''
  type: KakaoMapWeb
  url: https://apis.map.kakao.com/
- group: other
  title: ''
  type: KakaoPayDevelopers
  url: https://developers.kakaopay.com/
- group: other
  title: ''
  type: KakaoMobility
  url: https://www.kakaomobility.com/
- group: other
  title: ''
  type: KakaoCloud
  url: https://www.kakaocloud.com/
- group: other
  title: ''
  type: KakaoBrain
  url: https://www.kakaobrain.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/kakao
- group: company
  title: ''
  type: TechBlog
  url: https://tech.kakao.com/
- group: company
  title: ''
  type: Careers
  url: https://careers.kakao.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kakaocorp/
- group: company
  title: ''
  type: Blog
  url: https://tech.kakao.com/feed/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kakao/prevue
coverage:
  checked: '2026-12-09'
  detail: Developers site returns HTML with JavaScript rendering and no spec endpoints responded with valid OpenAPI.
  evidence:
  - status: 200
    url: https://developers.kakao.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-23'
description: Kakao Corp. is the South Korean technology group behind KakaoTalk — the dominant mobile messenger in Korea — along with KakaoPay (payments), Kakao Bank (digital bank), KakaoMobility (taxi, navigation, parking), KakaoMap, Kakao Games, Kakao Entertainment (Melon, Kakao Webtoon, Daum), and KakaoCloud. Kakao runs its public developer platform at developers.kakao.com, exposing REST APIs for Kakao Login (OAuth 2.0), Kakao Sync, KakaoTalk Share / Message / Friend Picker / Channel, KakaoStory, KakaoNavi, KakaoMap, Local search, Daum Search, KakaoPay (PG / online easy-pay), and KoGPT generative AI. KakaoMobility and Kakao Enterprise / KakaoCloud each operate additional partner- facing developer surfaces.
finops:
- has_sources: false
  method: generated
  name: Kakao Finops
  primary_unit: ''
  service_category: API
  slug: kakao-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kakao.png
layout: provider
modified: '2026-05-23'
name: Kakao
nav: Providers
network: true
overview: 'Kakao publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including OIDC API, Service Terms API, User API, and 18 more. Tagged areas include Messaging, Maps, Navigation, Payments, and Search.


  The Kakao catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kakao''s developer surface includes getting-started guide, authentication, documentation, GitHub presence, engineering blog, and 26 more developer resources.'
plans:
- name: Kakao Plans Pricing
  plan_count: 1
  slug: kakao-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: Kakao Rate Limits
  slug: kakao-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Kakao API Rules
  rule_count: 61
  severity_counts:
    error: 57
    hint: 0
    info: 3
    warn: 1
  slug: kakao-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 19.5
      score: 9.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.54
  coverage:
    artifact_dirs: 28
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 22.0
    contract_quality: 57.0
    developer_ergonomics: 45.9
    discoverability: 66.1
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 33.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kakao/kakao-2026-06-20T183903.png
security:
- kind: authentication
  name: Kakao Authentication
  slug: kakao-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Kakao Domain Security
  slug: kakao-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: kakao-oauth-flow
  slug: kakao-oauth-flow
  url: https://artifacts.apis.io/kakao/skills/kakao-oauth-flow.md
- name: kakao-user-logout
  slug: kakao-user-logout
  url: https://artifacts.apis.io/kakao/skills/kakao-user-logout.md
slug: kakao
tags:
- Messaging
- Maps
- Navigation
- Payments
- Search
- South Korea
- Identity
- OAuth
- Kakao Talk
- LLM
- Authentication
website: https://www.kakaocorp.com/page/
---
