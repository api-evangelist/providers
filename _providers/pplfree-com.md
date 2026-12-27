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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for PPL Free Ground School platform
  name: PPL Free API
  slug: ppl-free-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/pplfree-com/plans/pplfree-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pplfree-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pplfree-com/llms/pplfree-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pplfree-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pplfree-com/well-known/pplfree-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pplfree-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pplfree-com/hosts/pplfree-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pplfree-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pplfree-com/vendors/pplfree-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pplfree-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://pplfree.com/support
- group: start
  title: ''
  type: Login
  url: https://pplfree.com/login
- group: auth
  href: https://artifacts.apis.io/pplfree-com/security/pplfree-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pplfree-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pplfree.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pplfree.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://pplfree.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pplfree.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pplfree.com/legal/privacy
- group: operate
  title: ''
  type: Contact
  url: mailto:founder@pplfree.com
created: '2026-11-21'
description: PPL Free Ground School is an independent, AI‑enhanced online ground school offering a completely free FAA Private Pilot written‑test curriculum. Founded by former Bay Area engineer OB Bedier, it provides 22 modules, 93 lessons, 899 practice questions, and unlimited mock exams, all sourced from official FAA publications and reviewed by certified flight instructors. Optional add‑ons like a completion certificate or extended AI instructor are available for $99 each.
image: https://pplfree.com/og.png
layout: provider
modified: '2026-11-21'
name: PPL Free Ground School
nav: Providers
network: true
overview: 'PPL Free Ground School is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Aviation, Education, Free, Artificial Intelligence, and Pilot.


  PPL Free Ground School''s developer surface includes support, documentation, pricing, and 11 more developer resources.'
plans:
- name: PPL Free Ground School Plans Pricing
  plan_count: 1
  slug: pplfree-com-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 18.4
      score: 9.0
      weight: 0.15
    base: 19.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.46
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PPL Free Ground School Domain Security
  slug: pplfree-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pplfree-com
tags:
- Aviation
- Education
- Free
- Artificial Intelligence
- Pilot
website: https://pplfree.com/
---
