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
  url: https://www.mill.com
- group: company
  title: ''
  type: Blog
  url: https://www.mill.com/blog
- group: company
  title: ''
  type: News
  url: https://www.mill.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.mill.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mill.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mill.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mill.com/configure/food-recycler
- group: agent
  href: https://artifacts.apis.io/mill/llms/mill-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mill-llms.txt
- group: auth
  href: https://artifacts.apis.io/mill/security/mill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mill-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/mill/terms/mill-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mill-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mill/privacy/mill-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mill-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mill/eligibility/mill-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mill-eligibility.yml
created: '2026-07-17'
description: Mill is a consumer sustainability company that makes a smart kitchen bin which dries and grinds household food scraps overnight into dry, nutrient-rich "Food Grounds," keeping food waste out of landfills and cutting the methane it would otherwise produce. Sold as a membership starting around $799 or roughly $66/month, the bin is odorless, reduces food-waste volume by about 80%, and the resulting grounds are reused in gardens, as chicken feed, or through farm partnerships. Mill also runs a commercial line for grocery, offices, food service, and municipalities. Backed by GV (Google Ventures), Mill is a consumer hardware and subscription business with a companion mobile app; it exposes no public developer API — its /api/ path is an internal app backend disallowed in robots.txt.
image: https://a-us.storyblok.com/f/1019164/2000x1050/51eb1cccab/mill-og-image-the-odorless-effortless-food-recycler-october-2024.png
layout: provider
modified: '2026-07-20'
name: Mill
nav: Providers
network: true
overview: 'Mill is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Food Waste, Sustainability, and Composting.


  Mill''s developer surface includes engineering blog, product news, support, pricing, and 8 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.69
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 13.7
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
screenshot: https://apis.io/screenshots/mill/mill-2026-08-07T172915.png
security:
- kind: domain-security
  name: Mill Domain Security
  slug: mill-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mill
tags:
- Company
- Consumer
- Food Waste
- Sustainability
- Composting
- Smart Home
- Hardware
- Climate
website: https://www.mill.com
---
