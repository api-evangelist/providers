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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/zensei-com/plans/zensei-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zensei-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/zensei-com/llms/zensei-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zensei-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/zensei-com/well-known/zensei-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zensei-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/zensei-com/hosts/zensei-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zensei-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zensei-com/vendors/zensei-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zensei-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zensei.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zensei.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zensei.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.zensei.com/login
- group: auth
  href: https://artifacts.apis.io/zensei-com/security/zensei-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zensei-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zensei.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://www.zensei.com/mcp
  - status: 200
    url: https://zensei.com/
  reason: no-developer-program
  state: none
created: '2026-11-29'
description: Zensei is a technology platform offering sector rotation insights and investment tools. It provides real‑time market data, sector analysis, and a suite of tools for investors to track performance, explore methodologies, and access pricing plans. The platform emphasizes transparency with clear terms, privacy policies, and community engagement through forums and social channels.
image: https://www.zensei.com/og-image.jpg
layout: provider
modified: '2026-11-29'
name: Zensei
nav: Providers
network: true
overview: 'Zensei is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Technology, Finance, Investment, Data Analytics, and Platform.


  Zensei''s developer surface includes pricing and 10 more developer resources.'
plans:
- name: Zensei Plans Pricing
  plan_count: 2
  slug: zensei-com-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 16.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.87
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zensei Domain Security
  slug: zensei-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zensei-com
tags:
- Technology
- Finance
- Investment
- Data Analytics
- Platform
website: https://www.zensei.com/
---
