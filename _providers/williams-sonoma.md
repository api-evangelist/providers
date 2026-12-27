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
artifact_total: 16
common:
- group: auth
  href: https://artifacts.apis.io/williams-sonoma/security/williams-sonoma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/williams-sonoma-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/williams-sonoma-inc-
- group: company
  title: ''
  type: Website
  url: https://www.williams-sonoma.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Williams-Sonoma
created: '2025-01-01'
description: Williams-Sonoma, Inc. is a Fortune 500 American publicly traded retail company specializing in kitchenware and home furnishings. It is one of the largest e-commerce retailers in the United States. The company operates multiple brands including Williams Sonoma, Pottery Barn, Pottery Barn Kids, PBteen, West Elm, Rejuvenation, Mark and Graham, and Green Row. Williams-Sonoma does not offer a public developer API. The company uses internal APIs and third-party platforms for e-commerce, registry services, and supply chain management.
features:
- description: Unified e-commerce platform supporting Williams Sonoma, Pottery Barn, West Elm, Rejuvenation, Mark and Graham, and other brands.
  name: Multi-Brand Retail Platform
- description: Wedding, baby shower, and holiday gift registry services shared across brands with online and in-store management.
  name: Gift Registry
- description: Integrated online and brick-and-mortar shopping experience with buy-online-pickup-in-store and ship-from-store capabilities.
  name: Omnichannel Commerce
- description: AI-driven product recommendations, personalized email campaigns, and monogramming/customization services.
  name: Personalization
- description: Williams-Sonoma Business provides commercial purchasing programs for hospitality, design trade, and corporate clients.
  name: B2B Contract Program
- description: Internal supply chain management platform integrating product sourcing, inventory, and fulfillment across brands.
  name: Supply Chain Visibility
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/williams-sonoma.png
integrations:
- description: Williams-Sonoma uses Salesforce Commerce Cloud as its core e-commerce platform for order management and customer experience.
  name: Salesforce Commerce Cloud
- description: Product catalog integration with Google Shopping for search-driven product discovery and advertising.
  name: Google Shopping
- description: Dynamic product ads across Facebook and Instagram using Williams-Sonoma product catalog feeds.
  name: Meta Ads
- description: Buy-now-pay-later integration with Afterpay for flexible payment options across Williams-Sonoma brands.
  name: Afterpay
- description: Apple Pay support for mobile checkout across Williams-Sonoma brand websites and apps.
  name: Apple Pay
layout: provider
modified: '2026-05-03'
name: Williams-Sonoma
nav: Providers
network: true
overview: Williams-Sonoma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, E-Commerce, Home Furnishings, Kitchenware, and Fortune 500.
press:
- date: ''
  title: Williams-Sonoma partners with OpenAI
  url: https://businessofhome.com/articles/williams-sonoma-partners-with-openai
- date: ''
  title: Williams-Sonoma turns to AI to curb headcount growth
  url: https://www.ciodive.com/news/williams-sonoma-AI-curb-headcount-growth-cost-savings/743203/
- date: ''
  title: Williams-Sonoma to test ads in ChatGPT
  url: https://www.retaildive.com/news/williams-sonoma-tests-ads-chatgpt-generative-ai-product-discovery/812107/
- date: ''
  title: Williams-Sonoma, Inc. and Salesforce Team Up to Serve ...
  url: https://www.salesforce.com/news/press-releases/2023/09/12/williams-sonoma-salesforce-customer/
- date: ''
  title: Williams-Sonoma's AI-powered customer service boosts ...
  url: https://www.linkedin.com/posts/marcbenioff_how-williams-sonoma-went-from-ai-concept-activity-7389392655702552577-8Nsj
random_paper: 4
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.39
  coverage:
    artifact_dirs: 8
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
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.4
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
screenshot: https://apis.io/screenshots/williams-sonoma/williams-sonoma-2026-06-20T201516.png
security:
- kind: domain-security
  name: Williams-Sonoma Domain Security
  slug: williams-sonoma-domain-security
  summary_line: TLSv1.3 · DMARC
slug: williams-sonoma
tags:
- Retail
- E-Commerce
- Home Furnishings
- Kitchenware
- Fortune 500
use_cases:
- description: Enterprise customers use B2B purchasing programs to source Williams-Sonoma branded products for hospitality and commercial projects.
  name: Brand Integration
- description: Professional designers use the Trade program at Pottery Barn and West Elm to access exclusive pricing and project management tools.
  name: Home Design Services
- description: Couples and families create and manage registries across Williams-Sonoma brands for weddings, baby showers, and holidays.
  name: Gift Registry Management
- description: Williams-Sonoma invests in AR/3D visualization tools for room planning and virtual product placement across its brands.
  name: E-Commerce Innovation
website: https://www.williams-sonoma.com
---
