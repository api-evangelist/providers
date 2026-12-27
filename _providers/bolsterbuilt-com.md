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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/bolsterbuilt-com/plans/bolsterbuilt-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bolsterbuilt-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/bolsterbuilt-com/llms/bolsterbuilt-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bolsterbuilt-com-llms.txt
- group: other
  href: https://artifacts.apis.io/bolsterbuilt-com/hosts/bolsterbuilt-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bolsterbuilt-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bolsterbuilt-com/vendors/bolsterbuilt-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bolsterbuilt-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bolsterbuilt.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bolsterbuilt.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bolsterbuilt.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.bolsterbuilt.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.bolsterbuilt.com/guides
- group: company
  title: ''
  type: Blog
  url: https://www.bolsterbuilt.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bolsterbuilt.com/learn/company-setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BolsterBuilt
- group: auth
  href: https://artifacts.apis.io/bolsterbuilt-com/security/bolsterbuilt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bolsterbuilt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bolsterbuilt.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://app.bolsterbuilt.com/mcp
  - status: 200
    url: https://bolsterbuilt.com
  reason: no-developer-program
  state: none
created: '2026-12-11'
description: Bolster is the only end-to-end construction platform, powered by Construction Intelligence, that helps residential builders and contractors save time, win more jobs, increase profit, and get paid faster. This is the official website of Bolster.
image: https://www.bolsterbuilt.com/assets/og/home-37afe02a97.jpg
layout: provider
modified: '2026-12-11'
name: Bolster
nav: Providers
network: true
overview: 'Bolster is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Software, Platform, and Contractors.


  Bolster''s developer surface includes pricing, documentation, engineering blog, getting-started guide, and 10 more developer resources.'
plans:
- name: Bolster Plans Pricing
  plan_count: 3
  slug: bolsterbuilt-com-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 23.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.5
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 22.5
  provenance:
    mcp: unknown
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
  name: Bolster Domain Security
  slug: bolsterbuilt-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bolsterbuilt-com
tags:
- Company
- Construction
- Software
- Platform
- Contractors
website: https://bolsterbuilt.com
---
