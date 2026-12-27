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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 14.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Mithrl provides a scientific decision engine API as described in the documentation and pricing pages.
  name: Mithrl API
  slug: mithrl-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/mithrl/plans/mithrl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mithrl-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mithrl/llms/mithrl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mithrl-llms.txt
- group: other
  href: https://artifacts.apis.io/mithrl/a2a/mithrl-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mithrl-a2a.yml
- group: agent
  href: https://artifacts.apis.io/mithrl/well-known/mithrl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mithrl-well-known.yml
- group: other
  href: https://artifacts.apis.io/mithrl/hosts/mithrl-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mithrl-hosts.yml
- group: other
  href: https://artifacts.apis.io/mithrl/vendors/mithrl-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mithrl-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mithrl.com/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://app.mithrl.com/api/auth/signup?plan=free
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mithrl.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mithrl.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.mithrl.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mithrl.com/get-started/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mithrl.com/
- group: auth
  href: https://artifacts.apis.io/mithrl/security/mithrl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mithrl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mithrl.com
created: '2026-12-21'
description: Mithrl provides a scientific decision engine designed for enterprise research and development. The platform integrates data, models, and analytics to help organizations make data‑driven decisions, accelerate innovation cycles, and optimize R&D investments. By offering customizable workflows, collaborative tools, and secure data handling, Mithrl aims to transform how companies approach complex scientific challenges and product development.
image: https://cdn.sanity.io/images/vg07j0q0/production/1cfb562f53dc8a8cbdf6a7e9dea06844204a9313-1200x630.png?w=1200&h=630&fit=max&auto=format
layout: provider
modified: '2026-12-21'
name: Mithrl
nav: Providers
network: true
overview: 'Mithrl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Scientific Decision Engine, EnterpriseR&D, Data Analytics, and Platform.


  Mithrl''s developer surface includes signup flow, pricing, getting-started guide, documentation, and 11 more developer resources.'
plans:
- name: Mithrl Plans Pricing
  plan_count: 3
  slug: mithrl-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 23.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.31
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mithrl Domain Security
  slug: mithrl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mithrl
tags:
- Company
- Scientific Decision Engine
- EnterpriseR&D
- Data Analytics
- Platform
website: https://www.mithrl.com
---
