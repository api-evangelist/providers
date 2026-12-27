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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://global.smartmore.com/
- group: company
  title: ''
  type: About
  url: https://global.smartmore.com/company.html
- group: operate
  title: ''
  type: Support
  url: https://global.smartmore.com/contact-us.html
- group: company
  title: ''
  type: Blog
  url: https://global.smartmore.com/blogs.html
- group: company
  title: ''
  type: News
  url: https://global.smartmore.com/news.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://global.smartmore.com/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://global.smartmore.com/privacy.html
- group: agent
  href: https://artifacts.apis.io/smartmore/llms/smartmore-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smartmore-llms.txt
- group: auth
  href: https://artifacts.apis.io/smartmore/security/smartmore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartmore-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/smartmore/terms/smartmore-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smartmore-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smartmore/privacy/smartmore-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/smartmore-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/smartmore/eligibility/smartmore-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smartmore-eligibility.yml
coverage:
  checked: '2026-08-28'
  detail: SmartMore sells the SMore ViMo vision platform and its own camera/sensor hardware as licensed end-user products and publishes no developer surface at all — api., developer. and docs.smartmore.com do not resolve in DNS, every /.well-known/ path on global., inside., cn. and www.smartmore.com returns a hard 404, no OpenAPI/Swagger/GraphQL/AsyncAPI contract exists on any host, and the "export to SDK" ViMo Deeplearning advertises has no public download, reference, or package in npm, PyPI or crates.io. (The platform answers HTTP 200 with an empty body for arbitrary non-existent file paths, so a 200 from these hosts is a catch-all, not a document.)
  evidence:
  - status: 0
    url: https://developer.smartmore.com/
  - status: 0
    url: https://api.smartmore.com/
  - status: 404
    url: https://global.smartmore.com/.well-known/api-catalog
  - status: 404
    url: https://global.smartmore.com/.well-known/agent-card.json
  - status: 404
    url: https://inside.smartmore.com/.well-known/security.txt
  - status: 200
    url: https://global.smartmore.com/company.html
  reason: no-developer-program
  state: none
created: '2026-08-28'
description: SmartMore Corporation (思谋科技) is a Hong Kong- and Shenzhen-headquartered industrial AI and machine vision company founded in 2019, building products and solutions for smart manufacturing and digital innovation. Its flagship SMore ViMo platform bundles ViMo Cloud, ViMo Deeplearning and ViMo Studio into a low-code industrial vision stack covering data management, model training, visual solution design and production-line deployment, and is sold alongside first-party hardware — industrial smart cameras, barcode readers (VS600/VS800P/VS1000/VS2000), vision sensors (VN2000/VN4000) and lenses — through the SmartMoreInside sub-brand. The company also markets digital platforms (Light3D, Data, Gauge, AIoT) and industrial large models (IndustryGPT, SMore LrMo). SmartMore states it has filed 400+ global patent applications with 200+ granted, served 200+ enterprise customers, and reached unicorn status on a Series B that exceeded USD 200 million in 2021, with R&D and business centers in
  Hong Kong, Shenzhen, Shanghai, Suzhou, Tokyo, Beijing, Hangzhou and Singapore. As of this pass the company publishes no public developer program, API reference or machine-readable contract; ViMo model export to an SDK is described in marketing copy but is delivered with the licensed product rather than documented publicly.
image: https://global.smartmore.com/upload/sysconfigs/2024-02/65dff166cb8a2.png
layout: provider
modified: '2026-08-28'
name: SmartMore
nav: Providers
network: true
overview: 'SmartMore is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Industrial AI, Machine Vision, Computer Vision, and Smart Manufacturing.


  SmartMore''s developer surface includes support, engineering blog, product news, and 9 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 11.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.18
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/smartmore/smartmore-2026-09-02T155939.png
security:
- kind: domain-security
  name: SmartMore Domain Security
  slug: smartmore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: smartmore
tags:
- Company
- Industrial AI
- Machine Vision
- Computer Vision
- Smart Manufacturing
- Quality Inspection
- Deep Learning
- Industrial Automation
- Edge AI
- Hardware
website: https://global.smartmore.com/
---
