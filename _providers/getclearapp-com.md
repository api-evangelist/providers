---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/getclearapp-com/plans/getclearapp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getclearapp-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/getclearapp-com/hosts/getclearapp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getclearapp-com-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://getclearapp.com/
- group: auth
  href: https://artifacts.apis.io/getclearapp-com/security/getclearapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getclearapp-com-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://getclearapp.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://getclearapp.com/premium/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getclearapp.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getclearapp.com/privacypolicy.html
- group: company
  title: ''
  type: Twitter
  url: https://x.com/getclearapp
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/getclearapp/
created: '2026-12-16'
description: Clear is a skincare tracking app for iOS and Android, built by Haut Technologies Inc. and backed by Y Combinator. Users log their morning and evening routines, products, check-ins and private progress photos, then compare results with people who have similar skin tones and concerns to see what actually works. Clear Premium adds unlimited progress photos, routine analytics, ingredient search and downloadable reports, and a partner program offers brands, researchers and clinicians consented real-world data on product use and skin outcomes. No public developer API or documentation is published.
image: https://uploads.getclearapp.com/website_assets/brand_assets/twitter_cover.jpg
layout: provider
modified: '2026-12-16'
name: Clear
nav: Providers
network: true
overview: 'Clear is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Skincare, Consumer Health, Mobile App, and Beauty Tech.


  Clear''s developer surface includes engineering blog, pricing, and 8 more developer resources.'
plans:
- name: Clear Plans Pricing
  plan_count: 2
  slug: getclearapp-com-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.22
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.6
  facets:
    access_clarity: 42.6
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
  previous_composite: 12.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Clear Domain Security
  slug: getclearapp-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: getclearapp-com
tags:
- Company
- Skincare
- Consumer Health
- Mobile App
- Beauty Tech
- Real-World Evidence
- Health Tracking
website: https://getclearapp.com/
---
