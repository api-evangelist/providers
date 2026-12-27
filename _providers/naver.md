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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Naver Agentic Access
  operation_count: 25
  slug: naver-agentic-access
  summary_line: 25 operations · 9 acting
api_count: 1
apis:
- description: 'Naver Search API returns search results across Naver''s catalogs: blog, news, book, encyclopedia, café article, knowledge-in (Kin), web document, image, shopping product, and academic document. Each ca'
  name: Naver Search Open API
  slug: search
- description: Papago is Naver's neural machine translation service. The Papago N2MT API performs text translation across Korean, English, Japanese, Chinese (Simplified / Traditional), Spanish, French, German, Russi
  name: Naver Papago Translation (N2MT) API
  slug: papago-translation
- description: Papago Language Detection identifies the source language of a text snippet, used to drive automatic translation routing.
  name: Naver Papago Language Detection API
  slug: papago-detect-language
- description: Naver Login is an OAuth 2.0 identity provider used by Korean web and mobile apps to authenticate users with their Naver account and access basic profile attributes.
  name: Naver Login (OAuth 2.0) API
  slug: login
- description: Datalab API exposes search-volume trend data for keywords across Naver Search and Naver Shopping over user-defined time windows, demographic slices, and category filters.
  name: Naver Datalab API
  slug: datalab
- description: The me2.do URL shortener API converts long URLs into Naver short links for sharing across messaging and social channels.
  name: Naver Shortener (me2.do) API
  slug: short-url
- description: The CAPTCHA API issues image-based human-verification challenges and validates user responses, used by Korean sites to prevent bot abuse.
  name: Naver CAPTCHA API
  slug: captcha
- description: SmartEditor 2 is Naver's embeddable rich-text editor for blog and CMS-style applications. The integration API exposes attachment uploads, image processing, and editor lifecycle.
  name: Naver SmartEditor 2 API
  slug: smarteditor
- description: The Naver Maps Web API embeds Korean street-level mapping, markers, polylines, and geocoding in third-party web applications. (Naver Cloud Platform's Maps API hosts the production-grade map and direct
  name: Naver Maps (Web) API
  slug: maps-web
- description: Naver Cloud Platform Maps exposes geocoding, reverse geocoding, directions (driving / walking / public transit), static map images, and the dynamic JavaScript map tile service for Korean addresses and
  name: Naver Cloud Platform Maps API
  slug: maps
- description: The Papago service group on Naver Cloud Platform packages production-grade NMT translation, language detection, Korean name romanization, and Papago Image Translation.
  name: Naver Cloud Platform Papago APIs
  slug: papago
- description: CLOVA OCR detects and extracts text from images and documents — supporting general OCR, document-template OCR for IDs / receipts / business cards, and structured key / value extraction.
  name: Naver Cloud CLOVA OCR API
  slug: clova-ocr
- description: CLOVA Speech provides Korean-first speech-to-text (STT) and Korean speech synthesis (TTS / Premium Voice) APIs for contact-center, captioning, and voice-app workloads.
  name: Naver Cloud CLOVA Speech API
  slug: clova-speech
- description: HyperCLOVA X is Naver's Korean-language large language model. The HyperCLOVA X API exposes chat completion, embeddings, summarization, and tool-use endpoints for Korean-first generative AI application
  name: Naver Cloud HyperCLOVA X API
  slug: hyperclova-x
- description: SENS (Simple & Easy Notification Service) sends SMS, LMS, MMS, Alimtalk (KakaoTalk channel), Friend Talk, and push notifications to Korean recipients.
  name: Naver Cloud SENS Messaging API
  slug: sens
- description: Object Storage is Naver Cloud Platform's S3-compatible object store for unstructured data, with public read / versioning / lifecycle / CDN-origin support.
  name: Naver Cloud Object Storage API
  slug: object-storage
- description: Server is Naver Cloud Platform's IaaS compute service, with VPC and Classic deployments, GPU and bare-metal options, and standard create / scale / snapshot / image management APIs.
  name: Naver Cloud Server (Compute) API
  slug: server
- description: CDN+ and Global Edge are Naver Cloud Platform's Korean and global content delivery services, with cache configuration, purge, and traffic-reporting APIs.
  name: Naver Cloud CDN+ / Global Edge API
  slug: cdn-plus
- baseURL: https://openapi.naver.com/
  baseurl_source: declared
  description: Naver A.I platform and APIs
  name: Naver Clova API
  slug: naver-clova-api
- baseURL: https://openapi.naver.com/
  baseurl_source: declared
  description: Naver Mpas JS, geocode, static map APIs
  name: Naver Maps API
  slug: naver-maps-api
- baseURL: https://openapi.naver.com/
  baseurl_source: declared
  description: Login with Naver Id
  name: Naver Naver Login API
  slug: naver-naver-login-api
- baseURL: https://openapi.naver.com/
  baseurl_source: declared
  description: Naver data trend, search, shorten url, captcha APIs
  name: Naver Naver Services API
  slug: naver-naver-services-api
- baseURL: https://openapi.naver.com/
  baseurl_source: declared
  description: Naver Machine Learning Translation APIs
  name: Naver Papago API
  slug: naver-papago-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/naver/agentic-access/naver-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/naver-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/naver/rules/naver-rules.yml
  title: ''
  type: Spectral
  url: rules/naver-rules.yml
- group: design
  href: https://artifacts.apis.io/naver/vocabulary/naver-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/naver-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/naver/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/naver/data-model/naver-data-model.yml
  title: ''
  type: DataModel
  url: data-model/naver-data-model.yml
- group: design
  href: https://artifacts.apis.io/naver/errors/naver-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/naver-problem-types.yml
- group: design
  href: https://artifacts.apis.io/naver/conformance/naver-conformance.yml
  title: ''
  type: Conformance
  url: conformance/naver-conformance.yml
- group: build
  href: https://artifacts.apis.io/naver/packages/naver-packages.yml
  title: ''
  type: SDKs
  url: packages/naver-packages.yml
- group: build
  href: https://artifacts.apis.io/naver/packages/naver-packages.yml
  title: ''
  type: Packages
  url: packages/naver-packages.yml
- group: auth
  href: https://artifacts.apis.io/naver/authentication/naver-authentication.yml
  title: ''
  type: Authentication
  url: authentication/naver-authentication.yml
- group: agent
  href: https://artifacts.apis.io/naver/well-known/naver-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/naver-well-known.yml
- group: other
  href: https://artifacts.apis.io/naver/hosts/naver-hosts.yml
  title: ''
  type: Hosts
  url: hosts/naver-hosts.yml
- group: build
  href: https://artifacts.apis.io/naver/integrations/naver-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/naver-integration-edges.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.navercorp.com/policy/privacy
- group: commercial
  href: https://artifacts.apis.io/naver/plans/naver-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/naver-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/naver/rate-limits/naver-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/naver-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/naver/finops/naver-finops.yml
  title: ''
  type: FinOps
  url: finops/naver-finops.yml
- group: auth
  href: https://artifacts.apis.io/naver/security/naver-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/naver-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.navercorp.com/
- group: start
  title: ''
  type: ConsumerPortal
  url: https://www.naver.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.naver.com/main/
- group: other
  title: ''
  type: NaverCloudPlatform
  url: https://www.ncloud.com/
- group: docs
  title: ''
  type: NaverCloudDocs
  url: https://api.ncloud-docs.com/docs/home
- group: other
  title: ''
  type: HyperCLOVAStudio
  url: https://clovastudio.ncloud.com/
- group: other
  title: ''
  type: PapagoConsumer
  url: https://papago.naver.com/
- group: other
  title: ''
  type: NaverMaps
  url: https://map.naver.com/
- group: other
  title: ''
  type: NaverShopping
  url: https://shopping.naver.com/
- group: other
  title: ''
  type: NaverPay
  url: https://new-m.pay.naver.com/
- group: other
  title: ''
  type: NaverWebtoon
  url: https://comic.naver.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/naver
- group: company
  title: ''
  type: TechBlog
  url: https://d2.naver.com/home
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/naver-corporation/
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.navercorp.com/en/investment
- group: company
  title: ''
  type: Newsroom
  url: https://www.navercorp.com/en/news
- group: company
  title: ''
  type: Careers
  url: https://recruit.navercorp.com/
- group: company
  title: ''
  type: Blog
  url: https://d2.naver.com/d2.atom
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/naver/design-to-ui
coverage:
  checked: '2026-12-10'
  detail: OpenAPI endpoint returns error JSON instead of a machine‑readable spec
  evidence:
  - status: 200
    url: https://openapi.naver.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-23'
description: 'Naver Corp. is South Korea''s largest internet company, operating the Naver search portal, Naver Webtoon, Naver Pay, Naver Maps, Naver Shopping, WORKS Mobile, and the LINE messenger platform (jointly with SoftBank via LY Corporation). Naver runs two distinct public developer surfaces: Naver Developers (developers.naver.com) which hosts Naver''s classic Open APIs — Search (blog, news, book, encyclopedia, café, knowledge, web, image, shop, doc), Papago N2MT translation, Naver Login (OAuth 2.0), Naver Maps geocoding and static map, Datalab trend, CAPTCHA, and SmartEditor; and Naver Cloud Platform (www.ncloud.com) — Naver''s IaaS / PaaS offering with Compute (Server, Container, Functions), Storage (Object, Block, File), Network (VPC, CDN+, Global Edge), AI (CLOVA Speech, CLOVA OCR, Papago, HyperCLOVA X), Maps, SENS (SMS / push messaging), Cloud Search, and Certificate Manager.'
finops:
- has_sources: false
  method: generated
  name: Naver Finops
  primary_unit: ''
  service_category: API
  slug: naver-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/naver.png
layout: provider
modified: '2026-05-23'
name: Naver
nav: Providers
network: true
overview: 'Naver publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Clova API, Maps API, Naver Login API, and 20 more. Tagged areas include Search, Translation, Maps, Cloud Platform, and Artificial Intelligence.


  The Naver catalog on APIs.io includes 1 Spectral governance ruleset.


  Naver''s developer surface includes authentication, GitHub presence, engineering blog, and 34 more developer resources.'
plans:
- name: Naver Plans Pricing
  plan_count: 1
  slug: naver-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: Naver Rate Limits
  slug: naver-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Naver API Rules
  rule_count: 38
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 6
  slug: naver-rules
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 20.4
      score: 13.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.22
  coverage:
    artifact_dirs: 25
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 46.2
    developer_ergonomics: 41.3
    discoverability: 67.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 31.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/naver/naver-2026-06-20T190102.png
security:
- kind: authentication
  name: Naver Authentication
  slug: naver-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Naver Domain Security
  slug: naver-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: naver-blog-post
  slug: naver-blog-post
  url: https://artifacts.apis.io/naver/skills/naver-blog-post.md
slug: naver
tags:
- Search
- Translation
- Maps
- Cloud Platform
- Artificial Intelligence
- South Korea
- OAuth
- SMS
- OCR
- Webtoon
- Authentication
website: https://www.navercorp.com/
---
