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
- group: auth
  href: https://artifacts.apis.io/asto-ct/security/asto-ct-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asto-ct-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/asto-ct/llms/asto-ct-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asto-ct-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.astoct.com/
- group: company
  title: ''
  type: Blog
  url: https://www.astoct.com/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.astoct.com/news?format=rss
- group: operate
  title: ''
  type: Support
  url: https://www.astoct.com/support
- group: operate
  title: ''
  type: ContactInformation
  url: https://www.astoct.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.astoct.com/privacypolicy
- group: operate
  title: ''
  type: FAQ
  url: https://www.astoct.com/questions
- group: other
  title: ''
  type: CaseStudies
  url: https://www.astoct.com/case-studies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/asto-ct/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Equina_AstoCT
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCnVpRS5OYk0j-JKxihG0Tbw
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/astoct/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/asto-ct_stock/
- group: other
  href: https://artifacts.apis.io/asto-ct/privacy/asto-ct-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asto-ct-privacy-policy.yml
coverage:
  checked: '2026-08-06'
  detail: Asto CT sells the Equina standing equine CT scanner as capital medical equipment operated from an on-site console; its 303-URL Squarespace sitemap has no developer, API or documentation section and every spec and .well-known probe on www.astoct.com returned 404.
  evidence:
  - status: 404
    url: https://www.astoct.com/openapi.json
  - status: 404
    url: https://www.astoct.com/.well-known/agent-card.json
  - status: 404
    url: https://www.astoct.com/.well-known/security.txt
  - status: 200
    url: https://www.astoct.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: 'Asto CT, Inc. is a Middleton, Wisconsin medical-imaging device manufacturer that designs and builds Equina, a robotically positioned, weight-bearing fan-beam computed tomography (CT) scanner purpose-built for imaging mildly sedated, standing horses. Founded on a 2016 concept and first installed at UW-Madison in 2019, the company sells capital imaging equipment plus installation, training and ongoing clinical support to equine hospitals and veterinary teaching hospitals worldwide, with offices in Middleton, Wisconsin and Crawley, United Kingdom. Asto CT is a hardware company: the Equina system is operated from an on-site console and the company publishes no public developer program, API, SDK or machine-readable interface contract.'
image: https://static1.squarespace.com/static/561fb278e4b048525fcf098f/t/6830bc104e0f7274d551e013/1748024336785/6.png?format=1500w
layout: provider
modified: '2026-08-06'
name: Asto CT
nav: Providers
network: true
overview: 'Asto CT is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Medical Imaging, Veterinary, and Equine Health.


  Asto CT''s developer surface includes engineering blog, support, FAQ, YouTube channel, and 12 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.54
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/asto-ct/asto-ct-2026-08-07T161836.png
security:
- kind: domain-security
  name: Asto CT Domain Security
  slug: asto-ct-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: asto-ct
tags:
- Company
- Medical Devices
- Medical Imaging
- Veterinary
- Equine Health
- Computed Tomography
- Healthcare
- Hardware
website: https://www.astoct.com/
---
