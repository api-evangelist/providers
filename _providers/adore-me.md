---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/adore-me/security/adore-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adore-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.adoreme.com/
- group: company
  title: ''
  type: Blog
  url: https://www.adoreme.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.adoreme.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adoreme.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adoreme.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adore-me
- group: operate
  title: ''
  type: StatusPage
  url: https://status.adoreme.com/
- group: auth
  title: ''
  type: Security
  url: https://bugcrowd.com/adoreme-vdp
- group: company
  title: ''
  type: Press
  url: https://www.adoreme.com/press
- group: company
  title: ''
  type: About
  url: https://www.adoreme.com/our-story
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/adore-me-lingerie-womenswear/id661053119
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.adoreme.android
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/adore-me_stock/
- group: agent
  href: https://artifacts.apis.io/adore-me/llms/adore-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adore-me-llms.txt
- group: design
  href: https://artifacts.apis.io/adore-me/lifecycle/adore-me-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/adore-me-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/adore-me/packages/adore-me-packages.yml
  title: ''
  type: Packages
  url: packages/adore-me-packages.yml
- group: commercial
  href: https://artifacts.apis.io/adore-me/plans/adore-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adore-me-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/adore-me/rate-limits/adore-me-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adore-me-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/adore-me/security/adore-me-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/adore-me-vulnerability-disclosure.yml
coverage:
  checked: '2026-09-07'
  detail: Adore Me is a direct-to-consumer lingerie retailer with no developer program at all — no api./developer./docs. host resolves, the sitemap lists 67 pages that are entirely consumer retail content, and the storefront's own /api/v1 backend answers every unauthenticated request with the same 400 validation_error envelope while publishing no contract that describes it.
  evidence:
  - status: 400
    url: https://www.adoreme.com/api/v1
  - status: 404
    url: https://www.adoreme.com/.well-known/api-catalog
  - status: 200
    url: https://www.adoreme.com/v7/sitemap/pages.xml
  - status: 0
    url: https://developer.adoreme.com/
  reason: no-developer-program
  state: none
created: '2026-09-07'
description: 'Adore Me is a New York City based direct-to-consumer intimate apparel brand founded in 2011 by Morgan Hermand-Waiche, selling bras, panties, lingerie sets, sleepwear, swimwear, activewear and loungewear across an inclusive size range (bands 30-46, cups A-I, apparel XS-4X) through adoreme.com, native iOS and Android apps, and a small physical retail footprint. The company built a proprietary e-commerce and merchandising platform rather than buying a hosted storefront, and is known for the Elite Box home try-on program, an annual Premier membership, and published environmental, social and governance impact reporting. Victoria''s Secret & Co. acquired Adore Me for $400 million in cash, signing on 1 November 2022 and closing on 3 January 2023; Adore Me continues to operate as its own brand and its technology is being used to modernize the VS&Co digital platform. Adore Me operates no public developer program: it publishes no developer portal, no API reference, and no machine-readable
  API contract of any kind. Its storefront JSON backend under /api/ is an undocumented internal surface that rejects every unauthenticated request with a validation error. The public technical surface enrichment could verify is a well-formed provider-authored llms.txt covering the whole catalog, mobile app-association documents at /.well-known/, an Atlassian Statuspage, and a Bugcrowd vulnerability disclosure program.'
image: https://www.adoreme.com/assets/favicon/apple-touch-icon.png
layout: provider
modified: '2026-09-07'
name: Adore Me
nav: Providers
network: true
overview: 'Adore Me is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Apparel, and Intimate Apparel.


  Adore Me''s developer surface includes engineering blog, support, and 18 more developer resources.'
plans:
- name: Adore Me Plans Pricing
  plan_count: 0
  slug: adore-me-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Adore Me Rate Limits
  slug: adore-me-rate-limits
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 9.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.33
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 21.4
  previous_composite: 9.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adore-me/adore-me-2026-10-11T092836.png
security:
- kind: domain-security
  name: Adore Me Domain Security
  slug: adore-me-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Adore Me Vulnerability Disclosure
  slug: adore-me-vulnerability-disclosure
  summary_line: Bugcrowd
slug: adore-me
tags:
- Company
- E-Commerce
- Retail
- Apparel
- Intimate Apparel
- Direct to Consumer
- Fashion
- Consumer
- Subscription Commerce
- Mobile
website: https://www.adoreme.com/
---
