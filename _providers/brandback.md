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
  href: https://artifacts.apis.io/brandback/security/brandback-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brandback-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.brandback.ai
- group: start
  title: ''
  type: Login
  url: https://app.brandback.de/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.brandback.ai/docs/klaviyo-quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.brandback.ai/frequently-asked-questions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brandback.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brandback.ai/terms-of-use
- group: other
  title: ''
  type: Imprint
  url: https://www.brandback.ai/imprint
- group: company
  title: ''
  type: Careers
  url: https://brandback.notion.site/careers-at-brandback
- group: agent
  href: https://artifacts.apis.io/brandback/llms/brandback-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brandback-llms.txt
- group: commercial
  href: https://artifacts.apis.io/brandback/terms/brandback-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brandback-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brandback/privacy/brandback-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brandback-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brandback/eligibility/brandback-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brandback-eligibility.yml
created: '2026-07-17'
description: Brandback is a Berlin-based embedded resale infrastructure company (legal entity Arbor Technologies GmbH) that lets online retailers and fashion brands integrate resale directly into their baskets, product listings, and checkouts. Shoppers see an item's future resale value before they buy, resell it later in a single click, and receive store credit, while Brandback's AI handles pricing recommendations, condition checks, customer service, shipping, disputes, and payouts. Retailers can launch a white-label resale marketplace with no upfront cost and integrate with any e-commerce platform. Founded in 2023 and backed by $7.4M in pre-seed and seed funding led by Earlybird VC, Brandback reports a 9.5% average conversion-rate lift with customers including Replay Jeans and Sandqvist.
image: https://cdn.prod.website-files.com/668cdbbfe34988a4298a09f2/683720bc986d58f4be5ace87_Bildschirmfoto%202025-05-28%20um%2016.41.08.webp
layout: provider
modified: '2026-07-18'
name: Brandback
nav: Providers
network: true
overview: 'Brandback is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Resale, Recommerce, E-Commerce, and Retail.


  Brandback''s developer surface includes documentation, support, and 11 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.34
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brandback/brandback-2026-07-25T203721.png
security:
- kind: domain-security
  name: Brandback Domain Security
  slug: brandback-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: brandback
tags:
- Company
- Resale
- Recommerce
- E-Commerce
- Retail
- Sustainability
- Fashion
- Circular Economy
website: https://www.brandback.ai
---
