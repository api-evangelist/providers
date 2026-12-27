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
  href: https://artifacts.apis.io/wise-live/plans/wise-live-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wise-live-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/wise-live/llms/wise-live-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wise-live-llms.txt
- group: other
  href: https://artifacts.apis.io/wise-live/hosts/wise-live-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wise-live-hosts.yml
- group: other
  href: https://artifacts.apis.io/wise-live/vendors/wise-live-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wise-live-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wise-live/security/wise-live-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wise-live-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wise.live
- group: docs
  title: ''
  type: Documentation
  url: https://wise-app.gitbook.io/wise-app
- group: docs
  title: ''
  type: APIReference
  url: https://api.wise.live/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wise.live/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.wise.live/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wise.live/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wise.live/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.wise.live/knowledgebase/
coverage:
  checked: '2026-11-24'
  detail: Documentation pages return HTML shells without machine‑readable specs.
  evidence:
  - status: 200
    url: https://api.wise.live/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: WiseLive provides a comprehensive tutor management platform for tutoring businesses, offering scheduling, invoicing, AI‑driven progress reports, automated reminders, and multi‑modal delivery options such as online, in‑person, and video courses. Trusted by over 1,000 schools and academies, the service supports language, music, corporate training, yoga, and test‑prep programs, integrating with popular LMS tools and providing a knowledge base and API documentation for developers.
layout: provider
modified: '2026-11-24'
name: WiseLive
nav: Providers
network: true
overview: 'WiseLive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Software-as-a-Service, Tutoring, Scheduling, and Artificial Intelligence.


  WiseLive''s developer surface includes documentation, API reference, pricing, engineering blog, support, and 8 more developer resources.'
plans:
- name: WiseLive Plans Pricing
  plan_count: 2
  slug: wise-live-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.72
      facet: regulatory
      mean: 18.4
      score: 6.9
      weight: 0.15
    base: 16.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.24
  coverage:
    artifact_dirs: 13
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WiseLive Domain Security
  slug: wise-live-domain-security
  summary_line: TLSv1.3
slug: wise-live
tags:
- Education
- Software-as-a-Service
- Tutoring
- Scheduling
- Artificial Intelligence
website: https://www.wise.live
---
