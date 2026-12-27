---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
  href: https://artifacts.apis.io/atmana/plans/atmana-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/atmana-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/atmana/hosts/atmana-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atmana-hosts.yml
- group: other
  href: https://artifacts.apis.io/atmana/vendors/atmana-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atmana-vendors.yml
- group: auth
  href: https://artifacts.apis.io/atmana/security/atmana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atmana-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blockerx.net/
- group: company
  title: ''
  type: Blog
  url: https://blockerx.net/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://blockerx.net/premium
- group: operate
  title: ''
  type: HelpCenter
  url: https://blockerx.net/faqs
- group: operate
  title: ''
  type: Community
  url: https://community.blockerx.net/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blockerx.net/terms-of-usage
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blockerx.net/our-privacy-policy
created: '2026-12-09'
description: Atmana (operating as Atmana Inc., San Francisco, and Atmana Tech FZCO) is a Y Combinator-backed digital wellbeing company that builds BlockerX, a porn-blocking and accountability app for Android, iOS, Chrome, macOS and Windows that filters adult websites and helps people quit porn addiction, along with a NoFap-style peer community, and Zenze, an app time-limit and screen-time control app. No public developer API is advertised on its site.
image: https://blockerx.net/icon.png
layout: provider
modified: '2026-12-09'
name: Atmana
nav: Providers
network: true
overview: 'Atmana is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Wellbeing, Content Filtering, Porn Blocker, and Mobile App.


  Atmana''s developer surface includes engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Atmana Plans Pricing
  plan_count: 2
  slug: atmana-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.01
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Atmana Domain Security
  slug: atmana-domain-security
  summary_line: TLSv1.3 · HSTS
slug: atmana
tags:
- Company
- Digital Wellbeing
- Content Filtering
- Porn Blocker
- Mobile App
- Screen Time
- Browser Extension
website: https://blockerx.net/
---
