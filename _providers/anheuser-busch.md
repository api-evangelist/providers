---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    auth_clarity: bearer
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 18
common:
- group: commercial
  href: https://artifacts.apis.io/anheuser-busch/plans/anheuser-busch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anheuser-busch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/anheuser-busch/rate-limits/anheuser-busch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anheuser-busch-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/anheuser-busch/finops/anheuser-busch-finops.yml
  title: ''
  type: FinOps
  url: finops/anheuser-busch-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.anheuser-busch.com/newsroom
- group: company
  title: ''
  type: BlogRSS
  url: https://www.anheuser-busch.com/rss.xml
- group: auth
  href: https://artifacts.apis.io/anheuser-busch/security/anheuser-busch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anheuser-busch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/anheuser-busch/security/anheuser-busch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anheuser-busch-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/anheuser-busch
- group: company
  title: ''
  type: Website
  url: https://www.anheuser-busch.com/
- group: other
  title: ''
  type: Parent
  url: https://www.ab-inbev.com/
- group: other
  title: ''
  type: B2BPlatform
  url: https://www.beeshop.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/anheuser-busch-inbev
- group: auth
  title: ''
  type: Authentication
  url: ''
- group: auth
  title: ''
  type: Compliance
  url: ''
created: '2026-05-05'
description: An American brewing company and subsidiary of AB InBev producing iconic beer brands including Budweiser, Bud Light, Michelob, and Stella Artois. One of the largest beverage producers in North America with operations across brewing, distribution, and marketing.
features:
- description: Brewing and distribution of Anheuser-Busch portfolio brands including Budweiser, Bud Light, Michelob, Busch, Natural Light, and Stella Artois across the United States.
  name: Domestic & Imported Beer Brewing
- description: Sales to independent wholesalers under the U.S. three-tier distribution system; retail and on-premise outlets are reached via the wholesaler network.
  name: Three-Tier Distribution
- description: AB InBev's BEES B2B mobile / web platform enables independent retailers in many markets to order Anheuser-Busch / AB InBev products directly from local distributors.
  name: BEES B2B Ordering Platform
- description: Anheuser-Busch owns and operates a U.S. private rail subsidiary (Manufacturers Railway Co. and St. Louis Refrigerator Car Co.) used in distribution.
  name: Anheuser-Busch Cargo Rail
- description: Public ESG / sustainability reporting on water use, packaging, and carbon emissions.
  name: Sustainability Reporting
finops:
- has_sources: true
  method: generated
  name: Anheuser-Busch Finops
  primary_unit: ''
  service_category: Beverages / Consumer Goods
  slug: anheuser-busch-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/anheuser-busch.png
integrations:
- description: Anheuser-Busch is the U.S. operating subsidiary of AB InBev, the world's largest brewer.
  name: AB InBev
- description: AB InBev's BEES B2B e-commerce platform serves independent retailers across multiple markets.
  name: BEES
- description: U.S. rights to certain Anheuser-Busch InBev import brands (e.g., Corona, Modelo) are held by Constellation Brands, not Anheuser-Busch.
  name: Constellation Brands
- description: A network of independent U.S. wholesalers handles last-mile distribution under the three-tier system.
  name: Independent Wholesalers
layout: provider
modified: '2026-10-06'
name: Anheuser-Busch
nav: Providers
network: true
overview: 'Anheuser-Busch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Beverages, Consumer Goods, Manufacturing, Food and Beverage, and Consumer Packaged Goods.


  Anheuser-Busch''s developer surface includes engineering blog, GitHub presence, authentication, and 9 more developer resources.'
plans:
- name: Anheuser-Busch Plans Pricing
  plan_count: 2
  slug: anheuser-busch-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 1
  name: Anheuser-Busch Rate Limits
  slug: anheuser-busch-rate-limits
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    base: 12.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.36
  coverage:
    artifact_dirs: 9
    catalog_earned: 31.0
    catalog_earned_first_party: 0.0
    catalog_gap: 84.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anheuser-busch/anheuser-busch-2026-06-20T172001.png
security:
- kind: domain-security
  name: Anheuser-Busch Domain Security
  slug: anheuser-busch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Anheuser-Busch Vulnerability Disclosure
  slug: anheuser-busch-vulnerability-disclosure
  summary_line: no policy recorded
slug: anheuser-busch
tags:
- Beverages
- Consumer Goods
- Manufacturing
- Food and Beverage
- Consumer Packaged Goods
use_cases:
- description: End-to-end brewing, packaging, and distribution of beer and beyond-beer beverages.
  name: Beer Production & Distribution
- description: Independent retailers ordering inventory through BEES or directly through local distributors.
  name: B2B Retailer Ordering
- description: Brand marketing programs including major sports sponsorships and consumer activations.
  name: Brand Marketing
- description: Hard seltzers, RTD cocktails, and non-alcoholic beverages such as Michelob Ultra Zero and other zero-proof products.
  name: Beyond-Beer Products
website: https://www.anheuser-busch.com/
---
