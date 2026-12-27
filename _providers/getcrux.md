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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/getcrux/plans/getcrux-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getcrux-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/getcrux/hosts/getcrux-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getcrux-hosts.yml
- group: build
  href: https://artifacts.apis.io/getcrux/integrations/getcrux-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/getcrux-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/getcrux/vendors/getcrux-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getcrux-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.app.getcrux.ai/
- group: auth
  href: https://artifacts.apis.io/getcrux/security/getcrux-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getcrux-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getcrux.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://getcrux.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://getcrux.ai/blogs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getcrux.ai/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://privacy.getcrux.ai/
- group: start
  title: ''
  type: Login
  url: https://app.getcrux.ai/
- group: operate
  title: ''
  type: Contact
  url: https://getcrux.ai/contact
- group: other
  title: ''
  type: Leadership
  url: https://getcrux.ai/team
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getcruxai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/getcruxai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@CruxAICopilot
created: '2026-12-16'
description: 'GetCrux (Crux Technologies Inc, a Y Combinator W24 company) builds a Creative OS for performance marketing teams: a self-improving system that connects ad-account data, competitor ad insight and a brand kit so marketers can go from creative analytics to new ad creatives in minutes. Its web app at app.getcrux.ai covers creative analytics across paid social and search channels, competitor ad research and AI-generated static ads. No public developer API or documentation was found on its site.'
image: https://framerusercontent.com/images/nsluojg1SOTyiaYiHChzC1kzbQA.png
layout: provider
modified: '2026-12-16'
name: GetCrux
nav: Providers
network: true
overview: 'GetCrux is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Marketing, Creative Analytics, and Artificial Intelligence.


  GetCrux''s developer surface includes documentation, pricing, engineering blog, YouTube channel, and 13 more developer resources.'
plans:
- name: GetCrux Plans Pricing
  plan_count: 3
  slug: getcrux-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: GetCrux Rate Limits
  slug: getcrux-rate-limits
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 19.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.72
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: GetCrux Domain Security
  slug: getcrux-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getcrux
tags:
- Company
- Advertising
- Marketing
- Creative Analytics
- Artificial Intelligence
- Paid Social
website: https://getcrux.ai/
---
