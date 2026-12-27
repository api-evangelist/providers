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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/respondio/plans/respondio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/respondio-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/respondio/hosts/respondio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/respondio-hosts.yml
- group: other
  href: https://artifacts.apis.io/respondio/vendors/respondio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/respondio-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://respondio.tech/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://respondio.tech/pricing
- group: auth
  href: https://artifacts.apis.io/respondio/security/respondio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/respondio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://respondio.tech
coverage:
  checked: '2026-12-20'
  detail: Website provides pricing and signup but no public API documentation or machine-readable contract.
  evidence:
  - status: 200
    url: https://respondio.tech
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: Respond IO is a unified omnichannel inbox platform that consolidates customer conversations from WhatsApp, Instagram, Messenger, Telegram, email, and website chat into a single interface. Teams can manage messages, add internal notes, automate replies, and broadcast offers, improving response speed and sales. The service offers features like tagging, scheduling, analytics, and a waiting‑list signup, targeting businesses that need streamlined multi‑channel support.
layout: provider
modified: '2026-12-20'
name: Respondio
nav: Providers
network: true
overview: 'Respondio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Omnichannel, Customer Service, Messaging, and Software-as-a-Service.


  Respondio''s developer surface includes signup flow, pricing, and 5 more developer resources.'
plans:
- name: Respondio Plans Pricing
  plan_count: 3
  slug: respondio-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 13.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.3
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Respondio Domain Security
  slug: respondio-domain-security
  summary_line: TLSv1.3 · HSTS
slug: respondio
tags:
- Company
- Omnichannel
- Customer Service
- Messaging
- Software-as-a-Service
website: https://respondio.tech
---
