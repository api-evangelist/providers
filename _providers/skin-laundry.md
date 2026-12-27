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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/skin-laundry/plans/skin-laundry-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skin-laundry-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/skin-laundry/llms/skin-laundry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skin-laundry-llms.txt
- group: agent
  href: https://artifacts.apis.io/skin-laundry/well-known/skin-laundry-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skin-laundry-well-known.yml
- group: other
  href: https://artifacts.apis.io/skin-laundry/hosts/skin-laundry-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/skin-laundry-hosts.yml
- group: other
  href: https://artifacts.apis.io/skin-laundry/vendors/skin-laundry-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/skin-laundry-vendors.yml
- group: auth
  href: https://artifacts.apis.io/skin-laundry/security/skin-laundry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skin-laundry-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.skinlaundry.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.skinlaundry.com/faqs
- group: company
  title: ''
  type: Blog
  url: https://www.skinlaundry.com/laundry-room
- group: commercial
  title: ''
  type: Pricing
  url: https://www.skinlaundry.com/membership
- group: company
  title: ''
  type: Careers
  url: https://www.skinlaundry.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.skinlaundry.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skinlaundry.com/privacy-policy
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/skinlaundry
created: '2026-12-21'
description: Skin Laundry (Skin Laundry Holdings, LLC) is a laser facial and skincare clinic brand that describes itself as the leading laser facial destination for all skin tones. It runs walk-in locations offering laser facials, resurfacing, peels, laser hair removal and tox/microneedling treatments for concerns such as acne, melasma and rosacea, sells memberships, and operates an online store of dermatologist-approved skincare products. No public developer API is published.
image: https://www.skinlaundry.com/favicon/apple-touch-icon.png
layout: provider
modified: '2026-12-24'
name: Skin Laundry
nav: Providers
network: true
overview: 'Skin Laundry is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Skincare, Laser Facials, Aesthetics, and Beauty.


  Skin Laundry''s developer surface includes engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Skin Laundry Plans Pricing
  plan_count: 6
  slug: skin-laundry-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Skin Laundry Rate Limits
  slug: skin-laundry-rate-limits
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.5
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Skin Laundry Domain Security
  slug: skin-laundry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skin-laundry
tags:
- Company
- Skincare
- Laser Facials
- Aesthetics
- Beauty
- Wellness
- E-Commerce
- Consumer Services
website: https://www.skinlaundry.com/
---
