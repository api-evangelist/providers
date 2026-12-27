---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
- description: Reclamly offers a flight compensation check and related consumer services; documentation is available at the Guides page.
  name: Reclamly API
  slug: reclamly-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/reclamly-com/plans/reclamly-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reclamly-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/reclamly-com/llms/reclamly-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reclamly-com-llms.txt
- group: other
  href: https://artifacts.apis.io/reclamly-com/hosts/reclamly-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reclamly-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/reclamly-com/vendors/reclamly-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reclamly-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://reclamly.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://reclamly.com/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://reclamly.com/assistant/chatgpt
- group: auth
  href: https://artifacts.apis.io/reclamly-com/security/reclamly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reclamly-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reclamly.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://reclamly.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reclamly.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reclamly.com/privacy
coverage:
  checked: '2026-11-22'
  detail: Guides page provides HTML documentation but no OpenAPI or other machine-readable contract was found.
  evidence:
  - status: 200
    url: https://reclamly.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Reclamly provides a free compensation check for flight delays or cancellations, helping users determine if airlines owe them money under regulations like APPR, EU261, and UK261. The service files claims on behalf of users, charging a success fee only when money is recovered. It also assists with refunds, forgotten subscriptions, and other consumer reimbursements, offering a subscription plan for frequent claimants. No account is needed for the basic check, and user data is not sold.
image: https://reclamly.com/og?title=Flight%20Delayed%20or%20Cancelled%3F%20Free%20Compensation%20Check&kind=Reclamly
layout: provider
modified: '2026-11-22'
name: Reclamly
nav: Providers
network: true
overview: 'Reclamly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Consumer Rights, Travel, Compensation, and Software-as-a-Service.


  Reclamly''s developer surface includes documentation, getting-started guide, pricing, and 9 more developer resources.'
plans:
- name: Reclamly Plans Pricing
  plan_count: 5
  slug: reclamly-com-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 22.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.29
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.3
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
  name: Reclamly Domain Security
  slug: reclamly-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reclamly-com
tags:
- Finance
- Consumer Rights
- Travel
- Compensation
- Software-as-a-Service
website: https://reclamly.com/
---
