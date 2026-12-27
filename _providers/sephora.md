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
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/sephora/security/sephora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sephora-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Sephora-US-Digital
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sephora
- group: company
  title: ''
  type: Website
  url: https://www.sephora.com/
- group: other
  title: ''
  type: BeautyInsiderLoyalty
  url: https://www.sephora.com/beauty/beauty-insider
- group: other
  title: ''
  type: AffiliateProgram
  url: https://www.sephora.com/help/article/sephora-affiliate-program
- group: design
  href: https://artifacts.apis.io/sephora/vocabulary/sephora-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sephora-vocabulary.yml
created: '2026-05-05'
description: Sephora is a French multinational chain of personal care and beauty stores and a subsidiary of LVMH, operating 2,700+ locations worldwide and a large ecommerce footprint. Sephora does not publish a public developer API and does not maintain a public GitHub organization. The Sephora storefront and Beauty Insider loyalty program are accessed only through consumer apps and the website; affiliate marketing partnerships are brokered through third-party networks such as Rakuten Advertising and Skimlinks rather than a Sephora-owned API.
features:
- description: Sephora.com sells cosmetics, skincare, fragrance, and body products
  name: Beauty Storefront
- description: Tiered loyalty program with points, perks, and exclusive events
  name: Beauty Insider Loyalty
- description: Affiliate partnerships brokered through Rakuten Advertising and similar networks
  name: Affiliate Marketing
- description: Hundreds of cosmetic and beauty brands curated for stores and online
  name: Brand Portfolio
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sephora.png
layout: provider
modified: '2026-05-16'
name: Sephora
nav: Providers
network: true
overview: Sephora is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Beauty, Personal Care, and E-Commerce.
random_paper: 34
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 6.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.12
  coverage:
    artifact_dirs: 5
    catalog_earned: 26.5
    catalog_earned_first_party: 0.0
    catalog_gap: 88.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sephora/sephora-2026-06-20T193713.png
security:
- kind: domain-security
  name: Sephora Domain Security
  slug: sephora-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sephora
tags:
- Retail
- Beauty
- Personal Care
- E-Commerce
use_cases:
- description: Customers browse, review, and purchase beauty products
  name: Consumer Beauty Discovery
- description: Beauty Insider members redeem points for products and experiences
  name: Loyalty Redemption
- description: Bloggers earn commissions on referred sales via third-party networks
  name: Content Affiliate Marketing
website: https://www.sephora.com/
---
