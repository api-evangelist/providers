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
  href: https://artifacts.apis.io/flow-club/plans/flow-club-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flow-club-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/flow-club/llms/flow-club-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flow-club-llms.txt
- group: other
  href: https://artifacts.apis.io/flow-club/hosts/flow-club-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flow-club-hosts.yml
- group: other
  href: https://artifacts.apis.io/flow-club/vendors/flow-club-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flow-club-vendors.yml
- group: auth
  href: https://artifacts.apis.io/flow-club/security/flow-club-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flow-club-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flow.club/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.flow.club/how-it-works
- group: company
  title: ''
  type: Blog
  url: https://www.flow.club/blog
- group: operate
  title: ''
  type: Support
  url: https://help.flow.club/
- group: commercial
  title: ''
  type: Pricing
  url: https://in.flow.club/plans/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flow.club/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flow.club/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/flow-club/
- group: company
  title: ''
  type: Twitter
  url: https://www.x.com/flowdotclub
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@flowclub
- group: company
  title: ''
  type: Instagram
  url: https://instagram.com/flowdotclub
created: '2026-12-16'
description: 'Flow Club (operated by Happy Rhinos Corporation, a Y Combinator-backed company) runs online virtual coworking and body doubling sessions: small, hosted video sessions where members work alongside others to stay focused, including sessions aimed at people with ADHD. Members join through the web app at in.flow.club on monthly or yearly subscription plans. The company publishes no public developer API, API documentation or machine-readable contracts.'
image: https://cdn.prod.website-files.com/602c0d03c082d985980c0fdd/6035d655c140397c4e344431_Facebook%20post%20-%201.png
layout: provider
modified: '2026-12-17'
name: Flow Club
nav: Providers
network: true
overview: 'Flow Club is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtual Coworking, Body Doubling, Productivity, and Focus.


  Flow Club''s developer surface includes getting-started guide, engineering blog, support, pricing, YouTube channel, and 11 more developer resources.'
plans:
- name: Flow Club Plans Pricing
  plan_count: 2
  slug: flow-club-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Flow Club Rate Limits
  slug: flow-club-rate-limits
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 17.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.05
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.4
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Flow Club Domain Security
  slug: flow-club-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: flow-club
tags:
- Company
- Virtual Coworking
- Body Doubling
- Productivity
- Focus
- ADHD
- Remote Work
website: https://www.flow.club/
---
