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
  href: https://artifacts.apis.io/cleanly/security/cleanly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleanly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bynext.co
- group: company
  title: ''
  type: Blog
  url: https://bynext.co/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://bynext.co/pricing/
- group: operate
  title: ''
  type: Support
  url: https://bynext.co/help/
- group: start
  title: ''
  type: SignUp
  url: https://bynext.co/reserve/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bynext.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bynext.co/privacy
- group: agent
  href: https://artifacts.apis.io/cleanly/llms/cleanly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cleanly-llms.txt
- group: other
  href: https://artifacts.apis.io/cleanly/privacy/cleanly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cleanly-privacy-policy.yml
created: '2026-07-17'
description: Cleanly was a US-based on-demand laundry and dry-cleaning startup (backed by 500 Global and Y Combinator) that has since rebranded and now operates as ByNext at bynext.co. ByNext is an app-based, on-demand laundry, dry cleaning, and home cleaning pickup and delivery service operating 7 days a week (8am-8pm) with 24-48 hour turnaround across metro markets including New York City, New Jersey, the Washington D.C. area, and Los Angeles. Booking is handled through its iOS and Android apps with real-time driver tracking, pay-per-pound or subscription pricing, and free pickup and delivery. Cleanly/ByNext exposes no public developer API surface; this profile captures the company's public web and consumer-app footprint. The original cleanly.com domain now redirects to bynext.co.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cleanly.png
layout: provider
modified: '2026-07-18'
name: Cleanly
nav: Providers
network: true
overview: 'Cleanly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Laundry, Dry Cleaning, Home Cleaning, and On-Demand.


  Cleanly''s developer surface includes engineering blog, pricing, support, signup flow, and 6 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.03
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cleanly/cleanly-2026-07-25T205529.png
security:
- kind: domain-security
  name: Cleanly Domain Security
  slug: cleanly-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cleanly
tags:
- Company
- Laundry
- Dry Cleaning
- Home Cleaning
- On-Demand
- Delivery
- Consumer App
- Local Services
- Cleaning
- Mobile App
website: https://bynext.co
---
