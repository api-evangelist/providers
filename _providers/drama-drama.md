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
  href: https://artifacts.apis.io/drama-drama/plans/drama-drama-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/drama-drama-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/drama-drama/hosts/drama-drama-hosts.yml
  title: ''
  type: Hosts
  url: hosts/drama-drama-hosts.yml
- group: other
  href: https://artifacts.apis.io/drama-drama/vendors/drama-drama-vendors.yml
  title: ''
  type: Vendors
  url: vendors/drama-drama-vendors.yml
- group: auth
  href: https://artifacts.apis.io/drama-drama/security/drama-drama-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drama-drama-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dramadrama.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://dramadrama.ai/guides/
- group: start
  title: ''
  type: Login
  url: https://app.dramadrama.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dramadrama.ai/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dramadrama.ai/privacy.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dramadrama/
created: '2026-12-15'
description: Drama Drama (dramadrama.ai), a Y Combinator-backed company, is a publishing and monetization platform built around writers and creators of microdramas, short dramas and AI characters. Creators publish serialized episodes, earn from paid episodes and fan experiences such as paid AI character chat, and get global distribution and international payouts; the site also offers creator guides, a revenue calculator, a referral program and offerings for brands and publishers. No public developer API is advertised on its site.
image: https://dramadrama.ai/og-home.png?v=2
layout: provider
modified: '2026-12-15'
name: Drama Drama
nav: Providers
network: true
overview: 'Drama Drama is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Creator Economy, Microdramas, Short Video, and AI Characters.


  Drama Drama''s developer surface includes documentation and 9 more developer resources.'
plans:
- name: Drama Drama Plans Pricing
  plan_count: 3
  slug: drama-drama-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Drama Drama Rate Limits
  slug: drama-drama-rate-limits
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 17.9
      score: 11.6
      weight: 0.15
    base: 17.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.38
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.1
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Drama Drama Domain Security
  slug: drama-drama-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: drama-drama
tags:
- Company
- Creator Economy
- Microdramas
- Short Video
- AI Characters
- Entertainment
- Monetization
- Y Combinator
website: https://dramadrama.ai/
---
