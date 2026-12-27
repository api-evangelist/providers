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
    error_semantics: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: The recommended tenant-scoped Open API for customers, tickets, organizations, agents, agent groups, departments, knowledge base, IM sessions, call center, outbound call tasks, questionnaires, work log
  name: Udesk Open API v2
  slug: udesk-open-api-v2
- description: Legacy Open API kept for existing integrations (tickets, customers, IM, call center, help center) with MD5 query-string signature auth; the docs recommend migrating to v2.
  name: Udesk Open API v1 (legacy)
  slug: udesk-open-api-v1-legacy
- description: Bot platform API for applications and robots, FAQ knowledge bases, bot sessions, task-flow entities, external LLM integration, and the robot webhook integration hook.
  name: Udesk Robot (GaussMind) API
  slug: udesk-robot-gaussmind-api
- description: Field-service / after-sales platform API — records, custom fields, filters, users, roles, queues, forms, approvals, SSO, event subscriptions, operation logs, and warehouse management.
  name: ServiceGo API
  slug: servicego-api
- description: Knowledge center service API for knowledge spaces, categories, Q&A knowledge items, and file knowledge, authenticated with a 50-minute Bearer token from /api/auth/open/token.
  name: Udesk KCS Knowledge API
  slug: udesk-kcs-knowledge-api
artifact_total: 10
asyncapis:
- description: 'Event surface derived from Udesk''s published webhook documentation (Udesk ships no AsyncAPI of its own). Three webhook families are documented: - **Open API event callbacks (webhook_v2)** — Udesk POST'
  name: Udesk Event Callbacks (Webhooks)
  slug: udesk-webhooks-asyncapi
common:
- group: auth
  href: https://artifacts.apis.io/udesk/security/udesk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/udesk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.udesk.cn/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.udesk.cn/doc/
- group: docs
  title: ''
  type: Documentation
  url: https://www.udesk.cn/doc/
- group: docs
  title: ''
  type: APIReference
  url: https://www.udesk.cn/doc/apiv2/intro/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.udesk.cn/doc/#_1
- group: operate
  title: ''
  type: Support
  url: https://udesk.udesk.cn/hc
- group: company
  title: ''
  type: Blog
  url: https://blog.udesk.cn/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/udesk
- group: start
  title: ''
  type: SignUp
  url: https://cb.s2.udesk.cn/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.udesk.cn/terms_service.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.udesk.cn/terms_service.html
- group: build
  href: https://artifacts.apis.io/udesk/packages/udesk-packages.yml
  title: ''
  type: Packages
  url: packages/udesk-packages.yml
- group: build
  href: https://artifacts.apis.io/udesk/packages/udesk-packages.yml
  title: ''
  type: SDKs
  url: packages/udesk-packages.yml
- group: agent
  href: https://artifacts.apis.io/udesk/well-known/udesk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/udesk-well-known.yml
- group: agent
  href: https://artifacts.apis.io/udesk/llms/udesk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/udesk-llms.txt
- group: auth
  href: https://artifacts.apis.io/udesk/authentication/udesk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/udesk-authentication.yml
- group: design
  href: https://artifacts.apis.io/udesk/conventions/udesk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/udesk-conventions.yml
- group: design
  href: https://artifacts.apis.io/udesk/errors/udesk-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/udesk-error-codes.yml
- group: design
  href: https://artifacts.apis.io/udesk/lifecycle/udesk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/udesk-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/udesk/rate-limits/udesk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/udesk-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/udesk/conformance/udesk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/udesk-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.udesk.cn/product_safety_features.html
- group: auth
  href: https://artifacts.apis.io/udesk/security/udesk-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/udesk-trust-center.yml
- group: design
  href: https://artifacts.apis.io/udesk/components/udesk-components.yml
  title: ''
  type: Components
  url: components/udesk-components.yml
- group: docs
  href: https://artifacts.apis.io/udesk/asyncapi/udesk-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/udesk-webhooks-asyncapi.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.udesk.cn/doc/apiv2/webhook_v2/
- group: other
  href: https://artifacts.apis.io/udesk/privacy/udesk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/udesk-privacy-policy.yml
created: '2026-07-17'
description: Udesk, the flagship product of Beijing Wofeng Times Data Technology (沃丰科技/Wofeng Technology), is a Chinese intelligent customer service and customer-experience platform serving enterprises like Yili, BYD, Schneider Electric, and China Merchants Group. The suite spans omnichannel IM (20+ channels including WeChat, Weibo, and mini-programs), ticketing, a cloud call center with CC PaaS APIs, GaussMind LLM-powered chat/voice robots, ServiceGo field-service management, KCS knowledge management, and video customer service. Its developer center publishes REST-style Open APIs (v2 recommended, v1 legacy), event-callback webhooks, and mobile/web SDKs, all tenant-scoped with signed-request authentication.
image: https://www.udesk.cn/images/index/udesk_fav.ico
layout: provider
modified: '2026-07-21'
name: Udesk
nav: Providers
network: true
overview: 'Udesk is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Customer Service, Call Center, and Ticketing.


  The Udesk catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Udesk''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 21 more developer resources.'
random_paper: 20
rate_limits:
- limit_count: 3
  name: Udesk Rate Limits
  slug: udesk-rate-limits
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 17.9
      score: 23.3
      weight: 0.15
    base: 45.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.65
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 62.8
    discoverability: 71.4
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 46.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/udesk/udesk-2026-08-17T082537.png
security:
- kind: authentication
  name: Udesk Authentication
  slug: udesk-authentication
  summary_line: signature/bearer/jwt-sso · 7 schemes
- kind: domain-security
  name: Udesk Domain Security
  slug: udesk-domain-security
  summary_line: TLSv1.3
- kind: trust-center
  name: Udesk Trust Center
  slug: udesk-trust-center
  summary_line: ISO 27001:2013, CSA-STAR, 网络安全等级保护三级 (China MLPS Level 3), 可信云认证 NO.07014 (Trusted Cloud)
slug: udesk
tags:
- Company
- Enterprise
- Customer Service
- Call Center
- Ticketing
- Chatbots
- CRM
- Knowledge Management
- Software-as-a-Service
- China
website: https://www.udesk.cn/
---
