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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/socialspool-com/plans/socialspool-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/socialspool-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/socialspool-com/llms/socialspool-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/socialspool-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/socialspool-com/well-known/socialspool-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/socialspool-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/socialspool-com/hosts/socialspool-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/socialspool-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/socialspool-com/vendors/socialspool-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/socialspool-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://socialspool.com/sign-in
- group: auth
  href: https://artifacts.apis.io/socialspool-com/security/socialspool-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socialspool-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://socialspool.com/
- group: docs
  title: ''
  type: Documentation
  url: https://socialspool.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://socialspool.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://socialspool.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://socialspool.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://socialspool.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://socialspool.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://socialspool.com/contact
created: '2026-11-24'
description: SocialSpool is a scheduling platform that lets founders, solo marketers, and small teams write a week of social posts on Monday and automatically publish them across multiple platforms such as X, LinkedIn, Bluesky, Threads, and YouTube. It offers a free 7‑day trial, tiered pricing plans, API keys, webhooks, and a dashboard for managing accounts, posts, and billing. The service emphasizes simplicity, automation, and privacy, with a clear privacy policy and terms of service.
image: https://socialspool.com/opengraph-image
layout: provider
modified: '2026-11-24'
name: SocialSpool
nav: Providers
network: true
overview: 'SocialSpool is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Scheduling, Social Media, Automation, and Software-as-a-Service.


  SocialSpool''s developer surface includes documentation, API reference, pricing, engineering blog, support, and 10 more developer resources.'
plans:
- name: SocialSpool Plans Pricing
  plan_count: 4
  slug: socialspool-com-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 15.1
      score: 12.0
      weight: 0.15
    base: 17.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.18
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SocialSpool Domain Security
  slug: socialspool-com-domain-security
  summary_line: DNSSEC · DMARC
slug: socialspool-com
tags:
- Company
- Scheduling
- Social Media
- Automation
- Software-as-a-Service
- Marketing
website: https://socialspool.com/
---
