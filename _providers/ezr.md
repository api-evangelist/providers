---
access_model:
  confidence: high
  label: Sales-gated
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://open.ezrpro.com/#/apiFile/guide/00001
  - https://www.ezrpro.com/contact
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The EZR 开放平台 integration surface — 236 documented interfaces across 11 business domains (base data, member master data, loyalty points, coupons, sales data, WeChat mall, external mall distribution, me
  name: EZR Open Platform
  slug: ezr-open-platform
- description: 'The KOS (Key Opinion Sales) open platform — EZR''s separate integration surface for guide/associate-led social selling, documented in its own developer guide with its own hosts. It uses the same AppId '
  name: EZR KOS Open Platform
  slug: ezr-kos-open-platform
artifact_total: 9
asyncapis:
- description: ''
  name: Ezr Webhooks
  slug: ezr-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.ezrpro.com/
- group: start
  title: EZR开放平台 (EZR Open Platform)
  type: DeveloperPortal
  url: https://open.ezrpro.com/
- group: docs
  title: API Reference (文档中心)
  type: Documentation
  url: https://open.ezrpro.com/#/apiFile
- group: docs
  title: Interface Reference (接口文档)
  type: APIReference
  url: https://open.ezrpro.com/#/apiFile
- group: start
  title: Developer Guide (开发指南)
  type: GettingStarted
  url: https://open.ezrpro.com/#/apiFile/guide/00001
- group: company
  title: News Center (新闻中心)
  type: Blog
  url: https://www.ezrpro.com/about/news
- group: operate
  title: Contact (联系方式)
  type: Support
  url: https://www.ezrpro.com/contact
- group: commercial
  title: Privacy Policy (隐私政策)
  type: PrivacyPolicy
  url: http://www.ezrpro.com/privacy.html
- group: auth
  href: https://artifacts.apis.io/ezr/authentication/ezr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ezr-authentication.yml
- group: design
  href: https://artifacts.apis.io/ezr/conventions/ezr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ezr-conventions.yml
- group: design
  href: https://artifacts.apis.io/ezr/errors/ezr-status-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ezr-status-codes.yml
- group: design
  href: https://artifacts.apis.io/ezr/asyncapi/ezr-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ezr-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ezr/data-model/ezr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ezr-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ezr/rate-limits/ezr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ezr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ezr/plans/ezr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ezr-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/ezr/sandbox/ezr-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ezr-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ezr/lifecycle/ezr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ezr-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ezr/changelog/ezr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ezr-changelog.yml
- group: agent
  href: https://artifacts.apis.io/ezr/skills/_index.yml
  title: ezr-openapi-creator (published by EZR)
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/ezr/packages/ezr-packages.yml
  title: ''
  type: Packages
  url: packages/ezr-packages.yml
- group: design
  href: https://artifacts.apis.io/ezr/conformance/ezr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ezr-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ezr/security/ezr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ezr-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ezr/llms/ezr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ezr-llms.txt
- group: other
  href: https://artifacts.apis.io/ezr/privacy/ezr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ezr-privacy-policy.yml
created: '2026-07-17'
description: EZR (上海驿氪 / Shanghai EasyRetailPro) is a Shanghai-based retail marketing technology company founded in 2015 that builds SCRM and new-retail CRM software for multi-store and chain brands. Its platform combines a Marketing Cloud and in-store CRM to deliver omnichannel member management, WeChat mini-program malls, guide (导购) distribution and full-staff sales tools, live-streaming commerce, points malls, and campaign automation. EZR serves 800+ brands across fashion, beauty, home goods, food, and pharmacy, and is backed by Tencent, JD.com, DCM, and Lenovo Star. The EZR Open Platform (开放平台) at open.ezrpro.com publishes a reference for 236 interfaces across 11 business domains — stores and staff, member master data, loyalty points, coupons, sales receipts, WeChat mall, gift cards, messaging and third-party platform binding — of which 31 are EZR-to-integrator push callbacks. Every interface is an HTTP POST with a form-encoded, SHA1/MD5-signed envelope carrying the business payload
  as a JSON string; there is no OpenAPI, no OAuth, no versioning scheme and no self-service onboarding. EZR does publish a packaged Agent Skill for generating integration code.
finops:
- has_sources: true
  method: derived
  name: EZR Finops
  primary_unit: ''
  service_category: ''
  slug: ezr-finops
  template: true
image: https://www.ezrpro.com/public/icon.png
layout: provider
modified: '2026-08-13'
name: EZR
nav: Providers
network: true
overview: 'EZR is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, SCRM, CRM, and Retail.


  The EZR catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  EZR''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, sandbox, and 17 more developer resources.'
plans:
- name: EZR Plans Pricing
  plan_count: 0
  slug: ezr-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 1
  name: EZR Rate Limits
  slug: ezr-rate-limits
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 39.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.38
  coverage:
    artifact_dirs: 26
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 69.8
    discoverability: 73.2
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 39.4
  provenance:
    conformance: derived
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ezr/ezr-2026-07-25T214058.png
security:
- kind: authentication
  name: EZR Authentication
  slug: ezr-authentication
  summary_line: signedRequest · 1 scheme
- kind: domain-security
  name: EZR Domain Security
  slug: ezr-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: ezr-openapi-creator
  slug: ezr-openapi-creator
  url: https://artifacts.apis.io/ezr/skills/ezr-openapi-creator.md
slug: ezr
tags:
- Company
- Enterprise
- SCRM
- CRM
- Retail
- Marketing
- WeChat
- E-Commerce
- Loyalty
- Membership
- Coupons
- Point-of-Sale
- Webhook
- China
website: https://www.ezrpro.com/
---
