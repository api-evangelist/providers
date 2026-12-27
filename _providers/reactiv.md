---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/reactiv/plans/reactiv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reactiv-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/reactiv/security/reactiv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reactiv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reactiv.ai
- group: docs
  title: ''
  type: Documentation
  url: https://info.reactiv.ai/reactiv-help-center/
- group: operate
  title: ''
  type: HelpCenter
  url: https://info.reactiv.ai/reactiv-help-center/
- group: company
  title: ''
  type: Blog
  url: https://www.reactiv.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.reactiv.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.reactivapp.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://docs.reactivapp.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.reactivapp.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.reactivapp.com/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.reactiv.ai/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reactivapp
- group: design
  href: https://artifacts.apis.io/reactiv/lifecycle/reactiv-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reactiv-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/reactiv/security/reactiv-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/reactiv-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/reactiv/terms/reactiv-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reactiv-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reactiv/privacy/reactiv-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reactiv-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reactiv/eligibility/reactiv-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reactiv-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/reactiv/data-license/reactiv-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/reactiv-data-license.yml
created: '2026-07-17'
description: Reactiv is an AI-forward mobile app platform that empowers Shopify merchants and commerce brands to build native iOS and Android apps and downloadable-free App Clips for their store in minutes. The platform pairs full native apps with lightweight App Clip experiences (accessible via ads, QR codes, and links) to convert mobile traffic into app users, and offers migration from competing platforms such as Tapcart. Customers include River Island, Browns, Indigo, EverEve, and Missouri Star Quilt Co. Reactiv is a portfolio company of Anthemis. This profile was enriched from the company's public website, help center, and trust center; Reactiv publishes no public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reactiv.png
layout: provider
modified: '2026-07-20'
name: Reactiv
nav: Providers
network: true
overview: 'Reactiv is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile, E-Commerce, Shopify, and Mobile App Builder.


  Reactiv''s developer surface includes documentation, engineering blog, pricing, signup flow, and 15 more developer resources.'
plans:
- name: Reactiv Plans Pricing
  plan_count: 2
  slug: reactiv-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 23.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.84
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 19.0
  previous_composite: 22.8
  provenance: null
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
screenshot: https://apis.io/screenshots/reactiv/reactiv-2026-09-02T152946.png
security:
- kind: domain-security
  name: Reactiv Domain Security
  slug: reactiv-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Reactiv Trust Center
  slug: reactiv-trust-center
  summary_line: trust center published
slug: reactiv
tags:
- Company
- Mobile
- E-Commerce
- Shopify
- Mobile App Builder
- Commerce
- App Clips
- Retail
- No-Code
- Artificial Intelligence
website: https://www.reactiv.ai
---
