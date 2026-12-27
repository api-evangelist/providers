---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 21.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/worthy/plans/worthy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/worthy-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/worthy/well-known/worthy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/worthy-well-known.yml
- group: other
  href: https://artifacts.apis.io/worthy/hosts/worthy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/worthy-hosts.yml
- group: other
  href: https://artifacts.apis.io/worthy/vendors/worthy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/worthy-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.worthy.com/signin
- group: auth
  href: https://artifacts.apis.io/worthy/security/worthy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worthy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.worthy.com/
- group: company
  title: ''
  type: About
  url: https://www.worthy.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://blog.worthy.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.worthy.com/faqs/
- group: operate
  title: ''
  type: Support
  url: https://www.worthy.com/about/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.worthy.com/about/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.worthy.com/about/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://www.worthy.com/about/careers
- group: company
  title: ''
  type: Press
  url: https://www.worthy.com/about/worthy-press
created: '2026-12-25'
description: Worthy (Worthy, Inc.) is a New York-based online marketplace for selling pre-owned diamonds, engagement rings, fine jewelry, designer jewelry and luxury watches. Sellers ship items fully insured to Worthy, where independent experts and gemological labs grade them, and the pieces are then sold through online auctions to a network of professional buyers. Founded in 2014, the company was surfaced through a secondary-market listing (Nasdaq Private Market).
image: https://www.worthy.com/images/favicon-512x512.png
layout: provider
modified: '2026-12-25'
name: Worthy
nav: Providers
network: true
overview: 'Worthy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Jewelry, Diamonds, and Luxury Watches.


  Worthy''s developer surface includes engineering blog, support, and 13 more developer resources.'
plans:
- name: Worthy Plans Pricing
  plan_count: 6
  slug: worthy-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Worthy Rate Limits
  slug: worthy-rate-limits
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.06
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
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
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Worthy Domain Security
  slug: worthy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: worthy
tags:
- Company
- Marketplace
- Jewelry
- Diamonds
- Luxury Watches
- Online Auctions
- Recommerce
- E-Commerce
website: https://www.worthy.com/
---
