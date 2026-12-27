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
api_count: 1
apis:
- description: Marketing operations API documented on the support page. No machine‑readable contract was found after exhaustive discovery.
  name: Summer API
  slug: summer-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/summer-io/plans/summer-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/summer-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/summer-io/llms/summer-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/summer-io-llms.txt
- group: other
  href: https://artifacts.apis.io/summer-io/hosts/summer-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/summer-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/summer-io/vendors/summer-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/summer-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://summer.io/terms
- group: start
  title: ''
  type: SignUp
  url: https://app.summer.io/signup?cta=home-2-signup
- group: auth
  href: https://artifacts.apis.io/summer-io/security/summer-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/summer-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://summer.io/
- group: docs
  title: ''
  type: Documentation
  url: https://summer.io/product
- group: commercial
  title: ''
  type: Pricing
  url: https://summer.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://summer.io/blog
- group: operate
  title: ''
  type: Support
  url: https://summer.io/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://summer.io/privacy
created: '2026-11-25'
description: Summer provides a marketing operations platform that helps brands track goals, monitor channel performance, and receive AI‑generated recommendations to improve campaign outcomes. The SaaS solution integrates with over 20 data sources, offering dashboards, reporting tools, and automated next‑move suggestions for marketers across industries.
image: https://summer.io/assets/img/social-default.png
layout: provider
modified: '2026-11-25'
name: Summer
nav: Providers
network: true
overview: 'Summer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, Software-as-a-Service, Analytics, Automation, and Campaigns.


  Summer''s developer surface includes signup flow, documentation, pricing, engineering blog, support, and 8 more developer resources.'
plans:
- name: Summer Plans Pricing
  plan_count: 4
  slug: summer-io-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 22.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.37
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 21.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Summer Domain Security
  slug: summer-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: summer-io
tags:
- Marketing
- Software-as-a-Service
- Analytics
- Automation
- Campaigns
- Company
website: https://summer.io/
---
