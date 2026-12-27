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
  href: https://artifacts.apis.io/beengo/security/beengo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beengo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://appfront.ai
- group: build
  title: ''
  type: Integrations
  url: https://appfront.ai/integrations
- group: company
  title: ''
  type: Blog
  url: https://appfront.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://portal.appfront.ai/next/onboarding?lp=byo
- group: operate
  title: ''
  type: Support
  url: mailto:support@appfront.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://appfront.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://appfront.ai/privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/appfrontai
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/AppFront/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/appfront.ai
created: '2026-07-17'
description: Beengo operates as Appfront (appfront.ai), an all-in-one restaurant engagement and eCommerce platform backed by 500 Global. The platform gives restaurants branded online ordering, dine-in scan-and-pay, loyalty and CRM, SMS/push/email marketing campaigns, gift cards and payments, branded native iOS/Android apps, and data analytics. It integrates with major point-of-sale systems (Toast, Revel, SpeedLine, Square, Clover, PAR/Brink, Oracle Hospitality MICROS, NCR) and third-party delivery (DoorDash, Postmates). No public developer program, OpenAPI, or API documentation is published at this time; this profile captures the company identity, web properties, and probed domain security posture.
image: https://cdn.prod.website-files.com/5cb630f9fd5890febee16b2c/5d7e685da3db081589377712_256px%20gradient%20logo.png
layout: provider
modified: '2026-07-18'
name: Beengo
nav: Providers
network: true
overview: 'Beengo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Restaurant Engagement, Online Ordering, and Loyalty.


  Beengo''s developer surface includes engineering blog, signup flow, support, and 8 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.88
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beengo/beengo-2026-07-25T202635.png
security:
- kind: domain-security
  name: Beengo Domain Security
  slug: beengo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: beengo
tags:
- Company
- Restaurant
- Restaurant Engagement
- Online Ordering
- Loyalty
- Point-of-Sale
- Food Service
- E-Commerce
- Marketing
- Payments
website: https://appfront.ai
---
