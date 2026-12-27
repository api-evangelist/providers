---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
- group: agent
  href: https://artifacts.apis.io/fernstone/llms/fernstone-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fernstone-llms.txt
- group: other
  href: https://artifacts.apis.io/fernstone/hosts/fernstone-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fernstone-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://fernstone.com/security
- group: auth
  href: https://artifacts.apis.io/fernstone/security/fernstone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fernstone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fernstone.com/
- group: company
  title: ''
  type: Blog
  url: https://fernstone.com/guides
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fernstone.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fernstone/
- group: other
  title: ''
  type: X
  url: https://x.com/FernstoneInsure
created: '2026-12-16'
description: Fernstone (Fernstone Insurance Services) is a Y Combinator-backed commercial insurance brokerage for businesses. It pairs each client with a dedicated risk advisor and shops coverage across carriers such as Tokio Marine, Markel, Liberty Mutual, The Hartford, CNA and Travelers, serving verticals from bars and restaurants, hotels and childcare to contractors, roofers, security firms and staffing agencies. Its web platform lets customers issue certificates of insurance (COIs), file and track claims, manage policies, receive renewal and coverage-gap alerts, control team access, and pay premiums. No public developer API is published on its site.
image: https://framerusercontent.com/images/Smvhds7QIKuhboA2TZIYhIOIYs.png
layout: provider
modified: '2026-12-16'
name: Fernstone
nav: Providers
network: true
overview: 'Fernstone is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Commercial Insurance, Insurance Brokerage, and Risk Management.


  Fernstone''s developer surface includes engineering blog and 8 more developer resources.'
plans:
- name: Fernstone Plans Pricing
  plan_count: 0
  slug: fernstone-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Fernstone Rate Limits
  slug: fernstone-rate-limits
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 16.6
      score: 10.8
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.07
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.1
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fernstone Domain Security
  slug: fernstone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fernstone
tags:
- Company
- Insurance
- Commercial Insurance
- Insurance Brokerage
- Risk Management
- Certificates of Insurance
- Claims
- Y Combinator
website: https://fernstone.com/
---
