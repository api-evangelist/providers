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
- group: other
  href: https://artifacts.apis.io/wiseasy/hosts/wiseasy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wiseasy-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://wisehelp.wiseasy.com/user/login
- group: auth
  href: https://artifacts.apis.io/wiseasy/security/wiseasy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wiseasy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wiseasy.com/
- group: company
  title: ''
  type: About
  url: https://www.wiseasy.com/about-us
- group: operate
  title: ''
  type: Contact
  url: https://www.wiseasy.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.wiseasy.com/press-room
- group: start
  title: ''
  type: IndustryInsights
  url: https://www.wiseasy.com/industry-insights
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wiseasy.com/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.wiseasy.com/cookie
- group: other
  title: ''
  type: Disclaimer
  url: https://www.wiseasy.com/disclaimer
- group: company
  title: ''
  type: Careers
  url: https://www.wiseasy.com/join-us
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/WiseasyGroup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wiseasygroup
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/Wiseasy/videos
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/wiseasy
created: '2026-12-25'
description: 'Wiseasy (Wiseasy Technology Pte. Ltd., Singapore) designs and sells payment hardware and software for merchants and acquirers: Android SmartPOS and ePOS terminals, PIN pads, self-service kiosks, QR payment devices and accessories, plus cloud services for terminal management and remote key injection (WiseCloud, PayCloud, AuroraX Cloud, RKI-MAX), the WiseCashier app, ODM manufacturing, and payment, QR and IoT solutions. No public developer portal or API documentation is linked from its website.'
image: https://resource.wiseasy.com/www-v4/uploads/upload/images/20250819/a2c8b5238ef73ceb360e31eda5316f7c.svg
layout: provider
modified: '2026-12-25'
name: Wiseasy
nav: Providers
network: true
overview: 'Wiseasy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Point-of-Sale, Payment Terminals, and Fintech.


  Wiseasy''s developer surface includes engineering blog, YouTube channel, and 14 more developer resources.'
plans:
- name: Wiseasy Plans Pricing
  plan_count: 0
  slug: wiseasy-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Wiseasy Rate Limits
  slug: wiseasy-rate-limits
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 19.5
      score: 5.4
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.87
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wiseasy Domain Security
  slug: wiseasy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wiseasy
tags:
- Company
- Payments
- Point-of-Sale
- Payment Terminals
- Fintech
- Hardware
- Terminal Management
- Singapore
website: https://www.wiseasy.com/
---
