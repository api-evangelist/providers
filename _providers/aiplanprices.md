---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: A free public JSON file (prices.json) holding every AI tool the site tracks with its plans and monthly USD prices, API token prices per model, and a dated change history with sources. No key is requir
  name: AI Plan Prices Data
  slug: ai-plan-prices-data
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/aiplanprices/rate-limits/aiplanprices-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aiplanprices-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aiplanprices/plans/aiplanprices-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aiplanprices-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/aiplanprices/hosts/aiplanprices-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aiplanprices-hosts.yml
- group: other
  href: https://artifacts.apis.io/aiplanprices/vendors/aiplanprices-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aiplanprices-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aiplanprices.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiplanprices.com/privacy
- group: auth
  href: https://artifacts.apis.io/aiplanprices/security/aiplanprices-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiplanprices-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiplanprices.com
- group: docs
  title: ''
  type: Documentation
  url: https://aiplanprices.com/data
- group: operate
  title: ''
  type: Support
  url: https://aiplanprices.com/contact
- group: company
  title: ''
  type: About
  url: https://aiplanprices.com/about
created: '2026-12-05'
description: AI Plan Prices tracks the subscription plans and API token prices of AI tools such as Claude, ChatGPT, Cursor, Gemini and other chat assistants, coding agents, app builders and image, video and voice generators. Prices are read daily from each tool's own pricing page, every plan or price change is dated with a link to its source, and the whole dataset is published as a free, keyless JSON file under CC BY 4.0.
image: https://aiplanprices.com/og.png
layout: provider
modified: '2026-12-16'
name: AI Plan Prices
nav: Providers
network: true
overview: 'AI Plan Prices is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Pricing, Tools, and Data.


  AI Plan Prices'' developer surface includes documentation, support, and 9 more developer resources.'
plans:
- name: AI Plan Prices Plans Pricing
  plan_count: 13
  slug: aiplanprices-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: AI Plan Prices Rate Limits
  slug: aiplanprices-rate-limits
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 20.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.91
  coverage:
    artifact_dirs: 10
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aiplanprices/aiplanprices-2026-12-08T092247.png
security:
- kind: domain-security
  name: AI Plan Prices Domain Security
  slug: aiplanprices-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aiplanprices
tags:
- Company
- Artificial Intelligence
- Pricing
- Tools
- Data
- Aggregator
website: https://aiplanprices.com
---
