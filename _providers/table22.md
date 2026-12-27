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
  href: https://artifacts.apis.io/table22/security/table22-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/table22-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.table22.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.table22.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.table22.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.table22.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.table22.com/
- group: start
  title: ''
  type: Login
  url: https://app.table22.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.table22.com/legals/website-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.table22.com/legals/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/table22
- group: agent
  href: https://artifacts.apis.io/table22/llms/table22-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/table22-llms.txt
- group: agent
  href: https://artifacts.apis.io/table22/well-known/table22-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/table22-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/table22/terms/table22-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/table22-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/table22/privacy/table22-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/table22-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/table22/eligibility/table22-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/table22-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/table22/ai-preferences/table22-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/table22-ai-preferences.yml
created: '2026-07-17'
description: Table22 is a subscription commerce and growth platform built specifically for food & beverage businesses. It enables restaurants, wine shops, wineries, butchers, bakeries, specialty grocers, and retailers to launch and grow subscriptions, clubs, memberships, pre-orders, and product drops that generate predictable recurring revenue beyond their four walls. The full-service platform combines branded storefronts, an order management system, white-glove fulfillment coordination, automated lifecycle marketing and CRM, five-star consumer support, and AI tools for hospitality. Over 1,000 merchants across 40 U.S. states use Table22, representing $100M+ in revenue impact. Pricing is success-based (15% revenue share, no upfront or setup fees). Table22 is a sales-led SaaS with no public developer API; this profile captures its identity, website surface, and machine-readable llms.txt.
image: https://cdn.prod.website-files.com/698f21fb9ba15c1f554a3064/69a70223cd54c6222e9a4f31_9f53df3fd6cfc060c96e59cca023efb3_og.jpg
layout: provider
modified: '2026-07-21'
name: Table22
nav: Providers
network: true
overview: 'Table22 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Subscription Commerce, Food and Beverage, Hospitality, and E-Commerce.


  Table22''s developer surface includes pricing, support, documentation, signup flow, and 12 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 18.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 18.1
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
screenshot: https://apis.io/screenshots/table22/table22-2026-09-02T161702.png
security:
- kind: domain-security
  name: Table22 Domain Security
  slug: table22-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: table22
tags:
- Company
- Subscription Commerce
- Food and Beverage
- Hospitality
- E-Commerce
- Membership
- Recurring Revenue
- Wine Clubs
- Fulfillment
website: https://www.table22.com/
---
