---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/pharmacann/plans/pharmacann-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pharmacann-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pharmacann/rate-limits/pharmacann-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pharmacann-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.pharmacann.com/
- group: company
  title: ''
  type: About
  url: https://www.pharmacann.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.pharmacann.com/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.pharmacann.com/news?format=rss
- group: operate
  title: ''
  type: Support
  url: https://www.pharmacann.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pharmacann.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pharmacann.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pharmacann
- group: agent
  href: https://artifacts.apis.io/pharmacann/llms/pharmacann-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pharmacann-llms.txt
- group: auth
  href: https://artifacts.apis.io/pharmacann/security/pharmacann-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pharmacann-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/pharmacann/terms/pharmacann-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pharmacann-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pharmacann/privacy/pharmacann-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pharmacann-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pharmacann/eligibility/pharmacann-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pharmacann-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pharmacann/ai-preferences/pharmacann-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pharmacann-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pharmacann/data-license/pharmacann-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pharmacann-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: PharmaCann is a vertically integrated cannabis cultivator, processor and dispensary operator whose entire public web presence is a Squarespace marketing brochure — the sitemap lists 68 URLs, all news, brands, careers, store locator and legal pages, with no developer, API or docs section — and neither api.pharmacann.com nor developer.pharmacann.com resolves in DNS.
  evidence:
  - status: 200
    url: https://www.pharmacann.com/sitemap.xml
  - status: 404
    url: https://www.pharmacann.com/openapi.json
  - status: 404
    url: https://www.pharmacann.com/api-docs
  - status: 404
    url: https://www.pharmacann.com/.well-known/agent-card.json
  - status: 0
    url: https://api.pharmacann.com/
  - status: 0
    url: https://developer.pharmacann.com/
  - status: 404
    url: https://www.verilife.com/openapi.json
  - status: 404
    url: https://www.livwell.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: PharmaCann is one of the largest vertically integrated cannabis companies in the United States, founded in 2014 and operating cultivation centers, processing facilities and retail dispensaries across eight states — Colorado, Illinois, Maryland, Massachusetts, Michigan, New York, Ohio and Pennsylvania. The company runs nine cultivation and processing facilities (Denver CO, Dwight IL, Lothian and Stevensville MD, Holliston MA, Warren MI, Hamptonburgh NY, Buckeye Lake OH and Olyphant PA) and sells through two retail banners, LivWell (Colorado and Michigan) and Verilife (Illinois, Maryland, Massachusetts, Michigan, New York, Ohio and Pennsylvania), alongside a house of product brands including Matter, Magnitude, Full Melt, CAM, P3, LivWell Flower, Hash and PC Nursery. PharmaCann is a physical-goods operator in a federally restricted, state-regulated industry; it publishes no developer program, no public API and no machine-readable API contract.
image: http://static1.squarespace.com/static/60736ce59afd9c3ea39b0d41/t/60a329cd64e66350b0f99fa1/1621305805736/PharmaCann+Social+Logo.png?format=1500w
layout: provider
modified: '2026-08-26'
name: PharmaCann
nav: Providers
network: true
overview: 'PharmaCann is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cannabis, Retail, Agriculture, and Consumer Goods.


  PharmaCann''s developer surface includes engineering blog, support, and 15 more developer resources.'
plans:
- name: PharmaCann Plans Pricing
  plan_count: 0
  slug: pharmacann-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: PharmaCann Rate Limits
  slug: pharmacann-rate-limits
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.58
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pharmacann/pharmacann-2026-09-02T151130.png
security:
- kind: domain-security
  name: PharmaCann Domain Security
  slug: pharmacann-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pharmacann
tags:
- Company
- Cannabis
- Retail
- Agriculture
- Consumer Goods
- Manufacturing
- Health
- Dispensary
website: https://www.pharmacann.com/
---
