---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
  href: https://artifacts.apis.io/pentatrail-co/plans/pentatrail-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pentatrail-co-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pentatrail-co/llms/pentatrail-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pentatrail-co-llms.txt
- group: other
  href: https://artifacts.apis.io/pentatrail-co/hosts/pentatrail-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pentatrail-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/pentatrail-co/vendors/pentatrail-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pentatrail-co-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://admin.pentatrail.co/auth/local/signup?lang=ja
- group: auth
  href: https://artifacts.apis.io/pentatrail-co/security/pentatrail-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pentatrail-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pentatrail.co/
- group: docs
  title: ''
  type: Documentation
  url: https://pentatrail.co/docs/mcp
- group: company
  title: ''
  type: Blog
  url: https://pentatrail.co/blog
- group: company
  title: ''
  type: Newsroom
  url: https://pentatrail.co/news
- group: commercial
  title: ''
  type: Pricing
  url: https://pentatrail.co/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pentatrail.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pentatrail.co/terms
- group: auth
  title: ''
  type: Security
  url: https://pentatrail.co/company/security
- group: docs
  title: ''
  type: Documentation
  url: https://pentatrail.co/docs/mcp
- group: company
  title: ''
  type: Blog
  url: https://pentatrail.co/blog
- group: company
  title: ''
  type: Newsroom
  url: https://pentatrail.co/news
- group: commercial
  title: ''
  type: Pricing
  url: https://pentatrail.co/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pentatrail.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pentatrail.co/terms
- group: auth
  title: ''
  type: Security
  url: https://pentatrail.co/company/security
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.pentatrail.co/mcp
  - status: 401
    url: https://dev.pentatrail.co/mcp
  - status: 200
    url: https://pentatrail.co/
  reason: partner-login
  state: gated
created: '2026-11-20'
description: 'pentatrail-co is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://pentatrail.co/api/og
layout: provider
modified: '2026-11-20'
name: PentaTrail
nav: Providers
network: true
overview: 'PentaTrail is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Attack Surface Management, Continuous Threat Exposure Management, and Software-as-a-Service.


  PentaTrail''s developer surface includes signup flow, documentation, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: PentaTrail Plans Pricing
  plan_count: 2
  slug: pentatrail-co-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 18.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.31
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 8.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 39.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PentaTrail Domain Security
  slug: pentatrail-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pentatrail-co
tags:
- Attack Surface Management
- Continuous Threat Exposure Management
- Software-as-a-Service
website: https://pentatrail.co/
---
