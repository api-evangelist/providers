---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
  href: https://artifacts.apis.io/uniqfeed/plans/uniqfeed-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uniqfeed-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/uniqfeed/hosts/uniqfeed-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/uniqfeed-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.uniqfeed.com/team/
- group: auth
  href: https://artifacts.apis.io/uniqfeed/security/uniqfeed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uniqfeed-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.uniqfeed.com/
- group: company
  title: ''
  type: Blog
  url: https://www.uniqfeed.com/news/
- group: other
  title: ''
  type: Insights
  url: https://www.uniqfeed.com/insights/
- group: operate
  title: ''
  type: Support
  url: https://www.uniqfeed.com/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://www.uniqfeed.com/faq/
- group: company
  title: ''
  type: About
  url: https://www.uniqfeed.com/about-us/
- group: company
  title: ''
  type: Careers
  url: https://www.uniqfeed.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uniqfeed.com/privacy-statement/
- group: commercial
  title: ''
  type: LegalDisclaimer
  url: https://www.uniqfeed.com/legal-disclaimer/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/10067125/
- group: other
  title: ''
  type: Venue
  url: https://equityzen.com/company/uniqfeed
created: '2026-12-24'
description: uniqFEED (uniqFEED AG, Glattbrugg, Switzerland) develops software-based virtual advertising for live sports. Its AdApt software inserts virtual content directly into the live broadcast feed of a sports event, replacing in-venue advertising or placing new virtual content onto empty space, and splits the feed into multiple virtualized regional feeds so sports rights holders can sell localized in-game sponsorship, with solutions for football, baseball, tennis, table tennis and badminton. The company does not publish a public developer API on its website.
image: https://www.uniqfeed.com/wp-content/uploads/2025/01/uF_og2.jpg
layout: provider
modified: '2026-12-24'
name: uniqFEED
nav: Providers
network: true
overview: 'uniqFEED is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtual Advertising, Sports, Broadcast, and Sponsorship.


  uniqFEED''s developer surface includes engineering blog, support, FAQ, and 12 more developer resources.'
plans:
- name: uniqFEED Plans Pricing
  plan_count: 1
  slug: uniqfeed-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: uniqFEED Rate Limits
  slug: uniqfeed-rate-limits
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 11.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.96
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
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
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: uniqFEED Domain Security
  slug: uniqfeed-domain-security
  summary_line: TLSv1.3
slug: uniqfeed
tags:
- Company
- Virtual Advertising
- Sports
- Broadcast
- Sponsorship
- AdTech
- Live Streaming
website: https://www.uniqfeed.com/
---
