---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  href: https://artifacts.apis.io/lockinplanner-com/plans/lockinplanner-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lockinplanner-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/lockinplanner-com/llms/lockinplanner-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lockinplanner-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/lockinplanner-com/well-known/lockinplanner-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lockinplanner-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lockinplanner-com/hosts/lockinplanner-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lockinplanner-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://lockinplanner.com/login
- group: auth
  href: https://artifacts.apis.io/lockinplanner-com/security/lockinplanner-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lockinplanner-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lockinplanner.com/
- group: docs
  title: ''
  type: Documentation
  url: https://lockinplanner.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://lockinplanner.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lockinplanner.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lockinplanner.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://lockinplanner.com/blog
coverage:
  checked: '2026-11-17'
  detail: No public API documentation or machine‑readable contract was found on api.lockinplanner.com.
  evidence:
  - status: 0
    url: https://api.lockinplanner.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-17'
description: Lock In is an EdTech study planner for schools, founded by students at Dubai College. It helps teachers assign work and students organise their week around deadlines, offering focus mode, classroom coordination, and a parent view. The platform is research‑backed, with papers presented at MIT, Carnegie Mellon, and IEEE conferences in 2026. It offers a free pilot for schools and aims to improve student engagement without using personal email data.
image: https://lockinplanner.com/static/og-image.png
layout: provider
modified: '2026-11-17'
name: Lock In
nav: Providers
network: true
overview: 'Lock In is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include EdTech, Education, Study Planner, Schools, and Research.


  Lock In''s developer surface includes documentation, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: Lock In Plans Pricing
  plan_count: 4
  slug: lockinplanner-com-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 18.4
      score: 14.1
      weight: 0.15
    base: 20.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.56
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lockinplanner-com/lockinplanner-com-2026-12-08T225138.png
security:
- kind: domain-security
  name: Lock In Domain Security
  slug: lockinplanner-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lockinplanner-com
tags:
- EdTech
- Education
- Study Planner
- Schools
- Research
website: https://lockinplanner.com/
---
