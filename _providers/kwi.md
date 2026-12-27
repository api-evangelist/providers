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
  url: https://www.kwi.com/
- group: company
  title: ''
  type: Blog
  url: https://www.kwi.com/category/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.kwi.com/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kwi.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://www.kligerweiss.net/
- group: start
  title: ''
  type: SignUp
  url: https://www.kwi.com/get-started/
- group: operate
  title: ''
  type: Contact
  url: https://www.kwi.com/contact/
- group: company
  title: ''
  type: About
  url: https://www.kwi.com/about-us/
- group: company
  title: ''
  type: Partners
  url: https://www.kwi.com/our-partners/
- group: company
  title: ''
  type: Careers
  url: https://www.kwi.com/careers/
- group: company
  title: ''
  type: Press
  url: https://www.kwi.com/category/news/
- group: other
  title: ''
  type: Events
  url: https://www.kwi.com/events-kwi/
- group: other
  title: ''
  type: Resources
  url: https://www.kwi.com/resources/
- group: other
  title: ''
  type: ProductPage
  url: https://www.kwi.com/platform/apis/
- group: auth
  href: https://artifacts.apis.io/kwi/security/kwi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kwi-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kwi/llms/kwi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kwi-llms.txt
- group: other
  href: https://artifacts.apis.io/kwi/privacy/kwi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kwi-privacy-policy.yml
created: '2026-07-17'
description: KWI is a retail technology company founded in 1985 and headquartered in Melville, New York, that delivers a cloud-based, unified commerce platform for specialty and department retailers. The platform combines an iOS mobile point-of-sale, merchandising and inventory optimization, order management with buy-anywhere / fulfill-from-anywhere fulfillment, CRM, clienteling and loyalty, the Snapshot real-time sales analytics application, and AI product image search, all operated as a SaaS managed service with helpdesk, hardware, and payments support. KWI describes an API layer in its platform architecture used to export data to third-party systems and channels --- CRMs, ERPs, SRPs, and supply chains --- alongside packaged connectors such as Shopify Connect and a Klaviyo connector. As of this profile KWI publishes no public developer portal, API reference, machine-readable specification, or SDKs; integration is delivered through its professional-services organization under customer contract.
image: https://www.kwi.com/wp-content/themes/retrograde/img/footer-logo2.svg
layout: provider
modified: '2026-07-19'
name: KWI
nav: Providers
network: true
overview: 'KWI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Point-of-Sale, Unified Commerce, and Omnichannel.


  KWI''s developer surface includes engineering blog, signup flow, and 15 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.35
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kwi/kwi-2026-07-25T224343.png
security:
- kind: domain-security
  name: KWI Domain Security
  slug: kwi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kwi
tags:
- Company
- Retail
- Point-of-Sale
- Unified Commerce
- Omnichannel
- Order Management
- Merchandising
- Loyalty
- CRM
- Retail Analytics
- Software-as-a-Service
website: https://www.kwi.com/
---
