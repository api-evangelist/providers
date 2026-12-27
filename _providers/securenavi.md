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
  href: https://artifacts.apis.io/securenavi/plans/securenavi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/securenavi-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/securenavi/hosts/securenavi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/securenavi-hosts.yml
- group: build
  href: https://artifacts.apis.io/securenavi/integrations/securenavi-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/securenavi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/securenavi/vendors/securenavi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/securenavi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/securenavi/security/securenavi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/securenavi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://secure-navi.jp
- group: commercial
  title: ''
  type: Pricing
  url: https://secure-navi.jp/price
- group: company
  title: ''
  type: Blog
  url: https://secure-navi.jp/blog
- group: company
  title: ''
  type: Newsroom
  url: https://secure-navi.jp/news
- group: operate
  title: ''
  type: Support
  url: https://lp.secure-navi.jp/inquiry
- group: commercial
  title: ''
  type: TermsOfService
  url: https://secure-navi.jp/term
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://secure-navi.jp/privacy
- group: company
  title: ''
  type: About
  url: https://secure-navi.jp/company
- group: other
  title: ''
  type: X
  url: https://x.com/securenavi
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/SecureNavi/
created: '2026-12-21'
description: SecureNavi Inc. (SecureNavi株式会社, Minato-ku, Tokyo) develops software that supports corporate information security. Its cloud service SecureNavi centralizes acquiring and operating ISMS (ISO/IEC 27001) certification and the Japanese Privacy Mark (Pマーク), with guides and expert support so first-time staff can manage asset registers, policies and training records; the company also offers consulting. No public developer API or documentation was found on its site.
image: https://storage.googleapis.com/studio-design-asset-files/projects/4BqNpbY1Wr/s-753x194_2a31f2d0-8b28-459d-a188-f16402947c04.svg
layout: provider
modified: '2026-12-24'
name: SecureNavi
nav: Providers
network: true
overview: 'SecureNavi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Information Security, ISMS, ISO 27001, and Privacy Mark.


  SecureNavi''s developer surface includes pricing, engineering blog, support, and 12 more developer resources.'
plans:
- name: SecureNavi Plans Pricing
  plan_count: 3
  slug: securenavi-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: SecureNavi Rate Limits
  slug: securenavi-rate-limits
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.93
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SecureNavi Domain Security
  slug: securenavi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: securenavi
tags:
- Company
- Information Security
- ISMS
- ISO 27001
- Privacy Mark
- Compliance
- GRC
- Software-as-a-Service
- Japan
website: https://secure-navi.jp
---
