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
  url: https://alwayz.co
- group: company
  title: ''
  type: CompanyWebsite
  url: https://www.ilevit.com/
- group: company
  title: ''
  type: Blog
  url: https://alwayz.co/blog/
- group: start
  title: ''
  type: SignUp
  url: https://alwayzseller.ilevit.com/
- group: other
  title: ''
  type: Application
  url: https://alwayzshop.ilevit.com/app
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.ilevit.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.notion.so/Terms-of-Service-a7f976000e58435b8fba8e9019fd5050
- group: company
  title: ''
  type: Careers
  url: http://team.alwayz.co
- group: agent
  href: https://artifacts.apis.io/levit/llms/levit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/levit-llms.txt
- group: auth
  href: https://artifacts.apis.io/levit/security/levit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/levit-domain-security.yml
- group: other
  href: https://artifacts.apis.io/levit/privacy/levit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/levit-privacy-policy.yml
created: '2026-07-17'
description: Levit Inc. (레브잇) is a software company headquartered in Seoul, South Korea, best known for Alwayz (올웨이즈) — a mobile-first team-purchase commerce app launched in July 2021 that lets shoppers group together with other buyers to unlock prices below normal retail. Levit describes itself as building "a service that everybody uses everyday," and previously launched Ping in March 2021. The company runs the Alwayz Seller Center for merchants selling on the platform and publishes a seller-focused commerce blog. As of this profile Levit publishes no public developer API program, no API documentation or reference, no developer portal, and no SDKs — the enrichment pipeline probed the company and product domains and found no developer surface.
image: https://alwayz.co/wp-content/uploads/2022/02/%EC%98%AC%EC%9B%A8%EC%9D%B4%EC%A6%88-%EB%8B%A8%EC%B2%B4-%EB%AA%A9%EC%97%85_%EC%BA%90%EC%B9%98%ED%94%84%EB%A0%88%EC%9D%B4%EC%A6%88-e1644312241987.png
layout: provider
modified: '2026-07-19'
name: Levit
nav: Providers
network: true
overview: 'Levit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, E-Commerce, Marketplace, and Retail.


  Levit''s developer surface includes engineering blog, signup flow, and 9 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.85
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 6.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/levit/levit-2026-07-25T224955.png
security:
- kind: domain-security
  name: Levit Domain Security
  slug: levit-domain-security
  summary_line: TLSv1.2
slug: levit
tags:
- Company
- Commerce
- E-Commerce
- Marketplace
- Retail
- Mobile
- Group Buying
- Consumer
- South Korea
website: https://alwayz.co
---
