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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 19
common:
- group: commercial
  href: https://artifacts.apis.io/adidas/plans/adidas-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adidas-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/adidas/rate-limits/adidas-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adidas-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/adidas/finops/adidas-finops.yml
  title: ''
  type: FinOps
  url: finops/adidas-finops.yml
- group: auth
  href: https://artifacts.apis.io/adidas/security/adidas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adidas-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/adidas
- group: company
  title: ''
  type: Website
  url: https://www.adidas.com/
- group: start
  title: ''
  type: Login
  url: https://www.adidas.com/us/login
- group: other
  title: ''
  type: AffiliateProgram
  url: https://www.adidas-group.com/en/about/our-network/our-partners
- group: build
  title: ''
  type: GitHub
  url: https://github.com/adidas
- group: auth
  title: ''
  type: Authentication
  url: ''
- group: auth
  title: ''
  type: Compliance
  url: ''
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/adidas/api-guidelines/blob/222b294d13872d55befbf61b3ee60998fcb9e57b/.spectral.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adidas/cnd-ai-marketplace
created: '2026-05-05'
description: A German multinational corporation designing and manufacturing athletic shoes, apparel, and accessories. One of the world's largest sportswear brands competing across performance and lifestyle markets.
features:
- description: Adidas loyalty program rewarding members with points, exclusive products, and personalized experiences.
  name: adiClub Loyalty
- description: Mobile app providing access to limited-edition sneaker drops and reservation-based releases.
  name: Confirmed App
- description: Online storefront for footwear, apparel, and accessories across consumer and performance lines.
  name: E-commerce Storefront
- description: Locate Adidas branded retail stores and authorized retailers worldwide.
  name: Store Locator
- description: Adidas-owned running and fitness app (formerly Runtastic) tracking activity and integrating with adiClub.
  name: Runtastic / adidas Running
finops:
- has_sources: true
  method: generated
  name: Adidas Finops
  primary_unit: ''
  service_category: Retail / Sportswear
  slug: adidas-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/adidas.png
integrations:
- description: Awin affiliate network manages Adidas' affiliate program in most regions.
  name: Awin
- description: Rakuten Advertising affiliate distribution in select markets.
  name: Rakuten Advertising
- description: Mobile Confirmed app for reservation-based sneaker releases.
  name: Confirmed App
- description: Activity sharing from adidas Running to Strava for joint athlete experience.
  name: Strava
- description: Adidas runs portions of its e-commerce stack on Salesforce Commerce Cloud.
  name: Salesforce Commerce Cloud
layout: provider
modified: '2026-05-16'
name: Adidas
nav: Providers
network: true
overview: 'Adidas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Athletic Apparel, Footwear, Sportswear, Fashion, and Apparel.


  The Adidas catalog on APIs.io includes 1 Spectral governance ruleset.


  Adidas'' developer surface includes GitHub presence, authentication, and 9 more developer resources.'
plans:
- name: Adidas Plans Pricing
  plan_count: 1
  slug: adidas-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: Adidas Rate Limits
  slug: adidas-rate-limits
rules:
- authorship: provider
  effective_rule_count: 98
  extends:
  - spectral:oas
  - spectral:asyncapi
  name: Adidas — api guidelines rules
  rule_count: 30
  severity_counts:
    error: 21
    hint: 1
    info: 0
    warn: 9
  slug: adidas-api-guidelines-spectral-rules
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 19.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.95
  coverage:
    artifact_dirs: 9
    catalog_earned: 46.0
    catalog_earned_first_party: 15.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 45.5
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 19.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Adidas Domain Security
  slug: adidas-domain-security
  summary_line: TLSv1.3 · DMARC
slug: adidas
tags:
- Athletic Apparel
- Footwear
- Sportswear
- Fashion
- Apparel
use_cases:
- description: Direct-to-consumer e-commerce for performance footwear and apparel.
  name: Sportswear E-commerce
- description: Allocated release of limited-edition footwear through the Confirmed app and adidas.com.
  name: Sneaker Drop Distribution
- description: Member engagement and retention through adiClub points, tiers, and personalized offers.
  name: Loyalty Engagement
- description: Activity tracking and training plans delivered through adidas Running and Training apps.
  name: Fitness Tracking
website: https://www.adidas.com/
---
