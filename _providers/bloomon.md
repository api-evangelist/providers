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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.bloomon.co.uk/
- group: company
  title: ''
  type: Blog
  url: https://www.bloomon.co.uk/blog
- group: operate
  title: ''
  type: Support
  url: https://www.bloomon.co.uk/help/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.bloomon.co.uk/help/
- group: start
  title: ''
  type: SignUp
  url: https://www.bloomon.co.uk/register
- group: start
  title: ''
  type: Login
  url: https://www.bloomon.co.uk/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloomon.co.uk/about-bloomon/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloomon.co.uk/about-bloomon/privacy-policy
- group: agent
  href: https://artifacts.apis.io/bloomon/well-known/bloomon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomon-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bloomon/well-known/bloomon-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomon-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.bloomon.co.uk/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/bloomon/security/bloomon-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomon-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bloomon/security/bloomon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomon-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/bloomon/terms/bloomon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomon/privacy/bloomon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bloomon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bloomon/eligibility/bloomon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomon-eligibility.yml
created: '2026-07-17'
description: Bloomon is a flower and gift delivery service that lets customers order one-off bouquets or sign up for a recurring flower subscription delivered on a chosen cadence. It offers seasonal hand-tied and letterbox arrangements, gifting options, gift vouchers, and add-ons, with delivery across the United Kingdom and other European markets. Bloomon is part of the Bloom & Wild Group (confirmed via its published .well-known/security.txt, which points to bloomandwild.com). The company operates a consumer-facing e-commerce and subscription website rather than a public developer API; this API Evangelist profile therefore captures its web, security, and discovery surface rather than a machine-readable API.
image: https://www.bloomon.co.uk/assets/branded-icons/logo.svg
layout: provider
modified: '2026-07-18'
name: Bloomon
nav: Providers
network: true
overview: 'Bloomon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Flowers, Flower Delivery, and Subscription.


  Bloomon''s developer surface includes engineering blog, support, signup flow, and 13 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.46
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 7.5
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
screenshot: https://apis.io/screenshots/bloomon/bloomon-2026-07-25T203414.png
security:
- kind: domain-security
  name: Bloomon Domain Security
  slug: bloomon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bloomon Vulnerability Disclosure
  slug: bloomon-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomon
tags:
- Company
- Consumer
- Flowers
- Flower Delivery
- Subscription
- E-Commerce
- Gifting
- Retail
- Bloom & Wild Group
website: https://www.bloomon.co.uk/
---
