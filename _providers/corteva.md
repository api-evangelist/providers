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
  href: https://artifacts.apis.io/corteva/security/corteva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corteva-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/corteva
- group: company
  title: ''
  type: Website
  url: https://www.corteva.com
- group: company
  title: ''
  type: AboutUs
  url: https://www.corteva.com/who-we-are.html
- group: other
  title: ''
  type: Products
  url: https://www.corteva.com/products-and-solutions.html
- group: other
  title: ''
  type: Seeds
  url: https://www.corteva.com/products-and-solutions/seeds.html
- group: other
  title: ''
  type: CropProtection
  url: https://www.corteva.com/products-and-solutions/crop-protection.html
- group: other
  title: ''
  type: Biologicals
  url: https://www.corteva.com/products-and-solutions/biologicals.html
- group: company
  title: ''
  type: News
  url: https://www.corteva.com/resources/media-center.html
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.corteva.com/
- group: other
  title: ''
  type: Sustainability
  url: https://www.corteva.com/sustainability.html
- group: company
  title: ''
  type: Careers
  url: https://careers.corteva.com/
- group: other
  title: ''
  type: Pioneer
  url: https://www.pioneer.com/
- group: other
  title: ''
  type: GranularInsights
  url: https://us.insights.granular.ag/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.corteva.com/utility/privacy-statement.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.corteva.com/utility/terms-of-use.html
- group: operate
  title: ''
  type: Contact
  url: https://www.corteva.com/contact-us.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/corteva
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/corteva
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/Corteva
created: '2026-03-21'
description: Corteva Agriscience is a publicly traded, Fortune 500 global pure-play agriculture company that provides farmers around the world with one of the most complete portfolios in the industry, including a balanced and diverse mix of seed, crop protection, and digital products. Corteva was formed as the spinoff of the agriculture division of DowDuPont in June 2019. The company markets seeds under the Pioneer, Brevant, and other brands and crop protection products including herbicides, fungicides, insecticides, and biologicals. Corteva also operates Granular, a farm management software platform with insights and analytics products. A public developer API is not currently published; growers access tools through the Granular Insights and Granular Link platforms.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/corteva.png
layout: provider
modified: '2026-04-28'
name: Corteva
nav: Providers
network: true
overview: 'Corteva is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Agriscience, Biologicals, Crop Protection, and Dow DU Pont.


  Corteva''s developer surface includes product news, YouTube channel, and 18 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.85
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/corteva/corteva-2026-06-20T175041.png
security:
- kind: domain-security
  name: Corteva Domain Security
  slug: corteva-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: corteva
tags:
- Agriculture
- Agriscience
- Biologicals
- Crop Protection
- Dow DU Pont
- Farm Management
- Farming
- Fortune 500
- Fungicides
- Granular
- Herbicides
- Insecticides
- Pioneer
- Seeds
website: https://www.corteva.com
---
